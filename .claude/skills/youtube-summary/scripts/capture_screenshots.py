#!/usr/bin/env python3
"""
Capture screenshots from a YouTube video at specified timestamps.
Uses yt-dlp to get stream URL (no full download) + ffmpeg to extract frames.

Usage:
  python3 capture_screenshots.py <URL_or_video_id> <output_dir> <t1> [t2 t3 ...]

  Timestamps can be:
    - Seconds (int/float): 90, 125.5
    - MM:SS format:        1:30
    - HH:MM:SS format:     0:01:30

Examples:
  python3 capture_screenshots.py https://youtu.be/abc123 ./screenshots 30 90 180
  python3 capture_screenshots.py abc123 ./screenshots 0:30 1:30 3:00
"""

import sys
import os
import re
import subprocess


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


def parse_timestamp(ts: str) -> float:
    """Convert timestamp string to seconds (float)."""
    ts = ts.strip()
    # Already numeric
    try:
        return float(ts)
    except ValueError:
        pass
    # MM:SS or HH:MM:SS
    parts = ts.split(":")
    if len(parts) == 2:
        return int(parts[0]) * 60 + float(parts[1])
    elif len(parts) == 3:
        return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
    raise ValueError(f"Cannot parse timestamp: {ts}")


def seconds_to_label(seconds: float) -> str:
    """Convert seconds to filename-safe label like 01m30s."""
    t = int(seconds)
    h, remainder = divmod(t, 3600)
    m, s = divmod(remainder, 60)
    if h > 0:
        return f"{h:02d}h{m:02d}m{s:02d}s"
    return f"{m:02d}m{s:02d}s"


def get_stream_url(video_id: str) -> str:
    """Get direct stream URL via yt-dlp (no download)."""
    url = f"https://www.youtube.com/watch?v={video_id}"
    result = subprocess.run(
        ["yt-dlp", "-f", "best[ext=mp4]/bestvideo[ext=mp4]/best",
         "--get-url", "--quiet", url],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        raise RuntimeError(f"yt-dlp failed: {result.stderr.strip()}")
    stream_url = result.stdout.strip().splitlines()[0]
    if not stream_url:
        raise RuntimeError("yt-dlp returned empty stream URL")
    return stream_url


def capture_frame(stream_url: str, timestamp_seconds: float, output_path: str) -> bool:
    """Extract a single frame at the given timestamp using ffmpeg."""
    result = subprocess.run(
        ["ffmpeg",
         "-ss", str(timestamp_seconds),
         "-i", stream_url,
         "-vframes", "1",
         "-q:v", "2",
         output_path, "-y",
         "-loglevel", "warning"],
        capture_output=True, text=True
    )
    return result.returncode == 0


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)

    url_or_id = sys.argv[1]
    output_dir = sys.argv[2]
    timestamp_args = sys.argv[3:]

    video_id = extract_video_id(url_or_id)
    timestamps = [parse_timestamp(t) for t in timestamp_args]

    os.makedirs(output_dir, exist_ok=True)

    print(f"Getting stream URL for {video_id}...")
    stream_url = get_stream_url(video_id)
    print("Stream URL obtained.")

    results = []
    for ts in timestamps:
        label = seconds_to_label(ts)
        output_path = os.path.join(output_dir, f"screenshot_{label}.jpg")
        print(f"  Capturing {label}...", end=" ", flush=True)
        ok = capture_frame(stream_url, ts, output_path)
        if ok:
            print("OK")
            results.append({"timestamp": ts, "label": label, "path": output_path})
        else:
            print("FAILED")

    print(f"\nDone. {len(results)}/{len(timestamps)} screenshots saved to: {output_dir}")
    for r in results:
        print(f"  [{r['label']}] {r['path']}")


if __name__ == "__main__":
    main()
