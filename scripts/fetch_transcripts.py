#!/usr/bin/env python3
"""Fetch English transcripts for every video on the AI Engineer YouTube channel.

Incremental: videos that already have a saved raw transcript are skipped, so
re-running only picks up new uploads (and retries earlier failures).

Usage:
    python scripts/fetch_transcripts.py            # fetch new/missing, then rebuild index + markdown
    python scripts/fetch_transcripts.py --build     # only rebuild index + markdown from saved raw data

Gaps left by YouTube bot checks can be filled from AI Engineer's public data portal with
scripts/fetch_official_transcripts.py; the build step uses those files automatically.
    python scripts/fetch_transcripts.py --limit 20  # only process the first N pending videos
"""
import argparse
import csv
import datetime as dt
import html
import json
import os
import random
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

CHANNEL = "https://www.youtube.com/@aiDotEngineer"
TABS = ["videos", "streams", "shorts"]
ROOT = Path(__file__).resolve().parent.parent
# Raw download cache. It is git-ignored; set AIE_RAW_DIR to keep it outside the repo.
RAW = Path(os.environ.get("AIE_RAW_DIR") or (ROOT / "raw"))
META = RAW / "meta"
CAPS = RAW / "captions"
OUT = ROOT / "transcripts"
STATE = RAW / "status.json"
YTDLP = [sys.executable, "-m", "yt_dlp"]
# YouTube rate-limits caption downloads from the default web client (HTTP 429);
# the android_vr client still serves public auto-captions without sign-in.
CLIENT_ARGS = ["--extractor-args", "youtube:player_client=android_vr"]


def run(cmd, timeout=180):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def list_channel():
    items, seen = [], set()
    for tab in TABS:
        p = run(YTDLP + ["--flat-playlist", "--extractor-args", "youtubetab:approximate_date",
                         "--dump-json", f"{CHANNEL}/{tab}"], timeout=600)
        for line in p.stdout.splitlines():
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            vid = r.get("id")
            if not vid or vid in seen:
                continue
            seen.add(vid)
            items.append({"video_id": vid, "tab": tab, "list_title": r.get("title"),
                          "list_duration": r.get("duration"), "list_upload_date": r.get("upload_date")})
    return items


def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {}


def save_state(state):
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=1))
    tmp.replace(STATE)


def pick_track(info):
    """Return (caption_type, lang, track_list) preferring manual English, then auto English."""
    subs = info.get("subtitles") or {}
    auto = info.get("automatic_captions") or {}
    manual_langs = [k for k in subs if k == "en" or k.startswith("en-")]
    manual_langs.sort(key=lambda k: (k != "en", k))
    if manual_langs:
        return "manual", manual_langs[0], subs[manual_langs[0]]
    orig = info.get("language") or ""
    for k in ["en-orig", "en"]:
        if k in auto and (k == "en-orig" or orig.startswith("en") or not orig or "en-orig" not in auto):
            return "auto", k, auto[k]
    if "en" in auto:
        return "auto", "en", auto["en"]
    return "missing", None, None


IOS_UA = "com.google.ios.youtube/20.10.4 (iPhone16,2; U; CPU iOS 18_3_2 like Mac OS X;)"
WEB_UA = "Mozilla/5.0"


class Blocked(Exception):
    pass


def innertube_player(vid, client):
    import urllib.request
    if client == "IOS":
        c, ua = {"clientName": "IOS", "clientVersion": "20.10.4", "hl": "en"}, IOS_UA
    else:
        c, ua = {"clientName": "WEB", "clientVersion": "2.20251210.01.00", "hl": "en"}, WEB_UA
    body = json.dumps({"context": {"client": c}, "videoId": vid}).encode()
    req = urllib.request.Request("https://www.youtube.com/youtubei/v1/player?prettyPrint=false", data=body,
                                 headers={"Content-Type": "application/json", "User-Agent": ua})
    return json.load(urllib.request.urlopen(req, timeout=60))


def http_get(url, ua):
    import urllib.request
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": ua}), timeout=60).read()


def pick_caption_track(tracks):
    """Prefer manual English, then English auto-generated (ASR)."""
    en = [t for t in tracks if (t.get("languageCode") or "").startswith("en")]
    manual = [t for t in en if t.get("kind") != "asr"]
    if manual:
        manual.sort(key=lambda t: t.get("languageCode") != "en")
        return "manual", manual[0]
    asr = [t for t in en if t.get("kind") == "asr"]
    if asr:
        return "auto", asr[0]
    return "missing", None


