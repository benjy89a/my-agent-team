"""분석 전 웹 조사. 공고만 읽고 이력서는 받지 않는다. 실패해도 예외를 내지 않고 실패 기록을 돌려준다."""

from __future__ import annotations

import re
import time
from concurrent.futures import ThreadPoolExecutor
from itertools import zip_longest
from typing import Any

from core import (
    MAX_FOLLOWUPS, MAX_NOTES, MAX_QUESTIONS, MAX_RESEARCH_ROUNDS, RESEARCH_KINDS, drop_fake_links, link_in, timed,
)

NO_DATA = "자료 없음"
COMPANY = "회사와 제품"


def clean_questions(plan: dict, lines: dict[int, str]) -> tuple[str, list[dict]]:
    """공고에 없는 회사 이름과 그 질문을 빼고, 종류가 골고루 남게 질문 수를 자른다."""
    company = plan["company"].strip()
    if not company or company.casefold() not in "\n".join(lines.values()).casefold():
        company = ""
    groups = [[q for q in plan["questions"] if q["kind"] == k and q["query"].strip()]
              for k in RESEARCH_KINDS if k != COMPANY or company]
    mixed = [q for row in zip_longest(*groups) for q in row if q]
    return company, mixed[:MAX_QUESTIONS]


def clean_notes(notes: list[dict], results: list[dict]) -> list[dict]:
    """실제 검색 결과에 있던 URL 만 남긴다. 출처가 하나도 없는 내용은 버린다."""
    real = {r["url"] for r in results}
    kept = [{"text": drop_fake_links(n["text"].strip(), real), "urls": [u for u in dict.fromkeys(n["urls"]) if u in real]} for n in notes]
    return [n for n in kept if n["text"] and n["urls"]]


def run_research(lines: dict[int, str], agents: Any) -> dict:
    """질문 나누기 → 질문마다 동시에 검색하고 정리 → 모자란 질문만 한 번 더, 순서로 조사한다."""
    out: dict[str, Any] = {"status": "완료", "error": "", "company": "", "items": [], "searches": 0, "rounds": 0,
                           "spans": []}
    t0 = time.time()

    def study(i: int, query: str) -> dict:
        """질문 하나를 검색하고 정리한다. 여기서 난 오류는 다른 질문에 번지지 않는다."""
        item, start = out["items"][i], time.time()
        got = {"i": i, "query": query, "hits": 0, "notes": [], "followup": "", "error": ""}
        name = f"조사 {i + 1}" + (" (추가)" if item["queries"] else "")
        span = {"name": name, "start": start, "end": start, "tokens": 0}
        try:
            results = agents.search(query)
            got["hits"] = len(results)
            if results:
                known = [n["text"] for n in item["notes"]]
                digest, span = timed(name, agents.research_digest, item["question"], results, known)
                got.update(notes=clean_notes(digest["notes"], results), followup=digest["followup"].strip())
            else:  # 무료 검색은 가끔 빈 결과를 준다. 같은 검색어로 한 번 더 해 본다
                got["followup"] = query
        except Exception as e:
            got.update(error=f"{type(e).__name__}: {e}"[:300], followup=query)
        return {**got, "span": {**span, "start": start, "end": time.time()}}

    try:
        plan, span = timed("조사 기획", agents.research_plan, lines)
        out["spans"].append(span)
        out["company"], questions = clean_questions(plan, lines)
        if not questions:
            raise ValueError("조사할 질문을 만들지 못했습니다")
        out["items"] = [{"kind": q["kind"], "question": q["question"], "queries": [], "hits": 0, "notes": [], "error": ""}
                        for q in questions]
        todo = [(i, q["query"]) for i, q in enumerate(questions)]
        while todo and out["rounds"] < MAX_RESEARCH_ROUNDS:
            out["rounds"] += 1
            out["searches"] += len(todo)
            with ThreadPoolExecutor(max_workers=len(todo)) as pool:
                done = list(pool.map(lambda t: study(*t), todo))
            for d in done:
                item = out["items"][d["i"]]
                item["queries"].append(d["query"])
                item["hits"] += d["hits"]
                item["notes"] = (item["notes"] + d["notes"])[:MAX_NOTES]
                item["error"] = d["error"]  # 다시 해서 성공하면 지워진다
                out["spans"].append(d["span"])
            # 아무것도 못 찾은 질문부터 추가 조사 횟수를 쓴다
            again = sorted((d for d in done if d["followup"]), key=lambda d: bool(out["items"][d["i"]]["notes"]))
            todo = [(d["i"], d["followup"]) for d in again[:MAX_FOLLOWUPS]]
        errors = [x["error"] for x in out["items"] if x["error"]]
        if not any(x["notes"] for x in out["items"]):
            out["status"] = "실패"
            out["error"] = errors[0] if errors else "검색 결과에서 쓸 만한 자료를 얻지 못했습니다"
        elif errors:
            out["status"], out["error"] = "일부 실패", errors[0]
    except Exception as e:  # 조사는 보조 자료라서 실패해도 분석을 멈추지 않는다
        out["status"], out["error"] = "실패", f"{type(e).__name__}: {e}"[:300]
    out["seconds"] = time.time() - t0
    out["tokens"] = sum(s["tokens"] for s in out["spans"])
    return out


