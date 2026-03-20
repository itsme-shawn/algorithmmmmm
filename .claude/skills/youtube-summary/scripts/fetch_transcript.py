#!/usr/bin/env python3
"""
Fetch YouTube transcript using youtube-transcript-api.
Usage:
  python3 fetch_transcript.py <video_id_or_url> [lang]          # plain text
  python3 fetch_transcript.py <video_id_or_url> [lang] --json   # JSON with timestamps
"""

import sys
import re
import json

def extract_video_id(url_or_id: str) -> str:
    patterns = [
        r'(?:v=|youtu\.be/)([A-Za-z0-9_-]{11})',
        r'^([A-Za-z0-9_-]{11})$',
    ]
    for pattern in patterns:
        m = re.search(pattern, url_or_id)
        if m:
            return m.group(1)
    raise ValueError(f"Cannot extract video ID from: {url_or_id}")

def fetch(video_id: str, lang: str = "ko", as_json: bool = False):
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "youtube-transcript-api", "-q"])
        from youtube_transcript_api import YouTubeTranscriptApi

    api = YouTubeTranscriptApi()

    fallbacks = [lang, "ko", "en", "a.ko", "a.en"]
    seen = []
    for l in fallbacks:
        if l not in seen:
            seen.append(l)

    last_err = None
    for l in seen:
        try:
            transcript = api.fetch(video_id, languages=[l])
            if as_json:
                items = [{"text": item.text, "start": item.start, "duration": item.duration} for item in transcript]
                return json.dumps(items, ensure_ascii=False)
            else:
                return "\n".join(item.text for item in transcript)
        except Exception as e:
            last_err = e
            continue

    raise RuntimeError(f"No transcript found for {video_id}. Last error: {last_err}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 fetch_transcript.py <video_id_or_url> [lang] [--json]")
        sys.exit(1)

    args = sys.argv[1:]
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]

    url_or_id = args[0]
    lang = args[1] if len(args) > 1 else "ko"

    video_id = extract_video_id(url_or_id)
    result = fetch(video_id, lang, as_json=as_json)
    print(result)
