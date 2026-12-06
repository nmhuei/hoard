#!/usr/bin/env python3
import argparse
import concurrent.futures
import http.cookiejar
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


INNER_MIN = 100
INNER_MAX = 520


def hx_add(hex_id, delta):
    return f"{(int(hex_id, 16) + delta) & ((1 << 96) - 1):024x}"


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


class Client:
    def __init__(self, base, idx):
        self.base = base.rstrip("/") + "/"
        self.idx = idx
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))
        self.alive = True
        self.last_public = None

    def request_json(self, method, path, body=None, timeout=15):
        data = None
        headers = {"accept": "application/json", "user-agent": f"codex-concurrent-objectid/{self.idx}"}
        if body is not None:
            data = json.dumps(body).encode()
            headers["content-type"] = "application/json"
        req = urllib.request.Request(
            urllib.parse.urljoin(self.base, path.lstrip("/")),
            method=method,
            headers=headers,
            data=data,
        )
        try:
            with self.opener.open(req, timeout=timeout) as resp:
                raw = resp.read().decode(errors="replace")
                parsed = json.loads(raw or "{}")
                return {"ok_http": True, "status": resp.status, "json": parsed, "raw": raw}
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode(errors="replace")
            try:
                parsed = json.loads(raw or "{}")
            except Exception:
                parsed = {"raw": raw}
            return {"ok_http": False, "status": exc.code, "json": parsed, "raw": raw}
        except Exception as exc:
            return {"ok_http": False, "status": -1, "json": {"error": repr(exc)}, "raw": repr(exc)}

    def register(self):
        return self.request_json("POST", "/api/register", {"name": "whale"})

    def start_round(self):
        row = self.request_json("POST", "/api/round/start", {})
        try:
            self.last_public = row["json"]["publicRecord"]["id"]
        except Exception:
            self.last_public = None
        return row

    def submit(self, record_id):
        return self.request_json("POST", "/api/round/submit", {"recordId": record_id})


def run_parallel(items, fn, workers, label):
    started = time.time()
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(fn, item): item for item in items}
        for fut in concurrent.futures.as_completed(futs):
            item = futs[fut]
            try:
                rows.append((item, fut.result()))
            except Exception as exc:
                rows.append((item, {"ok_http": False, "status": -1, "json": {"error": repr(exc)}}))
    return {"label": label, "elapsed": time.time() - started, "rows": rows}


def log_line(fh, event, **fields):
    row = {"t": now(), "event": event, **fields}
    print(json.dumps(row, sort_keys=True), flush=True)
    fh.write(json.dumps(row, sort_keys=True) + "\n")
    fh.flush()


def solve(base, sessions, workers, out_path, nonce=""):
    clients = [Client(base, i) for i in range(sessions)]
    final = None
    with open(out_path, "a", encoding="utf-8") as log:
        log_line(log, "start", base=base, sessions=sessions, workers=workers, nonce=nonce)

        reg = run_parallel(clients, lambda c: c.register(), workers, "register")
        log_line(
            log,
            "registered",
            elapsed=round(reg["elapsed"], 3),
            statuses=[r["status"] for _, r in sorted(reg["rows"], key=lambda x: x[0].idx)],
        )

        active = clients[:]
        for round_index in range(4):
            if len(active) < 2:
                log_line(log, "failed", reason="fewer than two active sessions", active=len(active))
                return None

            started = run_parallel(active, lambda c: c.start_round(), workers, f"round{round_index+1}_start")
            start_rows = []
            for c, row in sorted(started["rows"], key=lambda x: x[0].idx):
                pub = None
                try:
                    pub = row["json"]["publicRecord"]["id"]
                except Exception:
                    pass
                start_rows.append({"idx": c.idx, "status": row["status"], "public": pub, "body": row["json"]})
            log_line(log, "round_started", round=round_index + 1, elapsed=round(started["elapsed"], 3), rows=start_rows)

            with_public = [c for c in active if c.last_public]
            ordered = sorted(with_public, key=lambda c: int(c.last_public, 16))
            pairs = []
            for prev, curr in zip(ordered, ordered[1:]):
                diff = int(curr.last_public, 16) - int(prev.last_public, 16)
                inferred_inner = diff - 2
                candidate = hx_add(prev.last_public, 1)
                plausible = INNER_MIN <= inferred_inner <= INNER_MAX
                pairs.append({
                    "prev_idx": prev.idx,
                    "idx": curr.idx,
                    "prev_public": prev.last_public,
                    "public": curr.last_public,
                    "diff": diff,
                    "inferred_inner": inferred_inner,
                    "candidate": candidate,
                    "plausible": plausible,
                })
            log_line(log, "round_pairs", round=round_index + 1, pairs=pairs)

            attempts = [(curr, hx_add(prev.last_public, 1)) for prev, curr in zip(ordered, ordered[1:])
                        if INNER_MIN <= int(curr.last_public, 16) - int(prev.last_public, 16) - 2 <= INNER_MAX]
            if not attempts:
                log_line(log, "failed", reason="no plausible adjacent pairs", round=round_index + 1)
                return None

            submitted = run_parallel(attempts, lambda item: item[0].submit(item[1]), workers, f"round{round_index+1}_submit")
            survivors = []
            submit_rows = []
            for (client, candidate), row in sorted(submitted["rows"], key=lambda x: x[0][0].idx):
                ok = row["ok_http"] and row["json"].get("ok") is True
                complete = ok and row["json"].get("complete") is True
                submit_rows.append({
                    "idx": client.idx,
                    "candidate": candidate,
                    "status": row["status"],
                    "ok": ok,
                    "body": row["json"],
                })
                if ok:
                    survivors.append(client)
                    if complete and row["json"].get("final"):
                        final = row["json"]["final"]
            log_line(log, "round_submitted", round=round_index + 1, rows=submit_rows, survivors=[c.idx for c in survivors])
            if final:
                log_line(log, "final", final=final, nonce=nonce)
                return final
            active = survivors

        log_line(log, "done_no_final", active=[c.idx for c in active])
    return final


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--sessions", type=int, default=16)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--out", default="solve/attempt-codex-15/concurrent_objectid_batch_solve.jsonl")
    ap.add_argument("--nonce", default="")
    args = ap.parse_args()
    final = solve(args.base, args.sessions, args.workers, args.out, args.nonce)
    if final:
        if args.nonce:
            print(f"NONCE={args.nonce} FINAL={final}")
        else:
            print(final)
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
