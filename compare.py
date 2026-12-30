"""팀과 단일 에이전트를 같은 입력으로 비교한다.

python compare.py                      입력 4개를 2회씩. 조사 결과 하나를 팀과 단일에 똑같이 준다
python compare.py --no-research        조사 없이 비교 (REPORT.md 의 1차 비교)
python compare.py --inputs small_rigger --runs 1
python compare.py --demo-fake          가짜 인용을 넣어 점검 시연
조사한 실행은 {입력}_research_{회차}, 조사 없는 실행은 {입력}_{회차} 로 저장한다.
이미 저장된 실행은 건너뛰고 덮어쓰지 않는다.
python compare.py --summary            저장된 결과만 다시 집계
"""

from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from agents import MODEL
from baseline import run_single
from core import number_jd, quote_in_resume
from graph import run_team

ROOT = Path(__file__).parent
OUTPUT = ROOT / "output"
RANK = {"부족": 0, "전환 가능": 1, "충족": 2}


def load_inputs() -> dict[str, dict]:
    items = json.loads((ROOT / "data" / "inputs.json").read_text(encoding="utf-8"))
    for x in items:
        for part in ("jd", "resume"):
            x[part] = (ROOT / "data" / f"{x['id']}_{part}.md").read_text(encoding="utf-8")
    return {x["id"]: x for x in items}


def truth_by_id(truth: dict[str, str], lines: dict[int, str]) -> dict[int, str]:
    out = {}
    for key, verdict in truth.items():
        hits = [i for i, s in lines.items() if key in s]
        if len(hits) != 1:
            raise ValueError(f"정답 키가 JD 한 줄과 맞지 않습니다: {key}")
        out[hits[0]] = verdict
    return out


def measure(run: dict, first: list[dict], resume: str, truth: dict[int, str]) -> dict[str, Any]:
    got = {f["jd_id"]: f["verdict"] for f in run["findings"]}
    diff = [RANK[got[i]] - RANK[v] for i, v in truth.items() if got.get(i) in RANK]
    quotes = [q for f in first for q in f["evidence"]]
    return {
        "요구 사항 수": len(truth),
        "맞은 판정": diff.count(0),
        "후한 판정": sum(d > 0 for d in diff),
        "박한 판정": sum(d < 0 for d in diff),
        "빠뜨린 요구 사항": sum(i not in got for i in truth),
        "첫 결과의 인용 수": len(quotes),
        "원문과 일치한 인용": sum(quote_in_resume(q, resume) for q in quotes),
        "점검에 걸린 수": sum(c["round"] == 1 for c in run["checks"]),
        "검색 횟수": run["searches"],
        "토큰": run["tokens"],
        "시간(초)": round(run["seconds"]),
    }


def stem_of(input_id: str, n: int, research: bool, inject_fake: bool = False) -> str:
    tag = "_research" if research else ""
    return f"demo_fake_quote{tag}" if inject_fake else f"{input_id}{tag}_{n}"


def load_run(path: Path) -> dict:
    """저장된 실행을 읽는다. 조사 단계가 생기기 전 파일에는 빈 값을 채운다."""
    data = json.loads(path.read_text(encoding="utf-8"))
    data["team"].setdefault("research", {})
    for kind in ("team", "single"):
        for f in data.get(kind, {}).get("findings", []):
            f.setdefault("research_used", "")
    return data


