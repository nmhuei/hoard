#!/usr/bin/env python3
import argparse
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
import sys
import time


HERE = Path(__file__).resolve().parent
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(text, limit=3000):
    return text[:limit].replace("\r", "\\r").replace("\n", "\\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--attempts", type=int, default=6)
    ap.add_argument("--sleep", type=float, default=60.0)
    ap.add_argument("--rounds", type=int, default=80)
    ap.add_argument("--forged-per-round", type=int, default=4)
    args = ap.parse_args()

    outdir = HERE / "load-verify-race-watch" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    summary = {
        "approach": "detached instancer availability watcher that runs the saved /api/load verifier-state race probe whenever a game host is available",
        "attempts_requested": args.attempts,
        "sleep": args.sleep,
        "rounds": args.rounds,
        "forged_per_round": args.forged_per_round,
        "records": [],
        "flags": [],
    }
    summary_path = outdir / "summary.json"
    for idx in range(1, args.attempts + 1):
        nonce = "CDX06_RACE_WATCH_%s_%02d" % (stamp(), idx)
        cmd = [
            sys.executable,
            str(HERE / "load_verify_race_probe.py"),
            "--rounds",
            str(args.rounds),
            "--forged-per-round",
            str(args.forged_per_round),
            "--nonce",
            nonce,
        ]
        started = time.time()
        try:
            proc = subprocess.run(cmd, cwd=str(HERE.parents[4]), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=240)
            stdout = proc.stdout
            returncode = proc.returncode
        except subprocess.TimeoutExpired as exc:
            stdout = (exc.stdout or "") + "\n[TIMEOUT]"
            returncode = 124
        log = outdir / ("attempt_%02d.log" % idx)
        log.write_text(stdout, encoding="utf-8")
        flags = sorted(set(x for x in FLAG_RE.findall(stdout) if x != "NHNC{...}"))
        record = {
            "attempt": idx,
            "nonce": nonce,
            "returncode": returncode,
            "elapsed_sec": round(time.time() - started, 2),
            "log": str(log),
            "stdout_preview": compact(stdout),
            "flags": flags,
        }
        summary["records"].append(record)
        summary["flags"] = sorted(set(summary["flags"]) | set(flags))
        summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
        print(json.dumps({"attempt": idx, "returncode": returncode, "flags": summary["flags"], "log": str(log)}, ensure_ascii=True), flush=True)
        if flags or returncode == 2:
            return 0
        if idx < args.attempts:
            time.sleep(args.sleep)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
