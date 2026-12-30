"""데모 화면: streamlit run app.py"""

import altair as alt
import pandas as pd
import streamlit as st

import ui
from agents import MODEL
from compare import OUTPUT, load_inputs, load_run, truth_by_id
from graph import run_team
from jd_fetch import FetchError, fetch_jd
from research import NO_DATA, empty_reason
from ui import bare


def show_result(run: dict, key: str) -> None:
    lines = {int(k): v for k, v in run["lines"].items()}
    st.html(ui.verdict_counts(run["findings"]))
    st.download_button("마크다운으로 저장", run["report"], "gap_report.md", key=key)
    st.subheader("전직 전략")
    for i, (title, body) in enumerate(ui.strategy_parts(run["report"])):
        with st.expander(f"**{title}**", expanded=i == 0):
            st.markdown(body)
    st.subheader("항목별 갭과 준비")
    st.html("".join(ui.result_card(lines[f["jd_id"]], f) for f in run["findings"]))


def show_research(research: dict) -> None:
    """조사 요약, 검색어, 출처. 조사 단계가 없던 예전 결과에서는 아무것도 그리지 않는다."""
    if not research:
        return
    st.subheader("사전 조사")
    if research["status"] == "실패":
        st.warning(f"조사에 실패해 조사 자료 없이 분석했습니다. 이유: {research['error']}")
    elif research["error"]:
        st.warning(f"조사 일부가 실패했습니다. 이유: {research['error']}")
    st.caption(f"검색 {research['searches']}번 · {research['rounds']}바퀴 · {research['tokens']:,}토큰 · {research['seconds']:.0f}초 "
               "(팀의 토큰과 시간에는 넣지 않음). 이력서는 조사에 쓰지 않습니다.")
    for x in research["items"]:
        with st.expander(f"{x['kind']}: {x['question']}{'' if x['notes'] else f' · {NO_DATA}'}"):
            for n in x["notes"]:
                st.markdown(f"- {n['text']}\n" + "\n".join(f"  - 출처: <{u}>" for u in n["urls"]))
            if not x["notes"]:
                st.markdown(empty_reason(x))
            st.caption("검색어: " + " / ".join(x["queries"]))


def show_timeline(run: dict) -> None:
    spans = run["research"].get("spans", []) + run["spans"]
    t0 = min(s["start"] for s in spans)
    df = pd.DataFrame([{"단계": s["name"], "시작(초)": round(s["start"] - t0, 1), "끝(초)": round(s["end"] - t0, 1),
                        "토큰": s["tokens"], "구분": s["name"].split(" ")[0]} for s in spans])
    st.altair_chart(
        alt.Chart(df).mark_bar(cornerRadius=3).encode(
            x=alt.X("시작(초):Q", title="시작부터 지난 시간(초)"), x2="끝(초):Q",
            y=alt.Y("단계:N", sort=alt.SortField("시작(초)"), title=None, axis=alt.Axis(labelLimit=200)),
            color=alt.Color("구분:N", legend=None, scale=alt.Scale(
                domain=["조사", "기획", "워커", "종합", "단일"], range=["#4C9A73", "#7A6FB0", "#2F7FB8", "#C9772B", "#5E6B73"])),
            tooltip=["단계", "시작(초)", "끝(초)", "토큰"],
        ).properties(height=36 * len(df) + 40), width="stretch")