def compare(x: dict, n: int, inject_fake: bool = False, research: bool = True) -> dict:
    team = run_team(x["jd"], x["resume"], inject_fake=inject_fake, research=None if research else {})
    single = run_single(x["jd"], x["resume"], team["searches"], research=team["research"])
    truth = truth_by_id(x["truth"], number_jd(x["jd"]))
    first = [f for w in team["works"] if w["round"] == 1 for f in w["findings"]]
    out = {"input": x["id"], "run": n, "model": MODEL, "inject_fake": inject_fake, "team": team, "single": single,
           "metrics": {"team": measure(team, first, team["resume"], truth),
                       "single": measure(single, single["first"], team["resume"], truth)}}
    stem = stem_of(x["id"], n, research, inject_fake)
    (OUTPUT / f"{stem}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for kind in ("team", "single"):
        (OUTPUT / f"{stem}_{kind}.md").write_text(out[kind]["report"], encoding="utf-8")
    print(f"완료: {stem}")
    return out


def table(metrics: dict[str, dict]) -> str:
    rows = ["| 지표 | 팀 | 단일 |", "| --- | ---: | ---: |"]
    return "\n".join(rows + [f"| {k} | {v:,} | {metrics['single'][k]:,} |" for k, v in metrics["team"].items()])


def summary(research: bool = False) -> str:
    """입력마다 실행을 합쳐 한 줄로 보여 준다. 판정은 합계, 토큰과 시간은 평균이다."""
    rows = ["| 입력 | 실행 | 워커 수 | 맞은 판정 (팀/단일) | 후한 판정 | 박한 판정 | 누락 | 인용 일치 (팀/단일) | 평균 검색 | 평균 토큰 | 평균 시간(초) |",
            "| --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    groups: list[tuple[str, list[dict]]] = []
    for x in load_inputs().values():
        runs = [load_run(p) for p in sorted(OUTPUT.glob(stem_of(x["id"], 0, research)[:-1] + "[0-9]*.json"))]
        if runs:
            groups.append((x["title"], runs))
    groups.append(("**전체**", [r for _, rs in groups for r in rs]))
    for title, runs in groups:
        def total(kind: str, key: str) -> int:
            return sum(r["metrics"][kind][key] for r in runs)

        def both(key: str) -> str:
            return f"{total('team', key)} / {total('single', key)}"

        def mean(key: str) -> str:
            return " / ".join(f"{total(k, key) / len(runs):,.0f}" for k in ("team", "single"))

        n = total("team", "요구 사항 수")
        quotes = " / ".join(f"{total(k, '원문과 일치한 인용')}/{total(k, '첫 결과의 인용 수')}" for k in ("team", "single"))
        workers = "" if title == "**전체**" else ", ".join(str(len(r["team"]["plan"])) for r in runs)
        rows.append(f"| {title} | {len(runs)} | {workers} | {both('맞은 판정')} (총 {n}) | {both('후한 판정')} | {both('박한 판정')} | "
                    f"{both('빠뜨린 요구 사항')} | {quotes} | {mean('검색 횟수')} | {mean('토큰')} | {mean('시간(초)')} |")
    if research:  # 양쪽이 함께 쓴 조사 비용은 위 표의 토큰과 시간에 들어 있지 않다
        used = [r["team"]["research"] for _, runs in groups[:-1] for r in runs]
        rows += ["", f"사전 조사(팀과 단일이 함께 씀) 평균: {sum(u['tokens'] for u in used) / len(used):,.0f}토큰, "
                 f"{sum(u['seconds'] for u in used) / len(used):.0f}초, 검색 {sum(u['searches'] for u in used) / len(used):.1f}번"]
    return "\n".join(rows)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
    inputs = load_inputs()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--inputs", nargs="+", choices=list(inputs), default=list(inputs))
    p.add_argument("--runs", type=int, default=2)
    p.add_argument("--demo-fake", action="store_true")
    p.add_argument("--summary", action="store_true")
    p.add_argument("--no-research", action="store_true")
    a = p.parse_args()
    research = not a.no_research
    OUTPUT.mkdir(exist_ok=True)
    if a.demo_fake:
        if (OUTPUT / f"{stem_of('', 1, research, True)}.json").exists():
            sys.exit("이미 저장된 시연이 있습니다. 덮어쓰지 않습니다.")
        compare(inputs["unreal_ta"], 1, inject_fake=True, research=research)
        sys.exit()
    if not a.summary:
        # 조사는 실행마다 검색 5개를 한꺼번에 보낸다. 무료 검색이 막히지 않게 동시에 도는 실행을 줄인다
        with ThreadPoolExecutor(max_workers=2 if research else 4) as pool:
            jobs = {f"{i}_{n}": pool.submit(compare, inputs[i], n, False, research) for n in range(1, a.runs + 1) for i in a.inputs
                    if not (OUTPUT / f"{stem_of(i, n, research)}.json").exists()}
        failed = {k: j.exception() for k, j in jobs.items() if j.exception()}
        for k, e in failed.items():
            print(f"실패: {k}: {type(e).__name__}: {str(e)[:120]}")
    done = False
    for mode in ((False, True) if a.summary else (research,)):
        if any(p for i in inputs for p in OUTPUT.glob(stem_of(i, 0, mode)[:-1] + "[0-9]*.json")):
            done, text = True, summary(mode)
            (OUTPUT / ("summary_research.md" if mode else "summary.md")).write_text(text + "\n", encoding="utf-8")
            print(text)
    if not done:
        sys.exit("집계할 실행 결과가 없습니다.")
    if not a.summary and failed:
        sys.exit(1)
