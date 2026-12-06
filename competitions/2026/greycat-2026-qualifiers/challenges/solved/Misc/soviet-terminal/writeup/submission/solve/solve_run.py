#!/usr/bin/env python3
"""Continuous solver: hardcode grey{...} framing, oracle inner positions 5..23.
One position per submission, infinite retries (server is flaky), log progress."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solve_menu as M

LEN = 25
INNER_CS = "_etaoinshrdlcumwfgypbvkjxqz0123456789"   # no braces; freq-ordered
PROG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PROGRESS.txt")

def log(msg):
    line = "[%s] %s" % (time.strftime("%H:%M:%S"), msg)
    print(line, flush=True)
    with open(PROG, "a") as f:
        f.write(line + "\n")

def solve_pos(p, max_attempts=400):
    body = M.build_code(p, p + 1, charset=INNER_CS)
    assert len(body.encode()) <= 600, len(body.encode())
    for att in range(max_attempts):
        try:
            kind, payload, raw = M.submit_body(body, read_result=6.0)
        except Exception as e:
            kind, payload = ("CONN", type(e).__name__)
        if kind == "MSG" and payload and payload != "?":
            return payload, att
        if kind == "MSG" and payload == "?":
            return "?", att   # char not in charset -> expand later
        if att % 15 == 14:
            log("  pos %d still trying (att %d, last=%s)" % (p, att, kind))
        time.sleep(0.3)
    return None, max_attempts

def main():
    flag = list("grey{" + "." * 19 + "}")   # positions 0-4 and 24 known
    log("start; flag template = %s" % "".join(flag))
    for p in range(5, 24):
        ch, att = solve_pos(p)
        if ch is None:
            log("FAILED pos %d after retries" % p); continue
        flag[p] = ch
        log("pos %2d = %r (att %d)   sofar: %s" % (p, ch, att, "".join(flag)))
    log("DONE: %s" % "".join(flag))

if __name__ == "__main__":
    main()
