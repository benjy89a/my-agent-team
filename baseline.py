"""비교 대상: 같은 모델, 검색 도구, 판정 기준, 사전 조사 결과, 점검, 재작업 1회를 준 단일 에이전트."""

from __future__ import annotations

import time
from typing import Any

from agents import LLMAgents
from core import (
    check_findings, check_strategy, drop_fake_links, finalize, mask_resume, number_jd, render_report, timed,
)
from research import render_research, research_text, research_urls


def run_single(jd: str, resume: str, budget: int, *, research: dict | None = None, agents: Any = None) -> dict:
    """budget 은 팀이 실제로 쓴 검색 횟수, research 는 팀이 받은 것과 똑같은 조사 결과다."""
    notes, researched = research_text(research), research_urls(research)
    agents, lines, resume, t0 = agents or LLMAgents(), number_jd(jd), mask_resume(resume), time.time()

    def ids(r: dict) -> list[int]:
        # 맡은 번호가 따로 없으므로 스스로 고른 항목을 점검한다. 빠뜨린 항목은 compare.py 가 정답으로 센다.
        return list(dict.fromkeys(f["jd_id"] for f in r["findings"] if f["jd_id"] in lines))

    def check(r: dict, rnd: int) -> list[dict]:
        return [{**p, "round": rnd} for p in check_findings(r["findings"], ids(r), resume)]

    r, span = timed("단일", agents.single, lines, resume, budget, None, None, notes)
    first, checks, spans = r, check(r, 1), [span]
    if checks:
        r, span = timed("단일 (재작업)", agents.single, lines, resume, 0, r, checks, notes)
        checks += check(r, 2)
        spans.append(span)
    findings = finalize(r["findings"], ids(r), resume, set(first["found"]), researched)
    strategy, _ = check_strategy(drop_fake_links(r["strategy"], researched | set(first["found"])), resume)
    return {"lines": lines, "findings": findings, "first": first["findings"], "checks": checks, "spans": spans,
            "report": render_report(findings, lines, strategy, render_research(research)), "searches": len(first["queries"]), "budget": budget,
            "tokens": sum(s["tokens"] for s in spans), "seconds": time.time() - t0}
