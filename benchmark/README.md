# Search benchmark

50 research questions, each tied to the transcript passage that prompted it. Use the benchmark to check whether a change to search helps.

```bash
python3 benchmark/evaluate.py            # score aie.py
python3 benchmark/evaluate.py --misses   # also list failed questions
```

## Results

Each question ran once, exactly as written. Hit@k is the share of questions whose source appears in the top k results. Talk results count distinct talks.

| System | Talk Hit@5 | Talk Hit@20 | Passage Hit@5 | Passage Hit@20 |
| --- | ---: | ---: | ---: | ---: |
| Keyword search (`aie.py`) | 38% | 50% | 32% | 38% |
| Semantic search (experiment) | 48% | 58% | 34% | 44% |
| Hybrid search (experiment) | 52% | 70% | 40% | 56% |

A passage counts as found when a result from the source talk starts within 90 seconds of it.

Compared with keyword search, hybrid search found 11 more source talks in the top 20 and lost 1.

The experiments aren't part of `aie.py`. Their raw results are in `runs/`, so you can score them again with `--run`. Both used the same passages as `aie.py`:

- **Semantic** ranks passages by cosine similarity between `all-MiniLM-L6-v2` embeddings of the question and of each passage with its title.
- **Hybrid** merges the top 200 semantic and top 200 keyword results with reciprocal rank fusion (k = 60). Its settings weren't tuned.

## How the questions were made

1. A script sampled 76 passages at random from videos of 1,500 words or more, excluding livestreams and Shorts.
2. An AI wrote a question for 50 of them, in different words from the speaker's where possible. It skipped passages with no clear claim.
3. The questions were fixed before any search ran, so they aren't selected to suit a search method.

## Limitations

- **Scores are a lower bound.** Other talks can answer the same question, but only the source counts.
- **The benchmark is small.** One question is worth 2 percentage points, so treat small differences as noise.
- **It tests single searches.** Agents that try several phrasings, as `AGENTS.md` recommends, can do better.
- **No person has reviewed the questions.**

## Test another search system

Tune on the `dev` split and report the `test` split. Write one JSON object per question, with results best first:

```json
{"id": "q01", "results": [{"video_id": "XjI-AR4pt7Y", "stamp": "08:08"}]}
```

Then score the file:

```bash
python3 benchmark/evaluate.py --run results.jsonl
```
