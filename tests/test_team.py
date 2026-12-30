"""LLM 없이 그래프와 점검을 확인한다: python -m unittest tests.test_team"""

import threading
import time
import unittest

from core import MAX_WORKERS, check_strategy, clean_plan, mask_resume, number_jd, quote_in_resume
from baseline import run_single
from compare import load_inputs, truth_by_id
from graph import run_team

JD = "# 공고\n- 요건 가\n- 요건 나\n- 요건 다"
RESUME = "이름: 홍길동\n이메일: a.b@example.com\n010-1234-5678\n- 리깅 툴을 개발했습니다\n홍길동 드림"


def finding(i, quote="리깅 툴을 개발했습니다", verdict="충족"):
    q = {"question": "q", "answer_guide": "a"}
    return {"jd_id": i, "verdict": verdict, "evidence": [quote] if quote else [], "transfer": "", "gap": "",
            "action": "", "questions": [q, q], "sources": ["https://ok", "https://made-up"]}


class Fake:
    """항목 2의 첫 결과(always 면 재작업도)에만 가짜 인용을 넣는 가짜 모델."""

    def __init__(self, bad=(), always=False, workers=3):
        self.bad, self.always, self.calls, self.seen = bad, always, [], []
        self.barrier = threading.Barrier(workers, timeout=5)

    # 조사 단계. 네트워크와 LLM 을 쓰지 않는다.
    def research_plan(self, lines):
        return {"company": "", "questions": [{"kind": "비슷한 공고", "question": "무엇을 요구하나", "query": "q"}]}

    def search(self, query):
        return [{"title": "t", "url": "https://research", "content": "c"}]

    def research_digest(self, question, results, known):
        return {"notes": [{"text": "알아낸 내용", "urls": ["https://research"]}], "followup": ""}

    def plan(self, lines, research=""):
        return [{"title": f"t{i}", "jd_ids": [i], "brief": "b"} for i in (2, 3, 4)]

    def work(self, section, lines, resume, others, previous=None, problems=None, research=""):
        self.seen.append(resume)
        if not problems:
            self.barrier.wait()  # 세 워커가 동시에 떠 있지 않으면 여기서 실패한다
            time.sleep(0.05)
        i = section["jd_ids"][0]
        self.calls.append((i, [p["kind"] for p in problems or []]))
        fake = i in self.bad and (self.always or not problems)
        return {"findings": [finding(i, "없는 경력" if fake else "리깅 툴을 개발했습니다")],
                "queries": [] if problems else ["q"], "found": [] if problems else ["https://ok"]}

    def synthesize(self, findings, lines, research=""):
        return "전략"

    def single(self, lines, resume, budget, previous=None, problems=None, research=""):
        self.calls.append(budget)
        return {"findings": [finding(i, "없는 경력" if not problems else "리깅 툴을 개발했습니다") for i in (2, 3)],
                "strategy": "s", "queries": [], "found": []}


class TeamTest(unittest.TestCase):
    def test_parallel_and_pass(self):
        out = run_team(JD, RESUME, agents=Fake())
        self.assertEqual(out["parallel"], 3)
        self.assertEqual([f["verdict"] for f in out["findings"]], ["충족"] * 3)
        self.assertEqual(out["findings"][0]["sources"], ["https://ok"])

    def test_only_failed_worker_reruns(self):
        fake = Fake(bad=(3,))
        out = run_team(JD, RESUME, agents=fake)
        self.assertEqual(sorted(fake.calls[:3]), [(2, []), (3, []), (4, [])])
        self.assertEqual(fake.calls[3:], [(3, ["가짜 인용"])])
        self.assertEqual({f["verdict"] for f in out["findings"]}, {"충족"})
        self.assertEqual(out["findings"][1]["sources"], ["https://ok"])

    def test_fake_quote_never_reaches_report(self):
        fake = Fake(bad=(3,), always=True)
        out = run_team(JD, RESUME, agents=fake)
        self.assertEqual(len(fake.calls), 4)  # 재작업은 한 번뿐
        self.assertEqual(out["findings"][1]["verdict"], "확인 필요")
        self.assertNotIn("없는 경력", out["report"])

    def test_personal_info_hidden(self):
        fake = Fake()
        run_team(JD, RESUME, agents=fake)
        for text in fake.seen:
            for secret in ("홍길동", "a.b@example.com", "010-1234-5678"):
                self.assertNotIn(secret, text)

    def test_single_gets_same_recheck(self):
        fake = Fake()
        out = run_single(JD, RESUME, 5, agents=fake)
        self.assertEqual(fake.calls, [5, 0])
        self.assertEqual({f["verdict"] for f in out["findings"]}, {"충족"})

    def test_clean_plan(self):
        lines = {i: str(i) for i in range(1, 11)}
        plan = clean_plan([{"title": "t", "jd_ids": [i, 1, 99], "brief": "b"} for i in range(1, 11)], lines)
        self.assertEqual(len(plan), MAX_WORKERS)
        self.assertEqual(sorted(i for s in plan for i in s["jd_ids"]), list(range(1, 11)))

    def test_quote(self):
        self.assertTrue(quote_in_resume("- 리깅  툴을 개발", RESUME))
        self.assertFalse(quote_in_resume("리깅 툴을 ... 개발", RESUME))

    def test_inputs_match_truth(self):
        for x in load_inputs().values():
            truth = truth_by_id(x["truth"], number_jd(x["jd"]))
            self.assertEqual(len(truth), sum(s.startswith("- ") for s in x["jd"].split("## 자격 요건")[1].splitlines()))
            self.assertNotIn("example.com", mask_resume(x["resume"]))

    def test_crashed_worker_is_retried_alone(self):
        fake, crashed = Fake(), []
        work = fake.work

        def flaky(section, *args):
            if section["jd_ids"] == [3] and not crashed:
                crashed.append(1)
                fake.barrier.wait()
                raise TimeoutError("응답 없음")
            return work(section, *args)

        fake.work = flaky
        fake.barrier = threading.Barrier(3, timeout=5)
        out = run_team(JD, RESUME, agents=fake)
        self.assertEqual([w["idx"] for w in out["works"] if w["round"] == 2], [1])
        self.assertEqual({f["verdict"] for f in out["findings"]}, {"충족"})

    def test_strategy_quote(self):
        text, bad = check_strategy("「리깅 툴을 개발했습니다」와 「게임 출시」", RESUME)
        self.assertEqual(bad, 1)
        self.assertNotIn("「게임 출시」", text)


if __name__ == "__main__":
    unittest.main()
