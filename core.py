"""스키마, 입력 전처리, 코드 점검. LLM 을 부르지 않는 부분만 모았다."""

from __future__ import annotations

import re
import time
from typing import Any, Callable, Literal

from langchain_core.callbacks import get_usage_metadata_callback
from pydantic import BaseModel, Field

MAX_WORKERS = 6
SEARCH_BUDGET = 2  # 워커 한 명당 검색 횟수
MAX_ROUNDS = 2  # 첫 작업 + 재작업 1회
NEEDS_CHECK = "확인 필요"

# 사전 조사의 상한. 검색은 많아야 MAX_QUESTIONS + MAX_FOLLOWUPS 번이다.
MAX_QUESTIONS = 5
MAX_FOLLOWUPS = 3
MAX_RESEARCH_ROUNDS = 2  # 첫 조사 + 추가 조사 1회
MAX_NOTES = 5  # 질문 하나에 남기는 내용 수
RESEARCH_KINDS = ("비슷한 공고", "기술 기대 수준", "회사와 제품")


class ResearchQuestion(BaseModel):
    kind: Literal["비슷한 공고", "기술 기대 수준", "회사와 제품"]
    question: str = Field(description="알아내려는 것 한 문장")
    query: str = Field(description="검색창에 넣을 짧은 검색어")


class ResearchPlan(BaseModel):
    company: str = Field(description="공고에 글자 그대로 적힌 채용 회사 이름. 없으면 빈 문자열")
    questions: list[ResearchQuestion]


class Note(BaseModel):
    text: str = Field(description="검색 결과에서 알아낸 내용 한두 문장")
    urls: list[str] = Field(description="그 내용이 실제로 적힌 검색 결과의 URL")


class Digest(BaseModel):
    notes: list[Note] = Field(description="알아낸 내용. 자료가 없으면 빈 목록")
    followup: str = Field(description="한 번 더 찾을 때 쓸 새 검색어. 자료가 충분하면 빈 문자열")


class Section(BaseModel):
    title: str = Field(description="묶음 제목")
    jd_ids: list[int] = Field(description="이 워커가 맡을 JD 줄 번호")
    brief: str = Field(description="워커에게 주는 지시. 무엇을 대조하고 무엇을 검색할지")


class Plan(BaseModel):
    sections: list[Section]


class Question(BaseModel):
    question: str = Field(description="면접관이 물을 만한 질문")
    answer_guide: str = Field(description="이력서에 있는 경험을 이용한 답변 방향")


class Finding(BaseModel):
    jd_id: int = Field(description="판정한 JD 줄 번호")
    verdict: Literal["충족", "전환 가능", "부족"]
    evidence: list[str] = Field(
        description="이력서에서 글자 그대로 복사한 구절. 고치거나 줄이거나 합치지 않는다. 없으면 빈 목록"
    )
    transfer: str = Field(description="VFX 경험이 이 요구 사항에 어떻게 이어지는지. 없으면 빈 문자열")
    gap: str = Field(description="요구 사항에 비해 모자란 점. 없으면 빈 문자열")
    action: str = Field(description="지원 전에 할 수 있는 구체적인 보완 행동")
    questions: list[Question] = Field(description="예상 면접 질문 2개")
    research_used: str = Field(description="사전 조사 내용을 이 항목의 판정, 갭, 보완 행동 중 어디에 어떻게 썼는지. 쓰지 않았으면 빈 문자열")
    sources: list[str] = Field(description="참고한 사전 조사와 검색 결과의 URL. 없으면 빈 목록")


class WorkerReport(BaseModel):
    findings: list[Finding]


class SingleReport(BaseModel):
    findings: list[Finding]
    strategy: str = Field(description="마크다운으로 쓴 전직 전략")


def timed(name: str, fn: Callable, *args: Any) -> tuple[Any, dict]:
    """fn 을 실행하고 시작·끝 시각과 토큰을 함께 돌려준다."""
    start = time.time()
    with get_usage_metadata_callback() as cb:
        out = fn(*args)
    tokens = sum(u.get("total_tokens", 0) for u in cb.usage_metadata.values())
    return out, {"name": name, "start": start, "end": time.time(), "tokens": tokens}


