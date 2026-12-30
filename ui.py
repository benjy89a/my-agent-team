"""데모 화면의 배지, 카드, 표. 저장된 판정을 그리기만 하고 내용은 바꾸지 않는다."""

import re
from html import escape

VERDICTS = {"충족": ("ok", "✓"), "전환 가능": ("mid", "◐"), "부족": ("bad", "✕"), "확인 필요": ("none", "?")}

CSS = """<style>
.jd {font-size:.95rem; line-height:1.6; word-break:keep-all; overflow-wrap:anywhere;}
.jd * {box-sizing:border-box;}
.jd .badge {display:inline-block; padding:.12rem .6rem; border-radius:999px; font-weight:700; font-size:.84rem; white-space:nowrap;}
.jd .ok {background:#D3F0DD; color:#0F5A32;} .jd .mid {background:#FCE9B4; color:#6B4200;}
.jd .bad {background:#FAD4D4; color:#8E1616;} .jd .none {background:#E3E6EA; color:#3F464D;}
.jd .off {font-size:.8rem; margin-left:.35rem; white-space:nowrap; font-weight:700; text-decoration:underline; text-underline-offset:3px;}
.jd .tiles {display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:.7rem;}
.jd .tile {padding:.7rem .95rem; border-radius:12px; border:1px solid rgba(128,128,128,.28);}
.jd .tile b {display:block; font-size:1.7rem; line-height:1.3;} .jd .tile small {opacity:.75;}
.jd .stack {display:flex; gap:3px; height:14px; margin-top:.8rem;}
.jd .stack i {border-radius:4px;} .jd .stack .ok {background:#3BA668;} .jd .stack .mid {background:#E3A91C;}
.jd .stack .bad {background:#D64545;} .jd .stack .none {background:#9AA1A9;}
.jd table {width:100%; border-collapse:collapse;} .jd th {text-align:left; font-size:.82rem; opacity:.7;}
.jd th, .jd td {padding:.5rem .6rem; border:0; border-bottom:1px solid rgba(128,128,128,.22); vertical-align:middle;}
.jd tr.split td {background:rgba(240,170,30,.15);} .jd tr.split td:first-child {box-shadow:inset 4px 0 #E3A91C; font-weight:600;}
.jd .card {border:1px solid rgba(128,128,128,.28); border-left:5px solid #9AA1A9; border-radius:12px; padding:.9rem 1.1rem; margin-bottom:.8rem;}
.jd .card.e-ok {border-left-color:#3BA668;} .jd .card.e-mid {border-left-color:#E3A91C;} .jd .card.e-bad {border-left-color:#D64545;}
.jd .top {display:flex; flex-wrap:wrap; gap:.4rem .7rem; align-items:center; justify-content:space-between; margin-bottom:.55rem;}
.jd .title {font-weight:700; font-size:1.05rem; flex:1 1 220px;}
.jd .pair {display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:.6rem 1.3rem;}
.jd .who {font-weight:700; margin-right:.4rem;}
.jd .field {margin-top:.55rem;}
.jd .label {display:inline-block; font-size:.76rem; font-weight:700; padding:.05rem .5rem; border-radius:5px; margin-right:.4rem;}
.jd .l-gap {background:#FAD4D4; color:#8E1616;} .jd .l-transfer {background:#FCE9B4; color:#6B4200;}
.jd .l-action {background:#CFE4F7; color:#0D467A;} .jd .l-quote {background:#E3E6EA; color:#3F464D;}
.jd .l-ask {background:#E3DBF5; color:#472B86;} .jd .l-etc {background:#D5EEEA; color:#0E524A;}
.jd .quote {margin:.3rem 0 0; padding:.3rem .7rem; border-left:3px solid #9AA1A9; background:rgba(128,128,128,.09); border-radius:0 6px 6px 0; font-size:.9rem;}
.jd .guide {margin:.15rem 0 .4rem .9rem; font-size:.9rem; opacity:.85;}
.jd details {margin-top:.65rem; border-top:1px dashed rgba(128,128,128,.4); padding-top:.45rem;}
.jd summary {cursor:pointer; font-size:.87rem; font-weight:600; opacity:.8;}
.jd .bar {display:flex; align-items:center; gap:.5rem;} .jd .bar i {height:12px; border-radius:3px; min-width:2px;}
.jd .bar .t {background:#2F7FB8;} .jd .bar .s {background:#7D8790;} .jd .bar span {font-variant-numeric:tabular-nums; white-space:nowrap;}
</style>"""


