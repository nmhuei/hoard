#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
from pathlib import Path


def parse_final(jsonl_path):
    try:
        with open(jsonl_path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if row.get("event") == "final" and row.get("final"):
                    return row.get("final"), row.get("nonce", "")
    except FileNotFoundError:
        return None, ""
    return None, ""


def summarize(jsonl_path):
    summary = []
    try:
        with open(jsonl_path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if row.get("event") == "round_submitted":
                    summary.append(f"r{row.get('round')}:{len(row.get('survivors', []))}")
                elif row.get("event") == "failed":
                    summary.append("failed:" + row.get("reason", "?"))
    except FileNotFoundError:
        pass
    return ",".join(summary)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--nonce", required=True)
    ap.add_argument("--attempt-prefix", default="solve/attempt-codex-15/verify_replay")
    ap.add_argument("--sessions-seq", default="64,64,72,64,80,64,96,64,72,64")
    ap.add_argument("--workers", type=int, default=64)
    args = ap.parse_args()

    sessions_seq = [int(x) for x in args.sessions_seq.split(",") if x.strip()]
    for attempt_no, sessions in enumerate(sessions_seq, 1):
        jsonl_path = Path(f"{args.attempt_prefix}_{attempt_no:02d}.jsonl")
        out_path = Path(f"{args.attempt_prefix}_{attempt_no:02d}.out")
        cmd = [
            sys.executable,
            "solve/attempt-codex-15/concurrent_objectid_batch_solve.py",
            args.base,
            "--sessions",
            str(sessions),
            "--workers",
            str(min(args.workers, sessions)),
            "--nonce",
            args.nonce,
            "--out",
            str(jsonl_path),
        ]
        print(f"attempt={attempt_no} sessions={sessions} out={out_path} jsonl={jsonl_path}", flush=True)
        with open(out_path, "wb") as out:
            proc = subprocess.run(cmd, stdout=out, stderr=subprocess.STDOUT)
        final, nonce = parse_final(jsonl_path)
        print(f"attempt={attempt_no} rc={proc.returncode} summary={summarize(jsonl_path)}", flush=True)
        if final:
            print(f"NONCE={nonce} FINAL={final}", flush=True)
            print(f"VERIFY_RUN={attempt_no} VERIFY_OUT={out_path} VERIFY_JSONL={jsonl_path}", flush=True)
            return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
