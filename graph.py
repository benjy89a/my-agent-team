"""에이전트 팀: 조사 → 기획 → 워커(동시) → 점검 → (걸린 워커만 재작업) → 종합."""

from __future__ import annotations

import operator
import time
from typing import Annotated, Any, Callable, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from agents import LLMAgents
from core import (
    MAX_ROUNDS, check_findings, check_strategy, clean_plan, drop_fake_links, finalize, mask_resume, number_jd,
    render_report, timed,
)
from research import render_research, research_log, research_text, research_urls, run_research

FAKE_QUOTE = "언리얼 엔진으로 출시한 게임 3종의 애니메이션 시스템 총괄"


class TeamState(TypedDict):
    lines: dict[int, str]  # 번호를 붙인 JD
    resume: str  # 개인정보를 가린 이력서
    inject_fake: bool  # 점검 시연용: 워커 1의 첫 결과에 가짜 인용을 넣는다
    research: dict | None  # 사전 조사 결과. None 이면 조사하고, 빈 dict 면 조사 없이 진행한다
    plan: list[dict]  # 워커마다 {"title", "jd_ids", "brief"}
    todo: list[int]  # 이번 바퀴에 일할 워커 번호
    round: int
    works: Annotated[list[dict], operator.add]  # 워커가 돌려준 모든 결과. 재작업해도 처음 결과를 남긴다
    checks: Annotated[list[dict], operator.add]  # 점검에서 걸린 기록
    spans: Annotated[list[dict], operator.add]  # LLM을 쓴 단계마다 시작, 끝, 토큰
    findings: list[dict]
    report: str
    log: Annotated[list[str], operator.add]


class ResearchInput(TypedDict):
    """조사 노드가 볼 수 있는 상태. 이력서는 여기에 없으므로 전달되지 않는다."""

    lines: dict[int, str]
    research: dict | None


class WorkerInput(TypedDict):
    idx: int
    section: dict
    others: list[str]
    lines: dict[int, str]
    resume: str
    round: int
    previous: list[dict]
    problems: list[dict]
    research: str
    inject_fake: bool


def latest(works: list[dict]) -> dict[int, dict]:
    """워커마다 가장 최근 바퀴의 결과만 남긴다."""
    out: dict[int, dict] = {}
    for w in sorted(works, key=lambda w: w["round"]):
        out[w["idx"]] = w
    return out


def assign(state: TeamState) -> Any:
    """todo 에 든 워커를 Send 로 동시에 띄운다. 할 일이 없으면 종합으로 간다."""
    if not state["todo"]:
        return "synthesize"
    last = latest(state["works"])
    return [
        Send("worker", {
            "idx": i, "section": state["plan"][i], "lines": state["lines"], "resume": state["resume"],
            "others": [s["title"] for j, s in enumerate(state["plan"]) if j != i],
            "round": state["round"], "inject_fake": state["inject_fake"], "research": research_text(state["research"]),
            "previous": last[i]["findings"] if i in last else [],
            "problems": [c for c in state["checks"] if c["idx"] == i and c["round"] == state["round"] - 1],
        })
        for i in state["todo"]
    ]