def web_publish_date(vid):
    try:
        d = innertube_player(vid, "WEB")
        pd = d.get("microformat", {}).get("playerMicroformatRenderer", {}).get("publishDate")
        return pd[:10] if pd else None
    except Exception:  # noqa
        return None


def fetch_one(vid, state, item=None):
    import urllib.error
    META.mkdir(parents=True, exist_ok=True)
    CAPS.mkdir(parents=True, exist_ok=True)
    try:
        d = innertube_player(vid, "IOS")
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise Blocked("HTTP 429 from player endpoint")
        state[vid] = {"status": "error", "reason": f"player request failed: {e}"}
        return "error", str(e)
    ps = d.get("playabilityStatus", {})
    reason = ps.get("reason") or ""
    if ps.get("status") != "OK":
        if re.search(r"not a bot|sign in to confirm", reason, re.I):
            raise Blocked(reason)
        kind = "unavailable" if ps.get("status") in ("ERROR", "UNPLAYABLE", "LOGIN_REQUIRED") else "error"
        state[vid] = {"status": kind, "reason": f"{ps.get('status')}: {reason}"[:300]}
        return kind, reason
    vd = d.get("videoDetails", {})
    upload = (item or {}).get("list_upload_date")
    if not upload:
        upload = (web_publish_date(vid) or "").replace("-", "") or None
    tracks = d.get("captions", {}).get("playerCaptionsTracklistRenderer", {}).get("captionTracks", [])
    slim = {"id": vid, "title": vd.get("title"), "upload_date": upload,
            "duration": int(vd["lengthSeconds"]) if vd.get("lengthSeconds") else None,
            "view_count": int(vd["viewCount"]) if vd.get("viewCount") else None,
            "channel_id": vd.get("channelId"), "description": vd.get("shortDescription"),
            "keywords": vd.get("keywords"),
            "caption_tracks": [(t.get("languageCode"), t.get("kind", "manual")) for t in tracks]}
    (META / f"{vid}.info.json").write_text(json.dumps(slim, ensure_ascii=False))
    ctype, track = pick_caption_track(tracks)
    if ctype == "missing":
        state[vid] = {"status": "missing", "reason": "no English captions (manual or auto)"}
        return "missing", ""
    lang = track.get("languageCode")
    url = track["baseUrl"] + "&fmt=json3"
    cap_path = CAPS / f"{vid}.{lang}.json3"
    for attempt in range(4):
        try:
            data = http_get(url, IOS_UA)
            json.loads(data)
            cap_path.write_bytes(data)
            break
        except Exception as e:  # noqa
            code = getattr(e, "code", None)
            if code == 429 and attempt >= 1:
                raise Blocked("HTTP 429 downloading captions")
            if attempt == 3:
                state[vid] = {"status": "error", "reason": f"caption download failed: {e}"[:300]}
                return "error", str(e)
            time.sleep(10 * (attempt + 1))
    state[vid] = {"status": "ok", "caption_type": ctype, "caption_lang": lang, "caption_file": cap_path.name}
    return "ok", ctype


def fetch(limit=None, delay=2.0, skip_official=False):
    RAW.mkdir(exist_ok=True)
    items = list_channel()
    (RAW / "channel_list.json").write_text(json.dumps(items, indent=1, ensure_ascii=False))
    state = load_state()
    pending = [it for it in items if state.get(it["video_id"], {}).get("status") not in ("ok", "missing", "unavailable")]
    if skip_official:
        # videos already covered by AI Engineer's public transcript portal are not re-fetched from YouTube
        pending = [it for it in pending if not (RAW / "official" / f"{it['video_id']}.json").exists()]
    if limit:
        pending = pending[:limit]
    print(f"channel items: {len(items)}; pending: {len(pending)}", flush=True)
    blocked_streak = 0
    for i, it in enumerate(pending, 1):
        vid = it["video_id"]
        try:
            status, info = fetch_one(vid, state, it)
        except Blocked as e:
            status, info = "blocked", str(e)
        except Exception as e:  # noqa
            status, info = "error", str(e)
            state[vid] = {"status": "error", "reason": str(e)[:300]}
        print(f"[{i}/{len(pending)}] {vid} {status} {info if status != 'ok' else ''}", flush=True)
        save_state(state)
        if status == "blocked":
            blocked_streak += 1
            wait = min(900, 60 * 2 ** blocked_streak)
            print(f"rate limited; sleeping {wait}s", flush=True)
            time.sleep(wait)
            if blocked_streak >= 4:
                print("still blocked after repeated backoff; stopping fetch", flush=True)
                break
        else:
            blocked_streak = 0
        time.sleep(delay + random.uniform(0, 1.5))
    save_state(state)