def show_workers(run: dict) -> None:
    lines = {int(k): v for k, v in run["lines"].items()}
    st.subheader("누가 언제 일했나")
    st.caption(f"동시에 실행된 워커: 최대 {run['parallel']}명")
    show_timeline(run)
    st.subheader("코디네이터가 나눈 일")
    rows = []
    for i, s in enumerate(run["plan"]):
        works = [w for w in run["works"] if w["idx"] == i]
        rows.append({"워커": i + 1, "다시 맡김": "🔁 예" if len(works) > 1 else "아니요", "맡은 묶음": s["title"],
                     "요구 사항": len(s["jd_ids"]),
                     "검색": sum(len(w["queries"]) for w in works), "토큰": sum(w["tokens"] for w in works),
                     "시간(초)": round(sum(w["end"] - w["start"] for w in works))})
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    st.subheader("워커마다 받은 지시와 돌려준 결과")
    for i, s in enumerate(run["plan"]):
        works = sorted((w for w in run["works"] if w["idx"] == i), key=lambda w: w["round"])
        redone = len(works) > 1
        with st.expander(f"워커 {i + 1}: {s['title']}{' · 🔁 다시 맡김' if redone else ''}", expanded=redone):
            left, right = st.columns([2, 3])
            left.markdown("**받은 과제**\n" + "\n".join(f"- {bare(lines[j])}" for j in s["jd_ids"]))
            left.markdown("**받은 지시**")
            left.info(s["brief"])
            for w in works:
                right.markdown(f"**돌려준 결과 ({w['round']}번째)**")
                if w["error"]:
                    right.error(f"워커 오류: {w['error']}")
                if w["queries"]:
                    right.caption("검색어: " + " / ".join(w["queries"]))
                for c in run["checks"]:
                    if c["idx"] == i and c["round"] == w["round"]:
                        right.error(f"점검에서 걸림 · {c['kind']}: {c['detail']}")
                if w["findings"]:
                    right.html("".join(ui.worker_card(lines.get(f["jd_id"], "?"), f) for f in w["findings"]))
    with st.expander("실행 기록"):
        st.code("\n".join(run["log"]), language=None, wrap_lines=True)


def show_team(run: dict, key: str) -> None:
    """최종 결과와 팀의 작업 과정. 글이 좁은 단에 눌리지 않게 탭으로 나눈다."""
    result, process = st.tabs(["최종 결과", "팀이 일한 과정"])
    with result:
        st.header("최종 결과")
        show_result(run, key)
    with process:
        st.header("팀이 일한 과정")
        show_research(run["research"])
        show_workers(run)


def show_input(x: dict, data: dict) -> None:
    """판정을 한 표로 먼저 보여 주고, 공고와 이력서 원문, 항목별 카드를 차례로 놓는다."""
    lines = {int(k): v for k, v in data["team"]["lines"].items()}
    team, single = ({f["jd_id"]: f for f in data[k]["findings"]} for k in ("team", "single"))
    truth = truth_by_id(x["truth"], lines)
    st.header("한눈에 보기")
    st.html(ui.overview(truth, lines, team, single))
    st.caption("노란 줄은 팀과 단일의 판정이 갈린 항목이고, 정답과 다른 판정에만 글로 표시했습니다. 정답은 모델을 실행하기 전에 정한 기준 판정이니, 맞는지는 아래 공고와 이력서를 보고 직접 판단해 보세요.")
    left, right = st.columns(2, gap="medium")
    for col, title, part in ((left, "채용 공고", "jd"), (right, "이력서", "resume")):
        col.subheader(title)
        with col.container(height=380, border=True):
            # 제목이 화면을 다 차지하지 않게 줄이고, 줄바꿈은 원문대로 살린다
            st.markdown("\n".join(("###" + s.replace("###", "##", 1)) if s.startswith("#") else f"{s}  " for s in x[part].splitlines()))
    st.header("항목별로 자세히 보기")
    a, b = st.columns(2)
    only_diff = a.toggle("팀과 단일의 판정이 다른 항목만 보기")
    opened = b.toggle("인용과 설명을 모두 펼치기")
    shown = [i for i in truth if not only_diff or ui.is_split(team.get(i), single.get(i))]
    if shown:
        st.html("".join(ui.versus_card(lines[i], truth[i], team.get(i), single.get(i), opened) for i in shown))
    else:
        st.info("이 실행에서는 팀과 단일의 판정이 모두 같습니다.")


def load_url(key: str) -> None:
    """URL 의 공고를 입력칸에 채운다. 실패하면 입력칸은 그대로 두고 이유만 남긴다."""
    try:
        text = fetch_jd(st.session_state["jd_url"])
        st.session_state[key] = text
        lines = sum(bool(s.strip()) for s in text.splitlines())
        st.session_state["url_result"] = (key, True, f"공고를 불러왔습니다({lines}줄, {len(text):,}자). 메뉴나 광고가 섞였는지 확인하고 고친 뒤 실행하세요.")
    except FetchError as e:
        st.session_state["url_result"] = (key, False, str(e))


