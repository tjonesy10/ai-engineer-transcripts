#!/usr/bin/env python3
"""Measure how often search finds the passage each benchmark question came from.

  python3 benchmark/evaluate.py                   score aie.py
  python3 benchmark/evaluate.py --misses          also list the questions it fails
  python3 benchmark/evaluate.py --run FILE.jsonl  score another search system

Each line of FILE.jsonl holds one question's results, best first:
  {"id": "q01", "results": [{"video_id": "...", "stamp": "08:08"}, ...]}
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import aie  # noqa: E402

DEPTH = 20        # results scored for each question
TOLERANCE = 90    # seconds between a result and the source passage that still count


def ranks(question, results):
    """Return the 1-based rank of the source talk and source passage, or None."""
    talk = passage = None
    videos = []
    for position, result in enumerate(results[:DEPTH], 1):
        if result["video_id"] not in videos:
            videos.append(result["video_id"])
        if result["video_id"] != question["video_id"]:
            continue
        talk = talk or len(videos)
        gap = abs(aie.to_seconds(result["stamp"]) - aie.to_seconds(question["stamp"]))
        if gap <= TOLERANCE:
            passage = passage or position
    return talk, passage


def score(found):
    row = [sum(1 for r in found if r and r <= k) / len(found) for k in (1, 5, 10, 20)]
    return row + [sum(1 / r for r in found if r) / len(found)]


def main():
    parser = argparse.ArgumentParser(description="Score search on the benchmark.")
    parser.add_argument("--run", help="JSONL results from another search system")
    parser.add_argument("--split", choices=("dev", "test"), help="score only one split")
    parser.add_argument("--misses", action="store_true", help="list questions with no source talk")
    options = parser.parse_args()

    lines = (HERE / "questions.jsonl").read_text(encoding="utf-8").splitlines()
    questions = [q for q in map(json.loads, lines) if options.split in (None, q["split"])]
    if options.run:
        lines = Path(options.run).read_text(encoding="utf-8").splitlines()
        run = {r["id"]: r["results"] for r in map(json.loads, lines)}
        unanswered = [q["id"] for q in questions if q["id"] not in run]
        if unanswered:
            print(f"No results for {', '.join(unanswered)}. Counted as misses.", file=sys.stderr)
    else:
        run = {q["id"]: aie.search(q["question"], limit=DEPTH) for q in questions}
    found = {q["id"]: ranks(q, run.get(q["id"], [])) for q in questions}

    print(f"{'Split':<6} {'Target':<8} {'n':>3} {'Hit@1':>6} {'Hit@5':>6} {'Hit@10':>6} "
          f"{'Hit@20':>6} {'MRR':>6}")
    for split in ("dev", "test", "all"):
        subset = [found[q["id"]] for q in questions if split in ("all", q["split"])]
        for column, target in enumerate(("talk", "passage")):
            if subset:
                cells = score([pair[column] for pair in subset])
                print(f"{split:<6} {target:<8} {len(subset):>3} "
                      + " ".join(f"{c:>6.0%}" for c in cells[:4]) + f" {cells[4]:>6.2f}")
    if options.misses:
        print("\nSource talk not found:")
        for q in questions:
            if not found[q["id"]][0]:
                print(f"  {q['id']} [{q['split']}] {q['question']} ({q['video_id']} {q['stamp']})")


if __name__ == "__main__":
    main()
