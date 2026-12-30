"""채용 공고 URL 에서 본문을 줄바꿈째로 가져온다. 못 읽으면 우회하지 않고 이유를 알린다."""

from __future__ import annotations

import html
import json
import re
from typing import Any

import httpx
import trafilatura
from trafilatura.utils import decode_file

# 브라우저인 척하지 않는다. 이 이름을 막는 사이트라면 막힌 대로 둔다.
HEADERS = {"User-Agent": "jd-gap-team/1.0", "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8"}
PASTE = "공고 내용을 복사해 아래 입력칸에 직접 붙여 넣어 주세요."

# 자격 요건 제목과, 그 구간이 끝났음을 알리는 다른 제목
REQUIRED = re.compile(
    r"자격|요건|지원\s*조건|필수\s*(사항|조건|역량|경험)|필요\s*역량|이런\s*분|qualification|requirement|must.have"
    r"|what (you|we).{0,30}(bring|need|have|look)|who you are|about you|you have|skills|experience", re.I)
OTHER = re.compile(r"담당|업무|우대|근무|복리|혜택|전형|접수|마감|기타|회사|소개|benefit|preferred|nice to have|responsib|about us", re.I)
BLOCKED = re.compile(r"captcha|just a moment|access denied|are you a robot|unusual traffic|자동\s*입력\s*방지|비정상적인\s*접근", re.I)


class FetchError(Exception):
    """화면에 그대로 보여 줄 실패 이유."""


def tidy(text: str) -> str:
    """줄 안의 공백만 줄이고 줄바꿈은 살린다. 홀로 남은 글머리표는 다음 줄과 합친다."""
    lines = [re.sub(r"\s+", " ", s).strip(" |") for s in text.splitlines()]  # | 는 표의 칸 구분 기호다
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
    return re.sub(r"(?m)^([-•·*])\n+(?=[^\n])", r"\1 ", text).strip()


def html_to_text(raw: str) -> str:
    raw = html.unescape(raw) if "&lt;" in raw else raw
    raw = re.sub(r"(?i)<li[^>]*>", "\n- ", raw)
    raw = re.sub(r"(?i)<br\s*/?>|</(p|div|li|ul|ol|h\d|tr)>|<(p|div|h\d)[^>]*>", "\n", raw)
    return tidy(html.unescape(re.sub(r"<[^>]+>", "", raw)))


def job_posting(page: str) -> dict[str, str]:
    """공고 페이지가 검색 엔진용으로 싣는 JobPosting 데이터에서 제목, 회사, 본문을 꺼낸다."""
    def walk(node: Any):
        if isinstance(node, dict):
            if "JobPosting" in str(node.get("@type")):
                yield node
            node = list(node.values())
        if isinstance(node, list):
            for x in node:
                yield from walk(x)

    for block in re.findall(r"(?is)<script[^>]*application/ld\+json[^>]*>(.*?)</script>", page):
        try:
            job = next(walk(json.loads(block, strict=False)), None)
        except ValueError:
            continue
        if job:
            org = job.get("hiringOrganization")
            return {"title": str(job.get("title") or "").strip(),
                    "company": str((org.get("name") if isinstance(org, dict) else org) or "").strip(),
                    "body": html_to_text(str(job.get("description") or ""))}
    return {"title": "", "company": "", "body": ""}


def requirement_lines(text: str) -> int | None:
    """자격 요건 제목 아래에 실제 내용이 몇 줄 있는지 센다. 제목이 없으면 None."""
    best, inside = None, False
    for s in (x.strip() for x in text.splitlines() if x.strip()):
        heading = len(s) <= 45 and not s.startswith(("-", "•", "·", "*"))
        if heading and REQUIRED.search(s):
            best, inside = best or 0, True
        elif heading and OTHER.search(s):
            inside = False
        elif inside and len(s) >= 8:
            best = (best or 0) + 1
    return best


def fetch_jd(url: str, *, client: httpx.Client | None = None) -> str:
    """공고 본문을 돌려준다. 읽지 못하면 이유를 담은 FetchError 를 낸다."""
    url = url.strip()
    if not re.match(r"https?://[^\s/]+", url):
        raise FetchError("http:// 또는 https:// 로 시작하는 주소를 넣어 주세요.")
    try:
        with client or httpx.Client(timeout=15, follow_redirects=True, headers=HEADERS) as c:
            r = c.get(url)
    except httpx.TimeoutException:
        raise FetchError(f"사이트가 15초 안에 응답하지 않았습니다. {PASTE}") from None
    except (httpx.HTTPError, httpx.InvalidURL) as e:
        raise FetchError(f"사이트에 연결하지 못했습니다({type(e).__name__}). {PASTE}") from None

    if r.status_code in (404, 410):
        raise FetchError(f"공고가 없거나 마감되었습니다(HTTP {r.status_code}). 주소를 확인하거나, {PASTE}")
    if r.status_code == 401 or re.search(r"/(login|signin|sign-in|authwall|uas/)", str(r.url), re.I):
        raise FetchError(f"로그인해야 볼 수 있는 페이지입니다. {PASTE}")
    if r.status_code in (403, 429, 999):
        raise FetchError(f"사이트가 자동 접근을 막았습니다(HTTP {r.status_code}). {PASTE}")
    if r.status_code >= 400:
        raise FetchError(f"사이트가 오류를 돌려주었습니다(HTTP {r.status_code}). {PASTE}")
    if not re.search(r"html|text/plain", r.headers.get("content-type", "text/html"), re.I):
        raise FetchError(f"웹페이지가 아니라 파일(PDF, 이미지 등)입니다. {PASTE}")

    page = decode_file(r.content)
    job = job_posting(page)
    text = tidy(trafilatura.extract(page, include_comments=False, include_tables=True, favor_recall=True) or "")
    # 구조화 데이터에는 메뉴나 광고가 섞이지 않는다. 다만 요약만 실은 사이트가 있어, 화면 글보다 많이 짧으면 쓰지 않는다.
    if requirement_lines(job["body"]) and (len(job["body"]) >= 0.6 * len(text) or not requirement_lines(text)):
        text = job["body"]

    found = requirement_lines(text)
    if not found:
        if len(text) < 1500 and BLOCKED.search(page):
            why = "사이트가 사람인지 확인하는 화면을 보여 주었습니다."
        elif len(text) < 200:
            why = "본문이 거의 비어 있습니다. 자바스크립트로 그리는 화면이거나 로그인이 필요한 페이지로 보입니다."
        elif found == 0:
            why = "자격 요건 제목은 있지만 내용이 비어 있습니다. 상세 내용이 이미지나 별도 화면에 있는 공고로 보입니다."
        elif job["body"]:
            why = "공고는 읽었지만 자격 요건이 없습니다. 원래 채용 사이트의 공고에는 있을 수 있습니다."
        else:
            why = "자격 요건을 찾지 못했습니다. 공고 목록이거나, 마감되어 다른 화면으로 넘어갔거나, 로그인이 필요한 페이지로 보입니다."
        raise FetchError(f"{why} {PASTE}")

    head = [f"# {job['title']}"] if job["title"] and job["title"] not in text[:200] else []
    if job["company"] and job["company"] not in text:
        head.append(f"회사: {job['company']}")
    return "\n".join([*head, *([""] if head else []), text])
