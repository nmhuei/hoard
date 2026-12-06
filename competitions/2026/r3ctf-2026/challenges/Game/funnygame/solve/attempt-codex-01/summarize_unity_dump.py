#!/usr/bin/env python3
from pathlib import Path
import json, re

ROOT = Path(__file__).resolve().parent
INP = ROOT / "logs/unity_dump/interesting_objects.jsonl"
OUT = ROOT / "logs/unity_custom_summary.txt"

def main():
    scripts = []
    monos = []
    textassets = []
    with INP.open() as f:
        for line in f:
            row = json.loads(line)
            txt = row["text"]
            if row["type"] == "MonoScript" and "Assembly-CSharp" in txt:
                m = re.search(r"m_ClassName='([^']+)'", txt)
                scripts.append((row["path_id"], m.group(1) if m else row["name"], txt[:1000]))
            elif row["type"] == "MonoBehaviour":
                if any(k in txt for k in ("Timing", "Seal", "Chart", "Ledger", "Flag", "R3CTF", "Funny", "Vault")):
                    monos.append((row["file"], row["path_id"], row["name"], txt[:3000]))
            elif row["type"] == "TextAsset":
                textassets.append((row["file"], row["path_id"], row["name"], txt[:3000]))
    lines = ["== Assembly-CSharp MonoScripts =="]
    for pid, name, txt in scripts:
        lines.append(f"{pid}: {name}")
    lines.append("\n== Interesting MonoBehaviours ==")
    for file, pid, name, txt in monos[:500]:
        lines.append(f"--- {file} path={pid} name={name}")
        lines.extend("  " + line[:240] for line in txt.splitlines()[:30])
    lines.append("\n== TextAssets ==")
    for file, pid, name, txt in textassets:
        lines.append(f"--- {file} path={pid} name={name}")
        lines.extend("  " + line[:240] for line in txt.splitlines()[:20])
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT}")
    print("\n".join(lines[:500]))

if __name__ == "__main__":
    main()