def bare(text: str) -> str:
    return text.lstrip("-# ").strip()


def rich(text: str) -> str:
    """모델이 쓴 글은 모두 이스케이프하고, 굵은 글씨와 줄바꿈만 살린다."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escape(text.strip())).replace("\n", "<br>")


def first(text: str) -> str:
    """첫 문장. 접힌 카드에 보이는 한 줄이며 전문은 펼치면 나온다."""
    m = re.match(r".+?[.!?](?=\s|$)", text.strip(), flags=re.S)
    return m.group(0) if m else text.strip()


def wrap(body: str) -> str:
    return f'<div class="jd">{body}</div>'


def badge(verdict: str) -> str:
    kind, mark = VERDICTS[verdict]
    return f'<span class="badge {kind}">{mark} {verdict}</span>'


def judged(finding: dict | None, answer: str) -> str:
    """판정 배지. 정답과 다를 때만 표시를 붙인다."""
    if not finding:
        return "판정 없음"
    return badge(finding["verdict"]) + ("" if finding["verdict"] == answer else '<span class="off">정답과 다름</span>')


def field(kind: str, label: str, text: str) -> str:
    return f'<div class="field"><span class="label l-{kind}">{label}</span>{rich(text)}</div>' if text else ""


def quotes(finding: dict) -> str:
    if not finding["evidence"]:
        return ""
    return ('<div class="field"><span class="label l-quote">이력서 인용</span>'
            + "".join(f'<div class="quote">{rich(bare(q))}</div>' for q in finding["evidence"]) + "</div>")


def reason(finding: dict) -> str:
    """판정의 근거 전문"""
    return (quotes(finding) + field("transfer", "이어지는 경험", finding["transfer"]) + field("gap", "갭", finding["gap"])
            or '<div class="field">인용과 갭이 없습니다.</div>')


def details(label: str, body: str, opened: bool = False) -> str:
    return f'<details{" open" if opened else ""}><summary>{label}</summary>{body}</details>'


def tiles(items: list[tuple[str, str]]) -> str:
    return '<div class="tiles">' + "".join(f'<div class="tile"><small>{escape(k)}</small><b>{escape(v)}</b></div>' for k, v in items) + "</div>"


def verdict_counts(findings: list[dict]) -> str:
    counts = {v: sum(f["verdict"] == v for f in findings) for v in VERDICTS}
    boxes = "".join(f'<div class="tile">{badge(v)}<b>{n}</b></div>' for v, n in counts.items() if n or v != "확인 필요")
    bar = "".join(f'<i class="{VERDICTS[v][0]}" style="flex:{n}"></i>' for v, n in counts.items() if n)
    return wrap(f'<div class="tiles">{boxes}</div><div class="stack">{bar}</div>')


def is_split(a: dict | None, b: dict | None) -> bool:
    return (a and a["verdict"]) != (b and b["verdict"])


def overview(truth: dict[int, str], lines: dict[int, str], team: dict[int, dict], single: dict[int, dict]) -> str:
    """모든 요구 사항의 정답과 두 판정을 한 표에 모은다."""
    def right(side: dict[int, dict]) -> str:
        return f"{sum(i in side and side[i]['verdict'] == v for i, v in truth.items())} / {len(truth)}"

    rows = "".join(
        f'<tr{" class=split" if is_split(team.get(i), single.get(i)) else ""}><td>{rich(bare(lines[i]))}</td><td>{badge(v)}</td>'
        f"<td>{judged(team.get(i), v)}</td><td>{judged(single.get(i), v)}</td></tr>" for i, v in truth.items())
    n = sum(is_split(team.get(i), single.get(i)) for i in truth)
    return wrap(tiles([("팀이 맞힌 판정", right(team)), ("단일이 맞힌 판정", right(single)), ("팀과 단일이 갈린 항목", f"{n}개")])
                + f"<br><table><tr><th>요구 사항</th><th>정답</th><th>팀</th><th>단일</th></tr>{rows}</table>")


def versus_card(line: str, answer: str, a: dict | None, b: dict | None, opened: bool = False) -> str:
    """한 요구 사항에 대한 팀과 단일의 판정"""
    short = "".join(f'<div><span class="who">{who}</span>{judged(f, answer)}{field("gap", "갭", first(f["gap"])) if f else ""}</div>'
                    for who, f in (("팀", a), ("단일", b)))
    full = "".join(f'<div><span class="who">{who}</span>{reason(f) if f else "판정 없음"}</div>' for who, f in (("팀", a), ("단일", b)))
    return wrap(f'<div class="card e-{VERDICTS[answer][0]}"><div class="top"><span class="title">{rich(bare(line))}</span>'
                f'<span>정답 {badge(answer)}</span></div><div class="pair">{short}</div>'
                + details("인용과 설명 전문 보기", f'<div class="pair">{full}</div>', opened) + "</div>")


def result_card(line: str, f: dict) -> str:
    """최종 결과의 한 항목. 갭과 보완 행동을 먼저 보여 준다."""
    asks = "".join(f'<div class="field"><span class="label l-ask">예상 질문</span>{rich(q["question"])}'
                   f'<div class="guide">답변 방향: {rich(q["answer_guide"])}</div></div>' for q in f["questions"])
    links = "".join(f'<div class="guide"><a href="{escape(u)}" target="_blank" rel="noopener noreferrer">{escape(u)}</a></div>'
                    for u in f["sources"] if u.startswith(("http://", "https://")))
    full = (reason(f) + field("action", "보완 행동", f["action"]) + asks + field("etc", "사전 조사 반영", f.get("research_used", ""))
            + (f'<div class="field"><span class="label l-etc">참고</span>{links}</div>' if links else ""))
    return wrap(f'<div class="card e-{VERDICTS[f["verdict"]][0]}"><div class="top"><span class="title">{rich(bare(line))}</span>{badge(f["verdict"])}</div>'
                + field("gap", "갭", first(f["gap"])) + field("action", "보완 행동", first(f["action"]))
                + details("근거, 전체 설명, 예상 질문 보기", full) + "</div>")


def worker_card(line: str, f: dict) -> str:
    return wrap(f'<div class="card e-{VERDICTS[f["verdict"]][0]}"><div class="top"><span class="title">{rich(bare(line))}</span>{badge(f["verdict"])}</div>'
                f'{quotes(f)}{field("gap", "갭", f["gap"])}</div>')


def metric_bars(metrics: dict[str, dict]) -> str:
    """지표마다 팀과 단일을 같은 눈금의 막대로 견준다."""
    def bar(v: float, top: float, side: str) -> str:
        fill = f'<i class="{side}" style="width:{70 * v / top:.0f}%"></i>' if v else ""
        return f'<div class="bar">{fill}<span>{v:,}</span></div>'

    rows = ""
    for k, a in metrics["team"].items():
        b = metrics["single"][k]
        rows += f'<tr><td>{escape(k)}</td><td>{bar(a, max(a, b), "t")}</td><td>{bar(b, max(a, b), "s")}</td></tr>'
    return wrap('<table><tr><th style="width:28%">지표</th><th style="width:36%">팀</th><th style="width:36%">단일</th></tr>' + rows + "</table>")


def strategy_parts(report: str) -> list[tuple[str, str]]:
    """보고서에서 전직 전략만 꺼내 소제목마다 나눈다. 소제목이 없으면 통째로 돌려준다."""
    text = report.partition("\n## 전직 전략\n")[2].rpartition("\n## 항목별 준비")[0].partition("\n## 사전 조사\n")[0].strip()
    head, *rest = re.split(r"^#{2,4} +(.+)$", text, flags=re.M)
    parts = [("전직 전략", head.strip())] if head.strip() else []
    return parts + [(t.strip(), b.strip()) for t, b in zip(rest[::2], rest[1::2]) if b.strip()]
