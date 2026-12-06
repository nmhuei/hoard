#!/usr/bin/env python3
from pathlib import Path
import json
import UnityPy

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "extracted/FunnyGame_Data"
OUTDIR = ROOT / "logs/unity_dump"
OUTDIR.mkdir(parents=True, exist_ok=True)

interesting = ("Timing", "Seal", "Fingerprint", "Chart", "Ledger", "Nonce", "Flag", "R3CTF", "Funny")

def safe_read(obj):
    try:
        return obj.read()
    except Exception as e:
        return f"<read-error {type(e).__name__}: {e}>"

def main():
    files = [BASE / "globalgamemanagers", BASE / "globalgamemanagers.assets", BASE / "resources.assets", BASE / "sharedassets0.assets", BASE / "level0"]
    rows = []
    for f in files:
        if not f.exists():
            continue
        print(f"loading {f.relative_to(ROOT)}")
        env = UnityPy.load(str(f))
        for obj in env.objects:
            tname = obj.type.name
            data = safe_read(obj)
            name = getattr(data, "name", "") if not isinstance(data, str) else ""
            blob = ""
            try:
                blob = str(data)
            except Exception:
                blob = repr(data)
            if any(k in name or k in blob for k in interesting) or tname in ("MonoScript", "MonoBehaviour", "TextAsset"):
                row = {
                    "file": str(f.relative_to(ROOT)),
                    "path_id": obj.path_id,
                    "type": tname,
                    "name": name,
                    "text": blob[:8000],
                }
                rows.append(row)
    out = OUTDIR / "interesting_objects.jsonl"
    with out.open("w") as fp:
        for row in rows:
            fp.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"wrote {out} rows={len(rows)}")
    for row in rows[:80]:
        print(f"{row['file']} {row['type']} {row['path_id']} {row['name']}")
        text = row["text"].replace("\\n", "\n")
        for line in text.splitlines()[:8]:
            if any(k in line for k in interesting):
                print("  " + line[:240])

if __name__ == "__main__":
    main()
