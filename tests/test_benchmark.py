"""Tests for the search benchmark."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "benchmark")]
import aie  # noqa: E402
import evaluate  # noqa: E402


class Benchmark(unittest.TestCase):
    def test_every_question_points_to_a_real_passage(self):
        lines = (ROOT / "benchmark" / "questions.jsonl").read_text(encoding="utf-8").splitlines()
        questions = [json.loads(line) for line in lines]
        self.assertEqual(len({q["id"] for q in questions}), len(questions))
        files = {t["video_id"]: t["transcript_file"] for t in aie.load_talks()}
        for q in questions:
            stamps = [s for s, _ in aie.read_segments(files[q["video_id"]])]
            self.assertIn(q["stamp"], stamps, q["id"])

    def test_ranks_count_talks_and_passages_separately(self):
        question = {"video_id": "b", "stamp": "10:00"}
        results = [{"video_id": v, "stamp": s} for v, s in
                   (("a", "00:00"), ("a", "05:00"), ("b", "00:00"), ("b", "11:30"))]
        self.assertEqual(evaluate.ranks(question, results), (2, 4))
        self.assertEqual(evaluate.ranks(question, results[:2]), (None, None))

    def test_score(self):
        self.assertEqual(evaluate.score([1, 4, None, None]), [0.25, 0.5, 0.5, 0.5, 0.3125])


if __name__ == "__main__":
    unittest.main()
