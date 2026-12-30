"""LLM 과 네트워크 없이 URL 읽기, 조사 단계, 예전 결과 호환을 확인한다: python -m unittest tests.test_research"""

import copy
import inspect
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

import httpx
from streamlit.testing.v1 import AppTest

import compare
from agents import LLMAgents
from baseline import run_single
from core import MAX_FOLLOWUPS, MAX_QUESTIONS, MAX_RESEARCH_ROUNDS, drop_fake_links, finalize, number_jd
from graph import ResearchInput, run_team
from jd_fetch import FetchError, fetch_jd
from research import clean_questions, render_research, research_text, run_research
from tests.test_team import JD, RESUME, Fake, finding

ROOT = Path(__file__).parent.parent
REAL = "https://research"


def page(body, status=200, **headers):
    """정해 둔 응답만 돌려주는 가짜 사이트."""
    handler = lambda req: httpx.Response(status, text=body, headers={"content-type": "text/html; charset=utf-8", **headers})
    return httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=True)


def question(kind="비슷한 공고", query="q"):
    return {"kind": kind, "question": f"{kind} 질문", "query": query}


class FetchTest(unittest.TestCase):
    def test_keeps_lines_and_full_text(self):
        items = "".join(f"<li>요구 사항 {i}번: 게임 엔진에서 애니메이션을 다룬 실무 경험</li>" for i in range(120))
        text = fetch_jd("https://job", client=page(f"<html><body><article><h2>자격 요건</h2><ul>{items}</ul></article></body></html>"))
        self.assertGreater(len(text), 1800)
        lines = number_jd(text).values()
        for i in range(120):
            self.assertEqual(sum(f"요구 사항 {i}번:" in s for s in lines), 1)
        self.assertFalse(any(s.count("요구 사항") > 1 for s in lines))

    def test_structured_data_gives_company(self):
        job = {"@graph": [{"@type": "JobPosting", "title": "애니메이션 TA", "hiringOrganization": {"name": "가상게임즈"},
                           "description": "&lt;h3&gt;자격 요건&lt;/h3&gt;&lt;ul&gt;&lt;li&gt;Maya 리깅 실무 3년 이상&lt;/li&gt;&lt;li&gt;Python 툴 개발 경험&lt;/li&gt;&lt;/ul&gt;"}]}
        text = fetch_jd("https://job", client=page(f'<script type="application/ld+json">{json.dumps(job)}</script><div id="app"></div>'))
        self.assertIn("회사: 가상게임즈", text)
        self.assertIn("- Maya 리깅 실무 3년 이상", text.splitlines())

    def test_failures_explain_why(self):
        listing = "<article>" + "<p>[가상게임즈] 테크니컬 아티스트를 모집합니다. 많은 지원 바랍니다.</p>" * 20 + "</article>"
        empty = "<article><p>자격조건</p><p>우대사항</p><p>근무지역</p>" + "<p>경기 성남시 분당구 판교역 근처에 있는 사무실입니다.</p>" * 12 + "</article>"
        cases = [
            (page("", 403), "막았습니다"), (page("", 401), "로그인"), (page("", 404), "마감"), (page("", 500), "오류"),
            (page("<title>Just a moment...</title>"), "사람인지 확인"),
            (page('<div id="root"></div><script src="a.js"></script>'), "자바스크립트"),
            (page("%PDF", **{"content-type": "application/pdf"}), "파일"),
            (page(listing), "자격 요건을 찾지 못했습니다"), (page(empty), "내용이 비어"),
        ]
        for client, reason in cases:
            with self.subTest(reason), self.assertRaises(FetchError) as e:
                fetch_jd("https://job", client=client)
            self.assertIn(reason, str(e.exception))
            self.assertIn("직접 붙여 넣어", str(e.exception))

    def test_timeout_and_bad_url(self):
        def slow(req):
            raise httpx.ReadTimeout("slow")

        with self.assertRaisesRegex(FetchError, "직접 붙여 넣어"):
            fetch_jd("https://job", client=httpx.Client(transport=httpx.MockTransport(slow)))
        for url in ("", "file:///c:/secret", "job.com"):
            with self.assertRaises(FetchError):
                fetch_jd(url)


