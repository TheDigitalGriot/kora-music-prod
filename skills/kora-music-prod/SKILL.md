---
name: kora-music-prod
description: >
  High-fidelity YouTube audio acquisition for music production. Use WHENEVER the user wants to download,
  rip, grab, pull, save, or source a song, sample, track, acapella, instrumental, loop, or stem from a
  YouTube (or youtu.be) link for sampling, remixing, flipping, or production — even if they just paste a
  YouTube URL and say "grab this" or "get the audio". Downloads the original stream with yt-dlp and
  transcodes to the chosen format (WAV/FLAC for production fidelity, or MP3 at a chosen bitrate), tags
  it, and files it in the music library. An opt-in --stems mode hands the track to Lalal.ai for
  stem-splitting and stages it for the RVC/ComfyUI pipeline. Prefer this over any third-party
  converter site — yt-dlp gets higher fidelity straight from the source.
---

# Kora — music acquisition for production

Get clean, high-fidelity audio out of YouTube and into the user's library, ready to drag into a DAW.
The core is three steps; a fourth is opt-in.

```
1 Download  →  2 Tag  →  3 Organize     (core — ends at a tidy file in the library)
                                  └→ 4 Stems  (opt-in --stems: Lalal.ai split → staged for RVC/ComfyUI)
```

Responsible use: this is for content the user owns, has licensed, or is sampling within fair-use /
clearance norms. Mention it once if relevant; don't nag.

## Core workflow

1. **Download** — run `scripts/kora_fetch.py <url> --format <wav|flac|mp3> [--bitrate 320] [--out DIR]`.
   It uses yt-dlp to pull the best audio stream and ffmpeg to transcode. Default format is **wav**
   (lossless, best for sampling); pass `--format mp3 --bitrate 320` to match a converter-site grab, or
   `--format flac` for compressed-lossless. Quality is **chosen per download** — confirm the format
   with the user if they didn't say, defaulting to wav for production.
2. **Tag** — `scripts/kora_tag.py` writes artist/title/album/date and the source URL into the file
   (yt-dlp embeds basics; this enriches/cleans them, e.g. splitting "Artist - Title" from the video
   title). So the library shows real metadata, not "videoID".
3. **Organize** — files land in the music library with clean naming
   (`<Artist> - <Title> [<id>].<ext>`). Default dir is `KORA_MUSIC_DIR` if set, else `./kora-downloads`.
   On this machine point `KORA_MUSIC_DIR` at the music library (e.g. `D:\Music\Samples\kora`). Keep the
   path in the project's CLAUDE.md / a setting, not hard-coded.

After step 3, the job is done: a clean, tagged file ready for the DAW. Report the path.

## Optional pipeline hook (--stems)

Only when the user asks for stems / wants to continue into the voice-conversion or generative pipeline.
Read `references/pipeline-hook.md`, then run `scripts/kora_stems.py <file>` — it sends the audio to the
Lalal.ai API (needs `LALALAI_API_KEY`), retrieves the stems (vocals / instrumental / drums / bass /
etc.), and stages them where the RVC/ComfyUI rig expects (e.g. `D:\Music\Stems\<track>`). This is the
front door of the AI music pipeline: paste a URL → tagged file → stems → ready for RVC/ComfyUI.

## Notes

- **First-run deps:** ensure `yt-dlp`, `mutagen`, `requests` (see requirements.txt) and the **ffmpeg**
  system binary are installed. yt-dlp without ffmpeg can't transcode to wav/mp3.
- **Highest fidelity:** YouTube's best audio is Opus/AAC ~128–160 kbps equivalent; transcoding to WAV
  preserves it losslessly but does not *add* quality beyond the source — wav is about clean DAW import
  and no further generational loss, which is what matters for sampling.
- **Playlists / multiple URLs:** kora_fetch accepts a single URL by default; for a batch, loop over
  URLs and report each path.
- Prefer yt-dlp over scraping converter websites — higher quality, no Cloudflare/ad gauntlet, scriptable.