# ---------- building outputs ----------

def parse_json3(path):
    d = json.loads(Path(path).read_text())
    cues = []
    for e in d.get("events", []):
        if not e.get("segs"):
            continue
        text = "".join(s.get("utf8", "") for s in e["segs"])
        text = re.sub(r"\[(?:music|applause|laughter|sighs?|snorts?|coughs?|clears throat|inaudible|silence|cheering|__)\]", " ", text, flags=re.I)
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            cues.append((int(e.get("tStartMs", 0)), text))
    return cues


def parse_vtt(path):
    cues, seen = [], set()
    t = None
    for line in Path(path).read_text().splitlines():
        m = re.match(r"(\d+):(\d+):(\d+)\.(\d+) -->", line)
        if m:
            h, mi, s, ms = map(int, m.groups())
            t = ((h * 60 + mi) * 60 + s) * 1000 + ms
            continue
        if t is None or not line.strip() or line.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        text = html.unescape(re.sub(r"<[^>]+>", "", line))
        text = re.sub(r"\s+", " ", text).strip()
        if text and text not in seen:
            seen.add(text)
            cues.append((t, text))
    return cues


def fmt_ts(ms):
    s = ms // 1000
    h, rem = divmod(s, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def fmt_duration(sec):
    if sec is None:
        return ""
    sec = int(sec)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def paragraphs(cues, window_ms=60000):
    """Group cues into ~1 minute paragraphs, each prefixed with a timestamp link."""
    paras, cur, start = [], [], None
    for t, text in cues:
        if start is None:
            start = t
        if t - start >= window_ms and cur:
            paras.append((start, " ".join(cur)))
            cur, start = [], t
        cur.append(text)
    if cur:
        paras.append((start, " ".join(cur)))
    return paras


def slugify(title, n=60):
    s = unicodedata.normalize("NFKD", title or "").encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return (s[:n].rstrip("-")) or "video"


def yaml_str(s):
    return json.dumps(s if s is not None else "", ensure_ascii=False)


def build():
    items = json.loads((RAW / "channel_list.json").read_text())
    state = load_state()
    dates = json.loads((RAW / "dates.json").read_text()) if (RAW / "dates.json").exists() else {}
    official_dir = RAW / "official"
    OUT.mkdir(exist_ok=True)
    existing = {p.name for p in OUT.glob("*.md")}
    rows, written = [], set()
    for it in items:
        vid = it["video_id"]
        st = state.get(vid, {})
        meta = {}
        mp = META / f"{vid}.info.json"
        if mp.exists():
            meta = json.loads(mp.read_text())
        title = meta.get("title") or it.get("list_title") or vid
        upload = meta.get("upload_date") or meta.get("release_date") or dates.get(vid)
        date_precision = "exact" if upload else ""
        if not upload and it.get("list_upload_date"):
            upload, date_precision = it["list_upload_date"], "approximate"
        upload_iso = f"{upload[:4]}-{upload[4:6]}-{upload[6:]}" if upload else ""
        duration = meta.get("duration") or it.get("list_duration")
        status = st.get("status", "pending")
        url = (f"https://www.youtube.com/shorts/{vid}" if it["tab"] == "shorts"
               else f"https://www.youtube.com/watch?v={vid}")
        row = {
            "video_id": vid,
            "title": title,
            "upload_date": upload_iso,
            "date_precision": date_precision,
            "duration_seconds": int(duration) if duration else "",
            "duration": fmt_duration(duration),
            "url": url,
            "channel_tab": it["tab"],
            "source": "",
            "caption_type": "missing",
            "caption_lang": "",
            "status": "ok",
            "note": "",
            "transcript_file": "",
            "word_count": "",
        }
        paras, source, ctype, clang, source_note = None, "", "", "", ""
        if status == "ok":
            cap = CAPS / st["caption_file"]
            cues = parse_json3(cap) if cap.suffix == ".json3" else parse_vtt(cap)
            if cues:
                paras = paragraphs(cues)
                source, ctype, clang = "youtube", st["caption_type"], st["caption_lang"]
                source_note = f"{'auto-generated' if ctype == 'auto' else 'manual'} English captions from YouTube"
        op = official_dir / f"{vid}.json"
        if paras is None and op.exists():
            od = json.loads(op.read_text())
            segs = [(int(x.get("startMs", 0)), re.sub(r"\s+", " ", x.get("text", "")).strip())
                    for x in od.get("segments", []) if x.get("text", "").strip()]
            if segs:
                paras = segs  # official segments are already paragraph-sized and timestamped
                source, ctype, clang = "ai.engineer", "auto", "en"
                source_note = ("automated transcript from AI Engineer's public data portal "
                               f"([talk page]({od.get('talk_url') or 'https://ai.engineer/talks'}))")
                if od.get("event"):
                    row["event"] = od["event"]
        if paras is None:
            row["status"] = "missing" if status in ("missing", "ok") else status
            if row["status"] == "pending":
                row["status"] = "not_fetched"
            row["note"] = st.get("reason", "") or "not yet fetched"
            if status == "missing":
                row["note"] = "no English captions on YouTube"
        else:
            fname = f"{upload_iso or 'unknown-date'}-{slugify(title)}-{vid}.md"
            words = sum(len(p[1].split()) for p in paras)
            fm = [
                "---",
                f"title: {yaml_str(title)}",
                f"video_id: {yaml_str(vid)}",
                f"url: {yaml_str(url)}",
                f"upload_date: {yaml_str(upload_iso)}",
                f"date_precision: {yaml_str(date_precision)}",
                f"duration: {yaml_str(row['duration'])}",
                f"channel_tab: {yaml_str(it['tab'])}",
                f"source: {yaml_str(source)}",
                f"caption_type: {yaml_str(ctype)}",
                f"caption_lang: {yaml_str(clang)}",
                f"word_count: {words}",
                "---",
                "",
                f"# {title}",
                "",
                f"[Watch on YouTube]({url}) · uploaded {upload_iso or 'unknown'}"
                f"{' (approximate)' if date_precision == 'approximate' else ''} · {row['duration']} · {source_note}",
                "",
                "## Transcript",
                "",
            ]
            body = []
            for t, text in paras:
                sec = t // 1000
                body.append(f"**[{fmt_ts(t)}](https://www.youtube.com/watch?v={vid}&t={sec}s)** {text}")
                body.append("")
            (OUT / fname).write_text("\n".join(fm + body).rstrip() + "\n")
            written.add(fname)
            row.update({"source": source, "caption_type": ctype, "caption_lang": clang,
                        "transcript_file": f"transcripts/{fname}", "word_count": words})
        row.setdefault("event", "")
        rows.append(row)
    for stale in existing - written:
        (OUT / stale).unlink()
    rows.sort(key=lambda r: (r["upload_date"] or "0000", r["video_id"]), reverse=True)
    (ROOT / "index.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    fields = ["video_id", "title", "upload_date", "date_precision", "duration_seconds", "duration", "url",
              "channel_tab", "source", "caption_type", "caption_lang", "status", "note", "transcript_file",
              "word_count", "event"]
    with open(ROOT / "index.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    have = [r for r in rows if r["transcript_file"]]
    summary = {
        "videos_total": len(rows),
        "by_tab": {t: sum(1 for r in rows if r["channel_tab"] == t) for t in TABS},
        "transcripts": len(have),
        "source_youtube": sum(1 for r in have if r["source"] == "youtube"),
        "source_ai_engineer": sum(1 for r in have if r["source"] == "ai.engineer"),
        "manual": sum(1 for r in have if r["caption_type"] == "manual"),
        "auto": sum(1 for r in have if r["caption_type"] == "auto"),
        "no_transcript": len(rows) - len(have),
        "no_transcript_by_status": {s_: sum(1 for r in rows if not r["transcript_file"] and r["status"] == s_)
                                    for s_ in sorted({r["status"] for r in rows if not r["transcript_file"]})},
        "upload_date_min": min((r["upload_date"] for r in rows if r["upload_date"]), default=""),
        "upload_date_max": max((r["upload_date"] for r in rows if r["upload_date"]), default=""),
    }
    (ROOT / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", action="store_true", help="rebuild outputs only")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--delay", type=float, default=2.0)
    ap.add_argument("--skip-official", action="store_true",
                    help="don't fetch from YouTube videos already filled from ai.engineer's portal")
    ap.add_argument("--retry-failed", action="store_true", help="also retry videos marked unavailable")
    a = ap.parse_args()
    if not a.build:
        if a.retry_failed and STATE.exists():
            st = load_state()
            for v in st:
                if st[v].get("status") == "unavailable":
                    st[v]["status"] = "error"
            save_state(st)
        fetch(a.limit, a.delay, a.skip_official)
    build()


if __name__ == "__main__":
    main()
