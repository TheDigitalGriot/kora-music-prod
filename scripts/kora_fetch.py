#!/usr/bin/env python3
"""
kora_fetch — download high-fidelity audio from a YouTube URL with yt-dlp + ffmpeg.

Pulls the best audio stream and transcodes to the chosen format. WAV (default) is lossless and best for
sampling; MP3 honors --bitrate. Prints the final file path on success.

Usage:
    python kora_fetch.py <url> [--format wav|flac|mp3] [--bitrate 320] [--out DIR]

Requires: yt-dlp, and the ffmpeg system binary (for transcoding).
"""
import argparse, os, shutil, subprocess, sys

def ytdlp_cmd():
    for exe in ("yt-dlp", "yt-dlp.exe"):
        if shutil.which(exe):
            return [exe]
    # fall back to the python module
    return [sys.executable, "-m", "yt_dlp"]

def main():
    ap = argparse.ArgumentParser(description="Download audio from YouTube for production.")
    ap.add_argument("url")
    ap.add_argument("--format", default="wav", choices=["wav", "flac", "mp3"])
    ap.add_argument("--bitrate", default="320", help="MP3 bitrate (kbps); ignored for wav/flac")
    ap.add_argument("--out", default=os.environ.get("KORA_MUSIC_DIR", "./kora-downloads"))
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)
    if not (shutil.which("ffmpeg") or shutil.which("ffmpeg.exe")):
        sys.stderr.write("ERROR: ffmpeg not found on PATH — required to transcode. Install ffmpeg.\n")
        sys.exit(2)

    out_tmpl = os.path.join(a.out, "%(uploader)s - %(title)s [%(id)s].%(ext)s")
    cmd = ytdlp_cmd() + [
        "-x", "--audio-format", a.format,
        "--no-playlist", "--embed-metadata", "--add-metadata",
        "-o", out_tmpl,
        "--print", "after_move:filepath",
    ]
    cmd += ["--audio-quality", f"{a.bitrate}K"] if a.format == "mp3" else ["--audio-quality", "0"]
    cmd += [a.url]

    res = subprocess.run(cmd, capture_output=True, text=True)
    path = (res.stdout or "").strip().splitlines()[-1] if res.stdout.strip() else ""
    if res.returncode != 0 or not path:
        sys.stderr.write(res.stderr or "yt-dlp failed.\n")
        sys.exit(res.returncode or 1)
    print(path)

if __name__ == "__main__":
    main()