def build_graph(agents: Any):
    def research(state: ResearchInput) -> dict:
        if state["research"] is not None:
            return {}
        result = run_research(state["lines"], agents)
        return {"research": result, "log": [research_log(result)]}

    def plan(state: TeamState) -> dict:
        raw, span = timed("기획", agents.plan, state["lines"], research_text(state["research"]))
        sections = clean_plan(raw, state["lines"])
        if not sections:
            raise ValueError("JD에서 요구 사항을 찾지 못했습니다. 자격 요건이 들어 있는지 확인해 주세요.")
        return {"plan": sections, "todo": list(range(len(sections))), "round": 1, "spans": [span],
                "log": [f"① 기획: 워커 {len(sections)}명, 요구 사항 {sum(len(s['jd_ids']) for s in sections)}개"]}

    def worker(w: WorkerInput) -> dict:
        name = f"워커 {w['idx'] + 1}" + (" (재작업)" if w["round"] > 1 else "")
        start = time.time()
        try:
            r, span = timed(name, agents.work, w["section"], w["lines"], w["resume"], w["others"],
                            w["previous"], w["problems"], w["research"])
            r["error"] = ""
        except Exception as e:  # 한 명이 실패해도 나머지 결과는 살리고, 점검이 이 워커만 다시 부른다
            r = {"findings": [], "queries": [], "found": [], "error": f"{type(e).__name__}: {e}"[:300]}
            span = {"name": name, "start": start, "end": time.time(), "tokens": 0}
        if w["inject_fake"] and w["idx"] == 0 and w["round"] == 1 and r["findings"]:
            r["findings"][0]["evidence"] = [FAKE_QUOTE]
        seconds = span["end"] - span["start"]
        done = f"오류 ({r['error'][:60]})" if r["error"] else f"검색 {len(r['queries'])}번, {span['tokens']:,}토큰, {seconds:.0f}초"
        return {"works": [{**r, "idx": w["idx"], "round": w["round"], "start": span["start"], "end": span["end"],
                           "tokens": span["tokens"]}],
                "spans": [span], "log": [f"② {name} «{w['section']['title']}»: {done}"]}

    def review(state: TeamState) -> dict:
        last, checks = latest(state["works"]), []
        for i in state["todo"]:
            for p in check_findings(last[i]["findings"], state["plan"][i]["jd_ids"], state["resume"]):
                checks.append({**p, "idx": i, "round": state["round"]})
        failed = sorted({c["idx"] for c in checks})
        if failed and state["round"] < MAX_ROUNDS:
            return {"checks": checks, "todo": failed, "round": state["round"] + 1,
                    "log": [f"③ 점검: {len(checks)}건 걸림 → 워커 {', '.join(str(i + 1) for i in failed)}만 다시"]}
        return {"checks": checks, "todo": [],
                "log": [f"③ 점검: {'남은 문제 ' + str(len(checks)) + '건은 코드로 막음' if checks else '통과'}"]}

    def synthesize(state: TeamState) -> dict:
        found: dict[int, set[str]] = {}
        for w in state["works"]:  # 재작업은 검색하지 않으므로 첫 작업의 URL 도 인정한다
            found.setdefault(w["idx"], set()).update(w["found"])
        researched, findings = research_urls(state["research"]), []
        for i, w in latest(state["works"]).items():
            findings += finalize(w["findings"], state["plan"][i]["jd_ids"], state["resume"], found[i], researched)
        findings.sort(key=lambda f: f["jd_id"])
        raw, span = timed("종합", agents.synthesize, findings, state["lines"], research_text(state["research"]))
        strategy, bad = check_strategy(drop_fake_links(raw, researched.union(*found.values())), state["resume"])
        report = render_report(findings, state["lines"], strategy, render_research(state["research"]))
        return {"findings": findings, "report": report, "spans": [span],
                "log": [f"④ 종합: 판정 {len(findings)}개, 보고서 {len(report):,}자, 원문과 다른 인용 {bad}곳"]}

    g = StateGraph(TeamState)
    g.add_node("research", research, input_schema=ResearchInput)
    for name, fn in (("plan", plan), ("worker", worker), ("review", review), ("synthesize", synthesize)):
        g.add_node(name, fn)
    g.add_edge(START, "research")
    g.add_edge("research", "plan")
    g.add_conditional_edges("plan", assign, ["worker", "synthesize"])
    g.add_edge("worker", "review")
    g.add_conditional_edges("review", assign, ["worker", "synthesize"])
    g.add_edge("synthesize", END)
    return g.compile()


def max_parallel(works: list[dict]) -> int:
    """실행 시각이 겹친 워커 수의 최댓값."""
    return max((sum(o["start"] <= w["start"] < o["end"] for o in works) for w in works), default=0)


def run_team(jd: str, resume: str, *, research: dict | None = None, inject_fake: bool = False, agents: Any = None,
             on_log: Callable[[str], None] | None = None) -> dict:
    """research 에 이미 한 조사 결과를 주면 다시 쓰고, 빈 dict 를 주면 조사하지 않는다."""
    state: Any = {"research": research, "lines": number_jd(jd), "resume": mask_resume(resume), "inject_fake": inject_fake, "plan": [],
                  "todo": [], "round": 0, "works": [], "checks": [], "spans": [], "findings": [], "report": "", "log": []}
    t0, seen = time.time(), 0
    for state in build_graph(agents or LLMAgents()).stream(state, stream_mode="values"):
        for line in state["log"][seen:]:
            if on_log:
                on_log(line)
        seen = len(state["log"])
    # 조사에 든 토큰과 시간은 state["research"] 에 따로 있고, 아래 합계에는 넣지 않는다
    spent = state["research"]["seconds"] if research is None else 0
    return {**state, "seconds": time.time() - t0 - spent, "searches": sum(len(w["queries"]) for w in state["works"]),
            "tokens": sum(s["tokens"] for s in state["spans"]), "parallel": max_parallel(state["works"])}
