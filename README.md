# kora-music-prod

**High-fidelity YouTube audio acquisition for music production.** Named for the *kora* — the griot's
harp. Paste a YouTube link, get a clean, tagged, well-filed audio file ready to drag into your DAW.
Built on **yt-dlp** (the original stream, transcoded losslessly) — not a third-party converter site, so
the quality is higher and the workflow is scriptable.

Companion to `ytmp4-ai-digest` (which digests video *content*); kora handles audio *acquisition*.

## What it does

```
1 Download  →  2 Tag  →  3 Organize          core: a tidy file in your library
                                  └→ 4 Stems  opt-in (--stems): Lalal.ai split → staged for RVC/ComfyUI
```

- **Configurable quality per download** — WAV (default, lossless, best for sampling), FLAC, or MP3 at a
  chosen bitrate (e.g. 320).
- **Proper tags** — real artist/title/album/source, not "videoID".
- **Organized** — filed into your library (`KORA_MUSIC_DIR`) with clean naming.
- **Optional pipeline hook** — `--stems` routes the track through Lalal.ai stem-splitting and stages it
  for the voice-conversion (RVC) / generative (ComfyUI) rig.

## Install

```bash
claude plugin marketplace add TheDigitalGriot/kora-music-prod
claude plugin install kora-music-prod@kora-music-prod
pip install -r requirements.txt   # yt-dlp, mutagen, requests
# plus ffmpeg system binary:  winget install Gyan.FFmpeg  (Windows)  /  brew install ffmpeg (macOS)
```

## Use

In Claude Code: `/kora <youtube-url> [--format wav|flac|mp3] [--bitrate 320] [--stems]`
Or just paste a YouTube link and ask to grab the audio — the skill triggers.

Set `KORA_MUSIC_DIR` to your library (e.g. `D:\Music\Samples\kora`). For the `--stems` hook, set
`LALALAI_API_KEY`.

## Components

- `skills/kora-music-prod/SKILL.md` — the workflow (download → tag → organize, + opt-in stems).
- `commands/kora.md` — the `/kora` slash command (Claude Code).
- `scripts/kora_fetch.py` — yt-dlp download + transcode.
- `scripts/kora_tag.py` — metadata tagging (mutagen).
- `scripts/kora_stems.py` — Lalal.ai stem-split hook.
- `references/pipeline-hook.md` — the optional pipeline integration detail.

## Responsible use

For content you own, have licensed, or are sampling within fair-use / clearance norms.

> Cowork note: skills run in Cowork; slash commands are a Claude Code surface. The core acquisition
> flow works in both via the skill.
