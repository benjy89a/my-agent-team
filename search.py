"""Free web search tool built with DuckDuckGo (ddgs) + trafilatura content extraction.

Returns Tavily-compatible JSON:
    {
        "query": "...",
        "results": [
            {"title": "...", "url": "https://...", "content": "...", "score": 0.95}
        ]
    }
"""

from __future__ import annotations

import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Literal

import httpx
import trafilatura
from ddgs import DDGS
from langchain_core.tools import BaseTool, tool

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)


def _clean_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _fetch_page_content(url: str, *, timeout: float = 5.0, max_chars: int = 1800) -> str:
    """URL 에서 HTML 본문을 내려받아 광고/메뉴를 걷어낸 텍스트를 추출한다. 실패 시 빈 문자열 반환."""
    if not url.startswith(("http://", "https://")):
        return ""
    try:
        with httpx.Client(
            timeout=timeout,
            follow_redirects=True,
            headers={"User-Agent": USER_AGENT, "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8"},
        ) as client:
            resp = client.get(url)
            resp.raise_for_status()
            ctype = resp.headers.get("content-type", "").lower()
            if "text/html" not in ctype and "application/xhtml" not in ctype and "text/plain" not in ctype:
                return ""
            html = resp.text
    except Exception:
        return ""

    try:
        extracted = trafilatura.extract(
            html,
            url=url,
            include_comments=False,
            include_tables=True,
            favor_precision=False,
        )
    except Exception:
        extracted = None

    if not extracted:
        return ""
    cleaned = _clean_whitespace(extracted)
    return cleaned[:max_chars]


def _ddgs_search(
    query: str,
    *,
    max_results: int = 5,
    topic: Literal["general", "news"] = "general",
    retries: int = 2,
) -> list[dict[str, Any]]:
    """DuckDuckGo 검색 결과를 가져온다. 일시적 오류 시 짧게 재시도한다."""
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            with DDGS() as ddgs_client:
                if topic == "news":
                    raw = list(ddgs_client.news(query, max_results=max_results) or [])
                else:
                    raw = list(ddgs_client.text(query, max_results=max_results) or [])
            return raw
        except Exception as exc:  # pragma: no cover - network transient errors
            last_err = exc
            if attempt + 1 < retries:
                time.sleep(0.8 * (attempt + 1))
    if last_err is not None:
        return []
    return []


def web_search_raw(
    query: str,
    *,
    max_results: int = 5,
    topic: Literal["general", "news"] = "general",
    fetch_content: bool = True,
    max_content_chars: int = 1800,
    timeout: float = 5.0,
) -> dict[str, Any]:
    """DuckDuckGo 로 검색하고, 가능하면 각 페이지 본문을 병렬 추출해 Tavily 형식으로 돌려준다."""
    raw_items = _ddgs_search(query, max_results=max_results, topic=topic)

    normalized: list[dict[str, Any]] = []
    seen_urls: set[str] = set()
    for item in raw_items:
        url = str(item.get("href") or item.get("url") or "").strip()
        if not url or url in seen_urls:
            continue
        seen_urls.add(url)
        normalized.append(
            {
                "title": str(item.get("title") or "").strip(),
                "url": url,
                "snippet": _clean_whitespace(str(item.get("body") or item.get("snippet") or "")),
            }
        )

    extracted_texts: list[str] = [""] * len(normalized)
    if fetch_content and normalized:
        workers = min(len(normalized), 6)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = [
                pool.submit(
                    _fetch_page_content,
                    item["url"],
                    timeout=timeout,
                    max_chars=max_content_chars,
                )
                for item in normalized
            ]
            for i, fut in enumerate(futures):
                try:
                    extracted_texts[i] = fut.result()
                except Exception:
                    extracted_texts[i] = ""

    results: list[dict[str, Any]] = []
    for idx, item in enumerate(normalized):
        body = extracted_texts[idx]
        snippet = item["snippet"]
        # 본문 추출이 성공하고 스니펫보다 풍부하면 본문을 쓰고, 막힌 사이트는 스니펫으로 대체
        content = body if len(body) >= max(len(snippet), 80) else (snippet or body)
        score = round(max(0.50, 0.98 - idx * 0.08), 2)
        results.append(
            {
                "title": item["title"],
                "url": item["url"],
                "content": content[:max_content_chars],
                "score": score,
            }
        )

    return {"query": query, "results": results}


def make_web_search_tool(
    *,
    max_results: int = 5,
    topic: Literal["general", "news"] = "general",
    fetch_content: bool = True,
    max_content_chars: int = 1800,
) -> BaseTool:
    """LangChain 에이전트(create_agent)에 바로 넘길 수 있는 무료 웹 검색 도구를 생성한다."""

    @tool("web_search")
    def web_search(query: str) -> str:
        """웹에서 최신 정보를 검색하고 제목, URL, 본문 요약을 JSON 으로 돌려줍니다.

        Args:
            query: 짧고 구체적인 검색어 (영어 자료가 많은 주제는 영어로 검색)
        """
        payload = web_search_raw(
            query,
            max_results=max_results,
            topic=topic,
            fetch_content=fetch_content,
            max_content_chars=max_content_chars,
        )
        return json.dumps(payload, ensure_ascii=False)

    return web_search
