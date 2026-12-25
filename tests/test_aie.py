"""Tests for aie.py, run against the real transcripts."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import aie  # noqa: E402


def setUpModule():
    global folder
    folder = tempfile.TemporaryDirectory()
    os.environ["AIE_DB"] = str(Path(folder.name) / "aie.db")


def tearDownModule():
    del os.environ["AIE_DB"]
    folder.cleanup()


class Parsing(unittest.TestCase):
    def test_misheard_name_matches_real_name(self):
        self.assertEqual(aie.parse_query("claude code"), aie.parse_query('"cloud code"'))

    def test_stopwords_drop_and_versions_stay_whole(self):
        self.assertEqual(aie.parse_query("what is the GPT-5.2 latency"), [["gpt 5 2"], ["latency"]])

    def test_empty_query_is_rejected(self):
        for query in ("", "???", "what is the", '""'):
            with self.assertRaises(aie.UserError):
                aie.parse_query(query)

    def test_fts_syntax_is_harmless(self):
        aie.search('NEAR( AND * "unbalanced OR title: ^')

    def test_timestamps(self):
        self.assertEqual(aie.to_seconds("1:02:03"), 3723)
        with self.assertRaises(aie.UserError):
            aie.to_seconds("soon")

    def test_merge_keeps_all_text(self):
        segments = [("00:01", "a " * 100), ("00:20", "b " * 100), ("00:40", "c")]
        merged = list(aie.merge(segments))
        self.assertEqual([s for s, _ in merged], ["00:01", "00:40"])
        self.assertEqual(sum(len(t.split()) for _, t in merged), 201)


class Search(unittest.TestCase):
    def test_finds_known_talks(self):
        for query, video in (("Hamel Husain evaluation", "eLXF0VojuSs"),
                             ("DSPy end of prompt engineering", "-cKUW6n8hBU"),
                             ("GEPA optimize anything", "OA-Mc60Rboo")):
            with self.subTest(query):
                self.assertIn(video, [t["video_id"] for t in aie.talks(query, limit=5)])

    def test_filters_and_talk_cap(self):
        hits = aie.search("agents", limit=30, since="2025-01-01", until="2025-12-31", event="summit")
        self.assertTrue(hits)
        for hit in hits:
            self.assertEqual(hit["date"][:4], "2025")
            self.assertIn("summit", hit["event"].lower())
        videos = [h["video_id"] for h in hits]
        self.assertLessEqual(max(map(videos.count, videos)), 2)

    def test_livestreams_are_opt_in(self):
        streams = {t["video_id"] for t in aie.load_talks() if t["channel_tab"] == "streams"}
        found = lambda **a: streams & {t["video_id"] for t in aie.talks("welcome", limit=2000, **a)}
        self.assertFalse(found())
        self.assertTrue(found(streams=True))

    def test_bad_date_is_rejected(self):
        with self.assertRaises(aie.UserError):
            aie.search("evals", since="last year")

    def test_quote_is_in_transcript_at_linked_time(self):
        hit = aie.search("calibrate LLM judges", limit=1)[0]
        first = aie.read(hit["video_id"], at=hit["stamp"], minutes=1)["segments"][0]
        self.assertEqual(first["stamp"], hit["stamp"])
        self.assertTrue(hit["text"].startswith(first["text"]))


class Read(unittest.TestCase):
    def test_long_transcript_continues_without_gaps(self):
        talk = max(aie.load_talks(), key=lambda t: t["word_count"])
        part = aie.read(talk["video_id"])
        self.assertTrue(part["continue_at"])
        following = aie.read(talk["video_id"], at=part["continue_at"])
        self.assertEqual(following["segments"][0]["stamp"], part["continue_at"])

    def test_every_transcript_has_segments(self):
        for talk in aie.load_talks():
            self.assertTrue(aie.read_segments(talk["transcript_file"]), talk["transcript_file"])


class Index(unittest.TestCase):
    def test_corrupt_index_is_rebuilt(self):
        with tempfile.TemporaryDirectory() as other:
            original = os.environ["AIE_DB"]
            os.environ["AIE_DB"] = str(Path(other) / "aie.db")
            try:
                Path(os.environ["AIE_DB"]).write_text("not a database" * 100)
                self.assertTrue(aie.search("evals"))
            finally:
                os.environ["AIE_DB"] = original


class Topics(unittest.TestCase):
    def test_links_resolve_and_llms_txt_is_complete(self):
        llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        for key in aie.TOPICS:
            self.assertIn(f"topics/{key}.md", llms)
            page = (ROOT / "topics" / f"{key}.md").read_text(encoding="utf-8")
            files = aie.re.findall(r"\]\(\.\./(transcripts/[^)]+)\)", page)
            self.assertTrue(files)
            for name in files:
                self.assertTrue((ROOT / name).exists(), name)


class Mcp(unittest.TestCase):
    def call(self, name, **arguments):
        return aie.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                           "params": {"name": name, "arguments": arguments}})

    def test_tools_work(self):
        for name, arguments in (("search_passages", {"query": "evals", "limit": 1}),
                                ("find_talks", {"query": "evals", "limit": 1}),
                                ("read_transcript", {"video_id": "qZj7sqmidqA", "at": "12:33"})):
            with self.subTest(name):
                self.assertFalse(self.call(name, **arguments)["result"]["isError"])

    def test_bad_arguments_report_an_error(self):
        for arguments in ({}, {"query": "x", "limit": 0}, {"query": 5}, {"query": "x", "nope": 1}):
            with self.subTest(arguments):
                self.assertTrue(self.call("search_passages", **arguments)["result"]["isError"])

    def test_stdio_survives_bad_input(self):
        lines = "\n".join(["not json", "[]",
                           '{"jsonrpc":"2.0","method":"notifications/initialized"}',
                           '{"jsonrpc":"2.0","id":7,"method":"ping"}', ""])
        out = subprocess.run([sys.executable, str(ROOT / "aie.py"), "mcp"], input=lines,
                             capture_output=True, text=True, timeout=30).stdout
        replies = [json.loads(line) for line in out.splitlines()]
        self.assertEqual([r.get("error", {}).get("code") for r in replies], [-32700, -32600, None])
        self.assertEqual(replies[-1]["id"], 7)


if __name__ == "__main__":
    unittest.main()