def empty_reason(item: dict) -> str:
    """자료를 못 찾은 이유. 검색이 안 된 것과 읽어도 답이 없던 것을 구별한다."""
    if item["error"]:
        return f"{NO_DATA} (조사 중 오류)"
    return f"{NO_DATA} (검색 결과 {item['hits']}건{'에 답이 없음' if item['hits'] else ''})"


def research_urls(research: dict | None) -> set[str]:
    return {u for x in (research or {}).get("items", []) for n in x["notes"] for u in n["urls"]}


def research_text(research: dict | None) -> str:
    """기획, 워커, 종합, 단일 에이전트에게 똑같이 건네는 조사 결과. 얻은 것이 없으면 빈 문자열."""
    if not research_urls(research):
        return ""
    out = []
    for x in research["items"]:
        out.append(f"({x['kind']}) {x['question']}")
        out += [f"- {n['text']} [출처: {' , '.join(n['urls'])}]" for n in x["notes"]] or [f"- {NO_DATA}"]
    return "\n".join(out)


def research_log(research: dict) -> str:
    if research["status"] == "실패":
        return f"⓪ 조사 실패: {research['error']} → 조사 없이 분석을 계속합니다"
    notes = sum(len(x["notes"]) for x in research["items"])
    empty = sum(not x["notes"] for x in research["items"])
    return (f"⓪ 조사{' (일부 실패)' if research['error'] else ''}: 질문 {len(research['items'])}개, 검색 {research['searches']}번, "
            f"{research['rounds']}바퀴, 알아낸 내용 {notes}개, {NO_DATA} {empty}개, {research['tokens']:,}토큰, {research['seconds']:.0f}초")


def render_research(research: dict | None) -> str:
    """보고서와 화면에 싣는 조사 요약, 검색어, 출처."""
    if not research:
        return ""
    out = ["## 사전 조사", ""]
    if research["error"]:
        reason = re.sub(r"\s+", " ", research["error"])
        out += [f"**조사 {research['status']}:** {reason}", ""]
    if research["status"] == "실패":
        out += ["아래 분석은 조사 자료 없이 했다.", ""]
    for x in research["items"]:
        out += [f"**{x['kind']}: {x['question']}**", ""]
        out += [f"- {n['text']} ({', '.join(link_in(u) for u in n['urls'])})" for n in x["notes"]] or [f"- {empty_reason(x)}"]
        out += [f"- 검색어: {' / '.join(f'`{q}`' for q in x['queries'])}", ""] if x["queries"] else [""]
    return "\n".join(out).rstrip()
