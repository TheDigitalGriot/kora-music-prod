---
description: Grab high-quality audio from a YouTube URL for production (WAV/FLAC/MP3)
argument-hint: <youtube-url> [--format wav|flac|mp3] [--bitrate 320] [--stems]
allowed-tools: Bash(python:*), Bash(python3:*), Bash(yt-dlp:*), Read
---

Acquire audio from YouTube for music production using the kora-music-prod scripts.

Arguments: $ARGUMENTS

Steps:
1. Parse the URL and flags from the arguments. Default `--format wav` if none given (lossless, best for
   sampling). Honor `--bitrate` only for mp3.
2. Download + transcode:
   `python "${CLAUDE_PLUGIN_ROOT}/scripts/kora_fetch.py" <url> --format <fmt> [--bitrate N] [--out "$KORA_MUSIC_DIR"]`
3. Tag the result: `python "${CLAUDE_PLUGIN_ROOT}/scripts/kora_tag.py" <downloaded-file>`
4. If `--stems` was passed, continue into the pipeline:
   `python "${CLAUDE_PLUGIN_ROOT}/scripts/kora_stems.py" <downloaded-file>`
   (requires `LALALAI_API_KEY`; see references/pipeline-hook.md).
5. Report the final file path (and stem paths if applicable). Keep it short.

If yt-dlp, mutagen, or ffmpeg are missing, install them first (see requirements.txt) — yt-dlp needs the
ffmpeg system binary to transcode.
