# AI Engineer YouTube transcripts

English transcripts for the videos on the [AI Engineer YouTube channel](https://www.youtube.com/@aiDotEngineer) (channel ID `UCLKPca3kwwd-B59HNr-_lvA`, handle `@aiDotEngineer`), one Markdown file per video, plus a machine-readable index.

Pulled on December 17, 2026.

## Use this repository for AI research

Any AI agent, or person, can search the talks and cite them with timestamped links. Search needs Python 3.9 or later and nothing else: no packages, API key, or server.

| Your AI can | Use |
| --- | --- |
| Run shell commands | `python3 aie.py`. [AGENTS.md](AGENTS.md) explains the workflow. |
| Connect to MCP servers | `python3 aie.py mcp` |
| Only fetch URLs | [llms.txt](llms.txt) and the [topic pages](topics/README.md) |

```bash
python3 aie.py talks "agent memory"                               # survey a topic
python3 aie.py search "calibrate LLM judges" --since 2026-01-01   # find quotes
python3 aie.py read qZj7sqmidqA --at 12:33                        # check the context
```

The first command builds a search index of about 90 MB in `.cache/`, which takes a few seconds. The index rebuilds when the transcripts change.

### Read the research

[World models](research/world-models.md): 31 papers with short summaries, linked to related talks.

[World models for language and coding agents](research/world-models-for-agents.md): 28 papers, with notes on seven of them.

### Connect an MCP client

Claude Code reads `.mcp.json` when you open this repository. For other clients that use the `mcpServers` format, add this with your own path:

```json
{
  "mcpServers": {
    "ai-engineer-transcripts": {
      "command": "python3",
      "args": ["/path/to/ai-engineer-transcripts/aie.py", "mcp"]
    }
  }
}
```

The server provides three read-only tools: `find_talks`, `search_passages`, and `read_transcript`.

### Limitations

- Search matches keywords and known spelling variants, not meaning. One search finds the source talk in the top 20 for half of the [benchmark questions](benchmark/README.md), so try several phrasings.
- Talks are speakers' claims, not verified facts. Check the date and the original source.
- Search skips livestreams by default because they often repeat individual talks. To include them, use `--streams`.
- The `--event` filter finds only talks with a recorded event. The 725 YouTube-sourced transcripts have none.

## Contents

| | Count |
| --- | ---: |
| Videos on the channel (Videos tab) | 1,574 |
| Livestreams / premieres (Live tab) | 40 |
| Shorts | 10 |
| **Total channel videos** | **1,624** |
| **Transcripts saved** | **1,622** |
| From YouTube captions | 725 (3 manual, 722 auto-generated) |
| From AI Engineer's public data portal | 897 (automated transcripts) |
| Videos with no transcript | 2 |

Upload dates run from 2023-10-20 to 2026-12-17. Every date in the index is the exact publish date from YouTube.

### Sources

Each transcript records where it came from in its frontmatter (`source`) and in `index.json` / `index.csv`:

- `youtube`: captions downloaded from YouTube. `caption_type` is `manual` when the channel uploaded captions and `auto` when they are YouTube's auto-generated captions. Used for 725 videos, including all livestreams and Shorts that have captions.
- `ai.engineer`: timestamped automated transcripts from AI Engineer's official public data portal ([ai.engineer/data](https://ai.engineer/data), public JSON, no API key). Used for 897 regular videos that were still missing after YouTube started bot-checking this machine's caption requests. The official segments are already paragraph-sized, so they are kept as published.

Both sources are automated for almost every video, so expect transcription errors, especially in names and product terms.

### Videos without a transcript

These two videos have no English captions on YouTube and are not in AI Engineer's transcript index. They are listed in the index with `status` = `missing`:

| Video | Title | Uploaded |
| --- | --- | --- |
| [wjXowoQ7E8c](https://www.youtube.com/watch?v=wjXowoQ7E8c) | AI Engineer Melbourne 2026 Keynote Livestream, Day 1 | 2026-06-18 |
| [N58CCnPqNoo](https://www.youtube.com/shorts/N58CCnPqNoo) | 65 seconds inside AI Engineer New York (Short) | 2026-10-14 |

One video, "Your Fridge Is a Valid Payment Device" (`gonAewBZxfU`), has no captions on YouTube but is covered by the AI Engineer portal, so its transcript comes from there.

## Layout

```
README.md
AGENTS.md                  research instructions for AI agents (CLAUDE.md imports it)
llms.txt                   entry point for AIs that can only fetch URLs
aie.py                     search, read, and MCP server
.mcp.json                  MCP configuration
topics/                    generated list of talks for each topic
research/                  reading lists of research papers, linked to related talks
benchmark/                 50 questions that measure search quality
tests/                     tests for aie.py and the benchmark
index.json                 one record per channel video, newest first
index.csv                  same records as CSV
summary.json               counts by tab, source, caption type and status
requirements.txt
scripts/
  fetch_transcripts.py             list the channel, fetch YouTube captions, rebuild outputs
  fetch_official_transcripts.py    fill gaps from ai.engineer's public data portal, backfill dates
transcripts/
  YYYY-MM-DD-<title-slug>-<video_id>.md
```

### Transcript file format

```
---
title: "Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar"
video_id: "d9EXwn1Eshs"
url: "https://www.youtube.com/watch?v=d9EXwn1Eshs"
upload_date: "2026-12-16"
date_precision: "exact"
duration: "44:22"
channel_tab: "videos"
source: "youtube"
caption_type: "auto"
caption_lang: "en-orig"
word_count: 6589
---

# Hands-on Gitar: ...

[Watch on YouTube](...) · uploaded 2026-12-16 · 44:22 · auto-generated English captions from YouTube

## Transcript

**[00:13](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=13s)** Okay. Well, hello. Good afternoon, ...
```

YouTube captions are grouped into paragraphs of about one minute. Each paragraph starts with a timestamp that links to that moment in the video. Non-speech tags such as `[Music]` and `[Applause]` are removed.

### Index fields

`video_id`, `title`, `upload_date`, `date_precision`, `duration_seconds`, `duration`, `url`, `channel_tab` (`videos`, `streams` or `shorts`), `source` (`youtube`, `ai.engineer` or empty), `caption_type` (`manual`, `auto` or `missing`), `caption_lang`, `status` (`ok` or `missing`), `note`, `transcript_file`, `word_count`, `event` (the conference name, for transcripts from ai.engineer).

## Refreshing

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

# 1. List the channel again and fetch YouTube captions for new or previously failed videos,
#    then rebuild transcripts/, index.json, index.csv and summary.json.
python scripts/fetch_transcripts.py

# 2. Optional: fill any videos still missing a transcript from ai.engineer's public portal.
python scripts/fetch_official_transcripts.py

# 3. Rebuild outputs only, without downloading anything.
python scripts/fetch_transcripts.py --build

# 4. Regenerate the topic pages.
python aie.py topics
```

Both fetch scripts are incremental. They keep a raw download cache in `raw/` (git-ignored) and skip videos that already have a saved transcript, so a refresh only downloads new uploads. To keep the cache outside the repo, set `AIE_RAW_DIR=/path/to/cache` for both scripts.

Useful flags for `fetch_transcripts.py`: `--skip-official` (don't re-fetch from YouTube videos already filled from the ai.engineer portal), `--limit N`, `--delay SECONDS`, `--retry-failed`.

YouTube sometimes answers caption requests with HTTP 429 or "Sign in to confirm you're not a bot". The scripts back off and stop after repeated blocks. If that happens, wait a while and re-run, or use `fetch_official_transcripts.py` to fill the gaps from the official portal.

## Rights and attribution

The talks and their transcripts belong to AI Engineer (Software 3.0, Inc.) and the speakers. This repository is an unofficial collection for personal research. Before publishing it publicly, check the note in the section below.

AI Engineer's Terms of Service ([ai.engineer/tos](https://ai.engineer/tos), section 6, "Content Use and Anti-Piracy") say Event Content, including presentations, audio and video, may not be distributed without the organizer's prior written consent. Their data guide ([ai.engineer/data.md](https://ai.engineer/data.md)) says the public data "can be republished". Those two statements pull in different directions, so a public GitHub repo that includes the 897 portal transcripts should be cleared with AI Engineer first. A private repo avoids that question.
