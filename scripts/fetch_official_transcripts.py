#!/usr/bin/env python3
"""Fill gaps from AI Engineer's official public data portal (https://ai.engineer/data).

For channel videos that do not already have a YouTube transcript saved in raw/,
download the official timestamped transcript (public JSON, no API key) when the
portal lists one. Saved to raw/official/<video_id>.json.

Also fills exact publish dates (raw/dates.json) for videos that lack YouTube
metadata, using YouTube's public WEB player metadata response, which still
returns the publish date while caption access is bot-checked.

Usage:
    python scripts/fetch_official_transcripts.py            # transcripts + dates
    python scripts/fetch_official_transcripts.py --no-dates # transcripts only
"""
import argparse
import os
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Raw download cache. It is git-ignored; set AIE_RAW_DIR to keep it outside the repo.
RAW = Path(os.environ.get("AIE_RAW_DIR") or (ROOT / "raw"))
OFFICIAL = RAW / "official"
STATE = RAW / "status.json"
DATES = RAW / "dates.json"
TALKS_URL = "https://ai.engineer/api/data/talks?format=json"
INDEX_URL = "https://ai.engineer/api/data/transcripts?format=json"
UA = "Mozilla/5.0 (transcript archive script)"
WEB_UA = "Mozilla/5.0"


def get_json(url, ua=UA, data=None, headers=None):
    h = {"User-Agent": ua}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, data=data, headers=h)
    return json.load(urllib.request.urlopen(req, timeout=120))


def fetch_official(delay=1.1):
    OFFICIAL.mkdir(parents=True, exist_ok=True)
    items = json.loads((RAW / "channel_list.json").read_text())
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    talks = get_json(TALKS_URL)
    index = {r["talkSlug"] for r in get_json(INDEX_URL)}
    by_video = {t["videoId"]: t for t in talks if t.get("videoId") and t["slug"] in index}
    todo = [it for it in items
            if state.get(it["video_id"], {}).get("status") != "ok"
            and it["video_id"] in by_video
            and not (OFFICIAL / f"{it['video_id']}.json").exists()]
    print(f"official fill: {len(todo)} videos to download", flush=True)
    ok = fail = 0
    for i, it in enumerate(todo, 1):
        vid = it["video_id"]
        slug = by_video[vid]["slug"]
        url = "https://ai.engineer/api/data/transcript?slug=" + urllib.parse.quote(slug) + "&format=json"
        for attempt in range(4):
            try:
                segs = get_json(url)
                break
            except Exception as e:  # noqa
                if attempt == 3:
                    segs = None
                    print(f"[{i}/{len(todo)}] {vid} failed: {e}", flush=True)
                time.sleep(5 * (attempt + 1))
        if segs:
            (OFFICIAL / f"{vid}.json").write_text(json.dumps(
                {"video_id": vid, "talk_slug": slug, "talk_url": by_video[vid].get("url"),
                 "event": by_video[vid].get("event"), "segments": segs}, ensure_ascii=False))
            ok += 1
        else:
            fail += 1
        if i % 50 == 0:
            print(f"[{i}/{len(todo)}] downloaded {ok}, failed {fail}", flush=True)
        time.sleep(delay)
    print(f"official fill done: downloaded {ok}, failed {fail}", flush=True)


def web_publish_date(vid):
    body = json.dumps({"context": {"client": {"clientName": "WEB", "clientVersion": "2.20251210.01.00",
                                              "hl": "en"}}, "videoId": vid}).encode()
    try:
        d = get_json("https://www.youtube.com/youtubei/v1/player?prettyPrint=false", ua=WEB_UA, data=body,
                     headers={"Content-Type": "application/json"})
        pd = d.get("microformat", {}).get("playerMicroformatRenderer", {}).get("publishDate")
        return pd[:10].replace("-", "") if pd else None
    except Exception:  # noqa
        return None


def fill_dates(delay=0.7):
    items = json.loads((RAW / "channel_list.json").read_text())
    dates = json.loads(DATES.read_text()) if DATES.exists() else {}
    todo = []
    for it in items:
        vid = it["video_id"]
        mp = RAW / "meta" / f"{vid}.info.json"
        if mp.exists() and json.loads(mp.read_text()).get("upload_date"):
            continue
        if vid in dates:
            continue
        todo.append(vid)
    print(f"dates: {len(todo)} videos need an exact publish date", flush=True)
    for i, vid in enumerate(todo, 1):
        d = web_publish_date(vid)
        if d:
            dates[vid] = d
        if i % 100 == 0:
            print(f"[{i}/{len(todo)}] dates", flush=True)
            DATES.write_text(json.dumps(dates, indent=0))
        time.sleep(delay)
    DATES.write_text(json.dumps(dates, indent=0))
    print(f"dates done: {len(dates)} stored", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-dates", action="store_true")
    ap.add_argument("--delay", type=float, default=1.1)
    a = ap.parse_args()
    fetch_official(a.delay)
    if not a.no_dates:
        fill_dates()