st.set_page_config(page_title="JD 갭 분석 팀", page_icon="🎯", layout="wide")
st.html(ui.CSS)
st.title("🎯 채용 공고 기반 이력서 갭 분석 & 면접 대비 팀")
inputs = load_inputs()
mode = st.sidebar.radio("보기", ["새로 분석하기", "저장된 비교 결과"])

if mode == "새로 분석하기":
    x = inputs[st.sidebar.selectbox("예시 입력", list(inputs), format_func=lambda i: inputs[i]["title"])]
    jd_key = f"jd_{x['id']}"
    st.session_state.setdefault(jd_key, x["jd"])
    url_col, button_col = st.columns([5, 1], vertical_alignment="bottom")
    url_col.text_input("채용 공고 URL (선택)", key="jd_url", placeholder="https://... 또는 아래 칸에 공고를 직접 붙여 넣으세요")
    button_col.button("불러오기", on_click=load_url, args=(jd_key,), width="stretch")
    key, ok, message = st.session_state.get("url_result", ("", True, ""))
    if key == jd_key:
        (st.success if ok else st.warning)(message)
    a, b = st.columns(2)
    jd = a.text_area("채용 공고(JD)", height=260, key=jd_key)
    resume = b.text_area("이력서", x["resume"], height=260, key=f"resume_{x['id']}")
    st.caption(f"모델: {MODEL} · 이력서는 OpenAI로 전송됩니다. `이름:` 줄의 이름, 이메일, 휴대전화 번호는 가리지만 회사 이름과 경력은 그대로 전송됩니다. "
               "분석 전에 공고 내용으로 웹을 조사하며, 이 단계에는 이력서를 쓰지 않습니다.")
    if st.button("팀 실행 (API 비용 발생)", type="primary", disabled=not (jd.strip() and resume.strip())):
        st.session_state.pop("live", None)
        with st.status("에이전트 팀이 일하는 중", expanded=True) as status:
            try:
                st.session_state["live"] = run_team(jd, resume, on_log=st.write)
                status.update(label="완료", state="complete", expanded=False)
            except Exception as e:  # 화면에서는 원인만 보여 준다
                status.update(label="실패", state="error")
                st.error(f"{type(e).__name__}: {e}")
    if "live" in st.session_state:
        show_team(st.session_state["live"], "dl_live")
else:
    names = sorted(p.stem for p in OUTPUT.glob("*.json"))
    if not names:
        st.info("저장된 결과가 없습니다. `python compare.py`를 먼저 실행하세요.")
        st.stop()

    def label(stem: str) -> str:
        i, _, n = stem.rpartition("_")
        base = i.removesuffix("_research")
        if base in inputs:
            return f"{inputs[base]['title']} ({n}회차{', 사전 조사' if base != i else ''})"
        if stem.startswith("research_demo_"):
            return f"사전 조사 실행 예시 ({inputs[stem.removeprefix('research_demo_')]['title']})"
        return "점검 시연 (가짜 인용)"

    data = load_run(OUTPUT / f"{st.sidebar.selectbox('실행 결과', names, format_func=label)}.json")
    st.caption(f"모델: {data['model']} · 가상 인물의 이력서입니다.")
    if data["inject_fake"]:
        st.warning("점검을 시연하려고 워커 1의 첫 결과에 가짜 인용을 일부러 넣은 실행입니다.")
    if "single" not in data:  # 비교 없이 팀만 실행한 결과
        show_team(data["team"], "dl_team")
        st.stop()
    source, team, versus = st.tabs(["공고·이력서와 판정", "팀 결과와 과정", "단일 에이전트와 비교"])
    with source:
        show_input(inputs[data["input"]], data)
    with team:
        show_team(data["team"], "dl_team")
    with versus:
        st.header("숫자로 비교")
        st.html(ui.metric_bars(data["metrics"]))
        if data["team"]["research"]:
            r = data["team"]["research"]
            st.caption(f"사전 조사 {r['tokens']:,}토큰, {r['seconds']:.0f}초는 표에 넣지 않았습니다. 팀과 단일이 같은 조사 결과를 받았습니다.")
        left, right = st.columns(2, gap="large")
        with left:
            st.header("팀")
            show_result(data["team"], "dl_vs_team")
        with right:
            st.header("단일 에이전트")
            show_result(data["single"], "dl_vs_single")
