#!/usr/bin/env python3
import importlib.util
import json
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_process_path_fuzz"


def load_direct():
    spec = importlib.util.spec_from_file_location("direct_inner", ATTEMPT / "direct_inner_whws_probe.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def recv_values(seq):
    return [e.get("value") for e in seq.get("events", []) if e.get("kind") == "recv"]


def main():
    mod = load_direct()
    # This harness has hardcoded container paths by design; keep its default OUT.
    mod.copy_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc, _, _ = mod.start_container()
        admin = mod.signer_token("whale", "admin")
        token = json.loads(admin["body"])["token"]
        long_prefix = "L" * 520
        names = {
            "short_slash": "a/b.png",
            "short_traversal": "../whale/seed;printf PATHFUZZ>&4;.png",
            "leading_slash": "/tmp/x.png",
            "long_slash": long_prefix + "/b.png",
            "long_traversal": long_prefix + "/../../whale/seed;printf PATHFUZZ>&4;.png",
            "encoded_slash_literal": "a%2fb.png",
            "backslash": "a\\b.png",
            "dotdot_no_slash": "..;printf DOTDOT>&4;.png",
        }
        before = mod.tree()
        for label, name in names.items():
            seq = mod.ws_sequence(label, [
                {"type": "auth", "token": token},
                {"type": "process", "name": name},
            ])
            result["tests"].append({"label": label, "name": name, "recv": recv_values(seq), "events": seq.get("events", [])})
        after = mod.tree()
        result["before_tree"] = before
        result["after_tree"] = after
        result["new_entries"] = sorted(set(after) - set(before))
        result["inner_stderr"] = (mod.OUT / "inner.stderr").read_text(errors="replace") if (mod.OUT / "inner.stderr").exists() else ""
    finally:
        mod.run(["docker", "rm", "-f", mod.NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({
        "responses": {t["label"]: t["recv"] for t in result["tests"]},
        "new_entries": result["new_entries"],
        "inner_stderr_tail": result.get("inner_stderr", "")[-1000:],
    }, indent=2))


if __name__ == "__main__":
    main()