class ResearchTest(unittest.TestCase):
    def setUp(self):
        self.lines = number_jd(JD)

    def test_failure_does_not_stop_analysis(self):
        def broken(*_):
            raise ConnectionError("검색 막힘")

        for name in ("research_plan", "search", "research_digest"):
            with self.subTest(name):
                fake = Fake()
                setattr(fake, name, broken)
                out = run_team(JD, RESUME, agents=fake)
                self.assertEqual(out["research"]["status"], "실패")
                self.assertIn("검색 막힘", out["research"]["error"])
                self.assertEqual({f["verdict"] for f in out["findings"]}, {"충족"})
                self.assertIn("조사 실패", out["report"])
                self.assertIn("조사 실패", out["log"][0])

    def test_one_broken_question_keeps_the_rest(self):
        fake, search = Fake(), Fake().search
        fake.research_plan = lambda lines: {"company": "", "questions": [question(query="좋음"), question(query="고장")]}

        def flaky(q):
            if q == "고장":
                raise TimeoutError("응답 없음")
            return search(q)

        fake.search = flaky
        out = run_research(self.lines, fake)
        self.assertEqual(out["status"], "일부 실패")
        self.assertEqual([len(x["notes"]) for x in out["items"]], [1, 0])
        self.assertIn("자료 없음 (조사 중 오류)", render_research(out))

    def test_empty_search_is_retried_and_reported(self):
        fake, search, queries = Fake(), Fake().search, []
        fake.search = lambda q: queries.append(q) or (search(q) if len(queries) > 1 else [])
        out = run_research(self.lines, fake)
        self.assertEqual((queries, out["status"], len(out["items"][0]["notes"])), (["q", "q"], "완료", 1))
        fake.search = lambda q: []
        self.assertIn("자료 없음 (검색 결과 0건)", render_research(run_research(self.lines, fake)))

    def test_limits(self):
        fake, queries = Fake(), []
        fake.research_plan = lambda lines: {"company": "", "questions": [question(query=f"q{i}") for i in range(20)]}
        fake.search = lambda q: queries.append(q) or [{"title": "t", "url": REAL, "content": "c"}]
        # 자료가 늘 모자라다며 끝없이 다시 찾아 달라는 모델
        fake.research_digest = lambda *a: {"notes": [], "followup": "again"}
        out = run_research(self.lines, fake)
        self.assertEqual(out["rounds"], MAX_RESEARCH_ROUNDS)
        self.assertEqual(len(out["items"]), MAX_QUESTIONS)
        self.assertEqual(len(queries), MAX_QUESTIONS + MAX_FOLLOWUPS)
        self.assertEqual(out["searches"], len(queries))
        self.assertIn("자료 없음", render_research(out))

    def test_followup_goes_to_empty_questions_first(self):
        fake, again = Fake(), []
        fake.research_plan = lambda lines: {"company": "", "questions": [question(query=f"q{i}") for i in range(5)]}
        fake.search = lambda q: again.append(q) or [{"title": "t", "url": REAL, "content": q}]
        fake.research_digest = lambda q, results, known: {
            "notes": [{"text": "a", "urls": [REAL]}] if results[0]["content"] in ("q0", "q1") else [],
            "followup": "more-" + results[0]["content"]}
        run_research(self.lines, fake)
        self.assertEqual(sorted(again[5:]), ["more-q2", "more-q3", "more-q4"])

    def test_searches_run_together(self):
        fake, barrier = Fake(), threading.Barrier(3, timeout=5)
        fake.research_plan = lambda lines: {"company": "", "questions": [question(query=str(i)) for i in range(3)]}
        fake.search = lambda q: barrier.wait() * 0 or [{"title": "t", "url": REAL, "content": "c"}]
        self.assertEqual(run_research(self.lines, fake)["status"], "완료")

    def test_fake_sources_removed(self):
        fake = Fake()
        fake.research_digest = lambda *a: {"followup": "", "notes": [
            {"text": "진짜와 가짜", "urls": [REAL, "https://made-up"]}, {"text": "가짜뿐", "urls": ["https://made-up"]},
            {"text": "출처 없음", "urls": []}]}
        fake.synthesize = lambda *a: f"진짜 {REAL}, 가짜 https://made-up/x 를 보라"
        out = run_team(JD, RESUME, agents=fake)
        self.assertEqual(out["research"]["items"][0]["notes"], [{"text": "진짜와 가짜", "urls": [REAL]}])
        self.assertNotIn("made-up", out["report"])
        self.assertIn(f"진짜 {REAL},", out["report"])

    def test_finalize_accepts_research_url(self):
        f = {**finding(2), "sources": [REAL, "https://ok", "https://made-up"], "research_used": "갭에 씀"}
        out = finalize([f], [2], RESUME, {"https://ok"}, {REAL})[0]
        self.assertEqual(out["sources"], [REAL, "https://ok"])
        self.assertEqual(out["research_used"], "갭에 씀")
        # 조사 출처를 대지 못하면 조사를 썼다는 말도 싣지 않는다
        self.assertEqual(finalize([{**f, "sources": ["https://ok"]}], [2], RESUME, {"https://ok"}, {REAL})[0]["research_used"], "")

    def test_link_check(self):
        ok = {"https://a.com/x", "https://a.com/공고"}
        for text in ("https://a.com/x", "[글](https://a.com/x).", "https://a.com/x에서", "<https://a.com/공고>"):
            self.assertEqual(drop_fake_links(text, ok), text)
        for text in ("https://a.com/x/y", "https://a.com/x.html", "https://a.com"):
            self.assertNotIn("https", drop_fake_links(text, ok))

    def test_research_url_is_not_evidence(self):
        out = finalize([{**finding(2, quote="알아낸 내용"), "sources": [REAL]}], [2], RESUME, set(), {REAL})[0]
        self.assertEqual((out["verdict"], out["evidence"]), ("확인 필요", []))

    def test_resume_never_reaches_research(self):
        self.assertNotIn("resume", ResearchInput.__annotations__)
        for name in ("research_plan", "search", "research_digest"):
            self.assertNotIn("resume", inspect.signature(getattr(LLMAgents, name)).parameters)
        fake, seen = Fake(), []
        for name in ("research_plan", "search", "research_digest"):
            fn = getattr(fake, name)
            setattr(fake, name, lambda *a, fn=fn: seen.append(str(a)) or fn(*a))
        run_team(JD, RESUME, agents=fake)
        self.assertEqual(len(seen), 3)
        self.assertNotIn("리깅 툴", "".join(seen))

    def test_company_only_when_in_posting(self):
        plan = {"company": "가상게임즈", "questions": [question("회사와 제품"), *[question()] * 9, question("기술 기대 수준")]}
        company, qs = clean_questions(plan, self.lines)
        self.assertEqual(company, "")
        self.assertNotIn("회사와 제품", [q["kind"] for q in qs])
        company, qs = clean_questions(plan, {1: "회사: 가상게임즈"})
        self.assertEqual(company, "가상게임즈")
        self.assertEqual({q["kind"] for q in qs}, {"비슷한 공고", "기술 기대 수준", "회사와 제품"})

    def test_everyone_gets_same_research(self):
        fake, got = Fake(), []
        for name in ("plan", "work", "synthesize", "single"):
            fn = getattr(fake, name)
            setattr(fake, name, lambda *a, fn=fn, name=name: got.append((name, a[-1])) or fn(*a))
        team = run_team(JD, RESUME, agents=fake)
        with mock.patch.object(fake, "search", side_effect=AssertionError("단일은 다시 조사하지 않는다")):
            single = run_single(JD, RESUME, 1, research=team["research"], agents=fake)
        self.assertEqual({name for name, _ in got}, {"plan", "work", "synthesize", "single"})
        self.assertEqual({text for _, text in got}, {research_text(team["research"])})
        self.assertIn(REAL, single["report"])
        self.assertFalse(any(s["name"].startswith("조사") for s in team["spans"]))


