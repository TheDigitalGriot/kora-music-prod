#!/usr/bin/env python3
"""
kora_stems — optional pipeline hook: split a downloaded track into stems via the LALAL.AI API, then
stage them for the RVC/ComfyUI rig.

This follows the official LALAL.AI API flow (upload -> split -> poll check -> download). Cross-check
exact field names against the official examples (github.com/OmniSaleGmbH/lalalai) if the API changes.

Usage:
    LALALAI_API_KEY=...  python kora_stems.py <file> [--stem vocals] [--out DIR]

--stem: vocals | drums | bass | piano | electric_guitar | acoustic_guitar | synthesizer | voice
--out : where stems are written (default $KORA_STEMS_DIR or ./stems/<track>)
"""
import argparse, os, sys, time

API = "https://www.lalal.ai/api"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--stem", default="vocals")
    ap.add_argument("--out", default=os.environ.get("KORA_STEMS_DIR"))
    a = ap.parse_args()

    key = os.environ.get("LALALAI_API_KEY")
    if not key:
        sys.stderr.write("Set LALALAI_API_KEY to use the --stems hook. See references/pipeline-hook.md\n")
        sys.exit(2)
    if not os.path.exists(a.file):
        sys.stderr.write(f"file not found: {a.file}\n"); sys.exit(1)
    try:
        import requests
    except ImportError:
        sys.stderr.write("pip install requests\n"); sys.exit(1)

    track = os.path.splitext(os.path.basename(a.file))[0]
    out = a.out or os.path.join("stems", track)
    os.makedirs(out, exist_ok=True)
    auth = {"Authorization": f"license {key}"}

    # 1) upload
    with open(a.file, "rb") as fh:
        up = requests.post(f"{API}/upload/", headers={**auth,
            "Content-Disposition": f'attachment; filename="{os.path.basename(a.file)}"'}, data=fh)
    up.raise_for_status()
    j = up.json()
    if j.get("status") != "success":
        sys.stderr.write(f"upload failed: {j}\n"); sys.exit(1)
    file_id = j["id"]

    # 2) request split
    import json as _json
    params = [{"id": file_id, "stem": a.stem, "splitter": "phoenix"}]
    sp = requests.post(f"{API}/split/", headers=auth, data={"params": _json.dumps(params)})
    sp.raise_for_status()

    # 3) poll
    result = None
    for _ in range(120):
        ck = requests.post(f"{API}/check/", headers=auth, data={"id": file_id})
        ck.raise_for_status()
        res = ck.json().get("result", {}).get(file_id, {})
        task = res.get("task", {})
        if task.get("state") == "success":
            result = res.get("split", {}); break
        if task.get("state") == "error":
            sys.stderr.write(f"split error: {task}\n"); sys.exit(1)
        time.sleep(3)
    if not result:
        sys.stderr.write("timed out waiting for split.\n"); sys.exit(1)

    # 4) download stem + backing track
    for label, url in (("stem", result.get("stem_track")), ("back", result.get("back_track"))):
        if not url:
            continue
        dst = os.path.join(out, f"{track}_{a.stem}_{label}.wav")
        r = requests.get(url); r.raise_for_status()
        with open(dst, "wb") as w:
            w.write(r.content)
        print(dst)

if __name__ == "__main__":
    main()
