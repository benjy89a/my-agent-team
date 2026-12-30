"""화면 조각 테스트. API 키 없이 돈다."""

import json
import sys
import unittest
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import ui  # noqa: E402

F = {"jd_id": 1, "verdict": "부족", "evidence": ["- <b>인용</b>"], "transfer": "", "gap": "첫 문장이다. 둘째 문장이다.",
     "action": "<script>x</script>", "questions": [], "sources": ["javascript:alert(1)", "https://a.kr/?a=1&b=2"]}


class UiTest(unittest.TestCase):
    def test_model_text_is_escaped_and_only_web_links_open(self):
        html = ui.result_card("- 요구 <i>", F)
        for bad in ("<script>", "<b>인용", "<i>", "javascript:"):
            self.assertNotIn(bad, html)
        self.assertIn('href="https://a.kr/?a=1&amp;b=2"', html)

    def test_split_and_wrong_answers_are_marked(self):
        lines, ok = {1: "- 가", 2: "- 나"}, {**F, "verdict": "충족"}
        html = ui.overview({1: "부족", 2: "부족"}, lines, {1: F, 2: ok}, {1: F, 2: F})
        self.assertEqual((html.count("class=split"), html.count("정답과 다름")), (1, 1))
        self.assertIn("2 / 2", html)

    def test_saved_text_is_never_lost(self):
        """접힌 카드라도 저장된 글의 전문이 들어 있어야 한다."""
        for p in sorted((ROOT / "output").glob("*.json")):
            data = json.loads(p.read_text(encoding="utf-8"))
            for run in (data[k] for k in ("team", "single") if k in data):
                for f in run["findings"]:
                    html = ui.result_card("가", f)
                    texts = [f["gap"], f["transfer"], f["action"], f.get("research_used", ""), *map(ui.bare, f["evidence"])]
                    texts += [t for q in f["questions"] for t in (q["question"], q["answer_guide"])]
                    for t in texts:
                        self.assertIn(ui.rich(t), html, p.name)
                    for u in f["sources"]:
                        self.assertIn(escape(u), html, p.name)
                self.assertTrue(ui.strategy_parts(run["report"]), p.name)


if __name__ == "__main__":
    unittest.main()
