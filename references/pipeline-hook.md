# The optional pipeline hook (--stems)

Off by default. Only engage it when the user explicitly wants stems or wants to continue into the
voice-conversion / generative pipeline. This is what turns kora from "audio grabber" into the **front
door of the AI music production pipeline**.

```
kora_fetch → kora_tag → [--stems] → Lalal.ai split → staged stems → RVC (Applio) / ComfyUI
```

## What `kora_stems.py` does

1. Uploads the downloaded track to the **LALAL.AI API** (needs `LALALAI_API_KEY`).
2. Requests a split for the chosen stem (default `vocals`; also drums, bass, piano, guitar, synth).
3. Polls until done, then downloads the **stem** and the **backing track** (everything else).
4. Writes them to `KORA_STEMS_DIR` (or `./stems/<track>/`).

## Wiring into the rest of the rig

- For **RVC voice conversion** (Applio / ComfyUI TTS Audio Suite): the `vocals` stem is the *source*
  performance to convert; stage it where the rig reads sources. The trained voice models live in
  `D:\AI-Models\RVC`.
- For **cleaner training data**: Lalal.ai also offers **dereverb** and **voice cleaner** — a dry,
  de-reverbed vocal makes a noticeably better RVC training set (the single biggest quality lever).
- For **generative** work (ComfyUI audio, Foundation-1 / RC-stable-audio-tools): stems and samples feed
  the generative stage; Foundation-1 also emits MIDI for arrangement.

## Config

| Env var | Purpose |
|---|---|
| `LALALAI_API_KEY` | Lalal.ai API license key (required for this hook) |
| `KORA_STEMS_DIR` | where stems are written (default `./stems/<track>`) |

## Notes

- The script follows the official LALAL.AI API flow (upload → split → check → download). If field names
  drift, cross-check the official examples at `github.com/OmniSaleGmbH/lalalai` (you have it cloned).
- This hook is intentionally separate from the core: the core never needs an API key or network beyond
  YouTube, so kora stays a clean, self-contained acquisition tool unless you opt in.