def link_in(url: str) -> str:
    return f"<{url}>"


def drop_fake_links(text: str, allowed: set[str]) -> str:
    """글 속의 URL 중 검색 결과에 없던 것을 지운다."""
    def sub(m: re.Match[str]) -> str:
        for u in sorted(allowed, key=len, reverse=True):
            # 진짜 URL 뒤에는 문장 부호나 한글 조사만 올 수 있다. 경로가 더 붙었으면 다른 주소다.
            if m.group(0).startswith(u) and re.fullmatch(r"[.,;:!?)\]'*`]*([^\x00-\x7f].*)?", m.group(0)[len(u):]):
                return m.group(0)
        return "(확인되지 않은 링크 삭제)"

    return re.sub(r"https?://[^\s<>\"]+", sub, text)


def mask_resume(text: str) -> str:
    """이름, 이메일, 전화번호를 가린다. 모델에는 가린 이력서만 보낸다."""
    m = re.search(r"^\W*(?:이름|성명|name)\s*[:：]\s*(.+)$", text, flags=re.M | re.I)
    if m and m.group(1).strip():
        text = text.replace(m.group(1).strip(), "[이름]")
    text = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "[이메일]", text)
    return re.sub(r"(?<!\d)(?:\+82[-\s]?)?0?1\d[-.\s]?\d{3,4}[-.\s]?\d{4}(?!\d)", "[전화번호]", text)


def number_jd(jd: str) -> dict[int, str]:
    """JD 의 비어 있지 않은 줄에 번호를 붙인다. 계획과 판정은 이 번호로 가리킨다."""
    return {i: s for i, s in enumerate((x.strip() for x in jd.splitlines() if x.strip()), 1)}


def show_jd(lines: dict[int, str], ids: list[int] | None = None) -> str:
    return "\n".join(f"[{i}] {s}" for i, s in lines.items() if ids is None or i in ids)