class SavedResultTest(unittest.TestCase):
    def test_new_runs_never_reuse_old_names(self):
        self.assertEqual(compare.stem_of("unreal_ta", 1, False), "unreal_ta_1")
        self.assertEqual(compare.stem_of("unreal_ta", 1, True), "unreal_ta_research_1")
        self.assertNotEqual(compare.stem_of("", 1, True, True), "demo_fake_quote")

    def open_saved(self, data):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(compare, "OUTPUT", Path(d)):
            (Path(d) / "unreal_ta_1.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
            at.sidebar.radio[0].set_value("저장된 비교 결과").run()
            self.assertEqual([e.value for e in at.exception], [])
            return at

    def test_old_json_opens(self):
        old = json.loads((ROOT / "output" / "unreal_ta_1.json").read_text(encoding="utf-8"))
        self.assertNotIn("research", old["team"])
        at = self.open_saved(old)
        self.assertNotIn("사전 조사", [s.value for s in at.subheader])
        self.assertIn("팀이 일한 과정", [h.value for h in at.header])

    def test_new_json_shows_research_and_failure(self):
        new = json.loads((ROOT / "output" / "unreal_ta_1.json").read_text(encoding="utf-8"))
        new["team"]["research"] = run_research(number_jd(JD), Fake())
        self.assertIn("사전 조사", [s.value for s in self.open_saved(new).subheader])
        fake = Fake()
        fake.search = lambda q: []
        failed = copy.deepcopy(new)
        failed["team"]["research"] = run_research(number_jd(JD), fake)
        self.assertTrue(any("조사에 실패" in w.value for w in self.open_saved(failed).warning))


class UrlInputTest(unittest.TestCase):
    def test_url_fills_box_and_failure_keeps_it(self):
        # 버튼 콜백은 직전 실행에서 가져온 fetch_jd 를 쓰므로 처음부터 끝까지 같은 가짜를 둔다
        replies = [FetchError("막혔습니다. 직접 붙여 넣어 주세요."), "# 공고\n- 가\n- 나"]
        with mock.patch("jd_fetch.fetch_jd", side_effect=replies):
            at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
            before = at.text_area[0].value
            at.text_input[0].set_value("https://job")
            at.button[0].click().run()
            self.assertEqual(at.text_area[0].value, before)
            self.assertIn("직접 붙여 넣어", at.warning[0].value)
            at.button[0].click().run()
            self.assertEqual(at.text_area[0].value, "# 공고\n- 가\n- 나")
            self.assertEqual([e.value for e in at.exception], [])


if __name__ == "__main__":
    unittest.main()
