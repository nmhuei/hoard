#!/usr/bin/env python3
import json
import random
import string
from pathlib import Path

import whws_auth_frame_confusion as base


ATT = Path(__file__).resolve().parent
OUT = ATT / "whws_random_frame_fuzzer"
SEED = 0xC0D05
COUNT = 80


def rand_text(rng, max_len=256):
    alphabet = string.ascii_letters + string.digits + "_-./;%$'\"[]{}\\\x00"
    n = rng.choice([0, 1, 2, 3, 8, 16, 64, max_len])
    return "".join(rng.choice(alphabet) for _ in range(n))


def rand_value(rng, depth=0):
    if depth > 2:
        return rand_text(rng, 64)
    kind = rng.choice(["str", "int", "bool", "null", "arr", "obj"])
    if kind == "str":
        return rand_text(rng)
    if kind == "int":
        return rng.choice([-1, 0, 1, 2**31 - 1, 2**32, 999999999999])
    if kind == "bool":
        return rng.choice([True, False])
    if kind == "null":
        return None
    if kind == "arr":
        return [rand_value(rng, depth + 1) for _ in range(rng.randrange(0, 4))]
    return {rng.choice(["type", "token", "name", "username", "role", rand_text(rng, 16)]): rand_value(rng, depth + 1) for _ in range(rng.randrange(0, 5))}


def rand_frame(rng):
    if rng.random() < 0.12:
        return rng.choice(["", "null", "[]", "{}", "not json", '{"type"', "1234"])
    obj = {}
    for key in rng.sample(["type", "token", "name", "username", "role", "text", "exp"], rng.randrange(1, 7)):
        if key == "type":
            obj[key] = rng.choice(["auth", "process", "message", "admin", "whale", "member", rand_text(rng, 128)])
        elif key == "name":
            obj[key] = rng.choice([rand_text(rng, 256), "seed;printf RANDFUZZ>&4;.png", "../x.png"])
        elif key == "token":
            obj[key] = rng.choice(["", rand_text(rng, 512), "A" * 80 + "." + "0" * 80])
        else:
            obj[key] = rand_value(rng)
    s = json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
    if rng.random() < 0.10:
        # Duplicate a type key by raw string construction after JSON serialization.
        s = s[:-1] + ',"type":"process"}'
    return s


def main():
    rng = random.Random(SEED)
    base.reset_runtime()
    proc = None
    result = {"seed": SEED, "count": COUNT, "tests": []}
    try:
        proc = base.start_container()
        for i in range(COUNT):
            frames = [rand_frame(rng) for _ in range(rng.choice([1, 1, 2, 3]))]
            rec = base.ws_try(f"rand_{i:03d}", frames)
            rec["frames"] = frames
            result["tests"].append(rec)
            if any('"process","ok":true' in x for x in rec["recv"]):
                break
        result["process_ok"] = [t["label"] for t in result["tests"] if any('"process","ok":true' in x for x in t["recv"])]
        result["auth_ok"] = [t["label"] for t in result["tests"] if any('"auth","ok":true' in x for x in t["recv"])]
        result["interesting_errors"] = [
            {"label": t["label"], "recv": t["recv"], "frames": t["frames"]}
            for t in result["tests"]
            if t["returncode"] != 0 or any("ok\":true" in x for x in t["recv"])
        ]
    finally:
        base.run(["docker", "rm", "-f", base.NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "seed": SEED,
        "count_run": len(result["tests"]),
        "process_ok": result.get("process_ok", []),
        "auth_ok": result.get("auth_ok", []),
        "interesting_count": len(result.get("interesting_errors", [])),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