def clean_plan(sections: list[dict], lines: dict[int, str]) -> list[dict]:
    """없는 번호와 겹친 번호를 빼고, 워커 수를 넘는 묶음은 마지막 워커에 합친다."""
    seen: set[int] = set()
    out: list[dict] = []
    for s in sections:
        ids = [i for i in dict.fromkeys(s["jd_ids"]) if i in lines and i not in seen]
        seen.update(ids)
        if not ids:
            continue
        if len(out) < MAX_WORKERS:
            out.append({**s, "jd_ids": ids})
        else:
            last = out[-1]
            last["jd_ids"] = last["jd_ids"] + ids
            last["title"] += f" / {s['title']}"
            last["brief"] += f"\n{s['brief']}"
    return out


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[*`#]", "", text)).strip(" -\"'“”")


def quote_in_resume(quote: str, resume: str) -> bool:
    q = _norm(quote)
    return len(q) >= 4 and q in _norm(resume)


def check_findings(findings: list[dict], jd_ids: list[int], resume: str) -> list[dict]:
    """점검 기준을 어긴 곳을 {"jd_id", "kind", "detail"} 목록으로 돌려준다. 비면 통과."""
    problems: list[dict] = []

    def add(jd_id: int, kind: str, detail: str) -> None:
        problems.append({"jd_id": jd_id, "kind": kind, "detail": detail})

    got = [f["jd_id"] for f in findings]
    for i in jd_ids:
        if got.count(i) != 1:
            add(i, "누락" if i not in got else "중복", f"[{i}] 판정이 {got.count(i)}개다. 1개여야 한다")
    for f in findings:
        i = f["jd_id"]
        if i not in jd_ids:
            add(i, "범위 밖", f"[{i}] 맡지 않은 항목이다")
            continue
        for q in f["evidence"]:
            if not quote_in_resume(q, resume):
                add(i, "가짜 인용", f"[{i}] 이력서에 없는 인용이다: {q}")
        if f["verdict"] != "부족" and not f["evidence"]:
            add(i, "근거 없음", f"[{i}] '{f['verdict']}'인데 이력서 인용이 없다")
        if f["verdict"] == "전환 가능" and not f["transfer"].strip():
            add(i, "전환 논리 없음", f"[{i}] 경험이 어떻게 이어지는지 설명이 없다")
        if len(f["questions"]) != 2:
            add(i, "질문 수", f"[{i}] 면접 질문이 {len(f['questions'])}개다. 2개여야 한다")
    return problems


def finalize(findings: list[dict], jd_ids: list[int], resume: str, found: set[str],
             researched: set[str] = frozenset()) -> list[dict]:
    """재작업 뒤에도 남은 문제를 코드로 막는다. 가짜 인용과 검색에 없던 URL 은 결과에 싣지 않는다.

    found 는 워커가 직접 찾은 URL, researched 는 사전 조사에서 찾은 URL 이다."""
    allowed = found | researched
    out: dict[int, dict] = {}
    for f in findings:
        if f["jd_id"] not in jd_ids or f["jd_id"] in out:
            continue
        f = {**f, "evidence": [q for q in f["evidence"] if quote_in_resume(q, resume)]}
        f["sources"] = [u for u in dict.fromkeys(f["sources"]) if u in allowed]
        for key in ("transfer", "gap", "action", "research_used"):
            f[key] = drop_fake_links(f.get(key, ""), allowed)
        f["questions"] = [{k: drop_fake_links(v, allowed) for k, v in q.items()} for q in f["questions"]]
        if not set(f["sources"]) & researched:  # 조사 출처를 대지 못하면 조사를 썼다고 적지 않는다
            f["research_used"] = ""
        if f["verdict"] != "부족" and not f["evidence"]:
            f["verdict"] = NEEDS_CHECK
        out[f["jd_id"]] = f
    for i in jd_ids:
        out.setdefault(i, {"jd_id": i, "verdict": NEEDS_CHECK, "evidence": [], "transfer": "",
                           "gap": "워커가 판정을 돌려주지 않았다", "action": "", "questions": [], "research_used": "", "sources": []})
    return [out[i] for i in sorted(out)]


def check_strategy(text: str, resume: str) -> tuple[str, int]:
    """전략 글에서 「」로 옮긴 이력서 구절이 원문 그대로인지 확인하고, 아니면 표시를 붙인다."""
    bad = 0

    def sub(m: re.Match[str]) -> str:
        nonlocal bad
        if quote_in_resume(m.group(1), resume):
            return m.group(0)
        bad += 1
        return f"{m.group(1)} (이력서 원문과 다름)"

    return re.sub(r"「([^」]+)」", sub, text), bad


def _cell(text: str) -> str:
    return re.sub(r"\s+", " ", text).replace("|", "/").strip(" -") or "-"


def render_report(findings: list[dict], lines: dict[int, str], strategy: str, research: str = "") -> str:
    """갭 표와 항목별 상세는 코드가 만들고, 전략 글만 모델이 쓴 것을 붙인다."""
    parts = ["# 이력서 갭 분석과 면접 대비", "", "## 갭 표", "",
             "| 요구 사항 | 판정 | 이력서 근거 | 갭 |", "| --- | --- | --- | --- |"]
    for f in findings:
        parts.append(f"| {_cell(lines[f['jd_id']])} | {f['verdict']} | "
                     f"{_cell(' / '.join(f['evidence']))} | {_cell(f['gap'])} |")
    parts += ["", "## 전직 전략", "", strategy.strip(), "", *([research, ""] if research else []), "## 항목별 준비"]
    for f in findings:
        parts += ["", f"### {_cell(lines[f['jd_id']])} ({f['verdict']})", ""]
        if f["transfer"]:
            parts.append(f"- **이어지는 경험:** {f['transfer']}")
        if f["action"]:
            parts.append(f"- **보완 행동:** {f['action']}")
        if f.get("research_used"):
            parts.append(f"- **사전 조사 반영:** {f['research_used']}")
        for q in f["questions"]:
            parts += [f"- **예상 질문:** {q['question']}", f"  - 답변 방향: {q['answer_guide']}"]
        if f["sources"]:
            parts.append("- **참고:** " + ", ".join(link_in(u) for u in f["sources"]))
    return "\n".join(parts)
