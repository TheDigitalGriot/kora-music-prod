#!/usr/bin/env python3
"""
kora_tag — clean up / enrich metadata on a downloaded audio file with mutagen.

yt-dlp's --embed-metadata writes basics; this parses a clean Artist/Title out of the
"<Artist> - <Title> [<id>]" filename and writes proper tags, and records the source if given.

Usage:
    python kora_tag.py <file> [--artist NAME] [--title NAME] [--source URL]
"""
import argparse, os, re, sys

def parse_name(path):
    base = os.path.splitext(os.path.basename(path))[0]
    base = re.sub(r"\s*\[[A-Za-z0-9_\-]{6,}\]\s*$", "", base)  # strip trailing [videoID]
    m = re.match(r"(.+?)\s+-\s+(.+)$", base)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return None, base.strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--artist")
    ap.add_argument("--title")
    ap.add_argument("--source")
    a = ap.parse_args()
    if not os.path.exists(a.file):
        sys.stderr.write(f"file not found: {a.file}\n"); sys.exit(1)

    artist, title = parse_name(a.file)
    artist = a.artist or artist
    title = a.title or title

    try:
        from mutagen import File as MFile
    except ImportError:
        sys.stderr.write("mutagen not installed (pip install mutagen) — skipping tagging.\n"); sys.exit(0)

    audio = MFile(a.file, easy=True)
    if audio is None:
        # WAV often has no easy tag container; try non-easy / skip gracefully
        sys.stderr.write("note: this format has limited tag support; metadata may be partial.\n")
        print(a.file); return
    if artist:
        audio["artist"] = artist
        audio["albumartist"] = artist
    if title:
        audio["title"] = title
    if a.source:
        try:
            audio["website"] = a.source
        except Exception:
            pass
    audio.save()
    print(f"tagged: artist={artist!r} title={title!r} -> {a.file}")

if __name__ == "__main__":
    main()
