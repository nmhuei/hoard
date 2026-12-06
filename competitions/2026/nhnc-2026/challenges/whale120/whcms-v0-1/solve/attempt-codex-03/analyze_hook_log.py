#!/usr/bin/env python3
import json
import re
from pathlib import Path


RUN = Path("solve/attempt-codex-03/hooked_init_trace/run")
LOG = RUN / "tmp/hook.log"
OUT = Path("solve/attempt-codex-03/hooked_init_trace/hook_compact_analysis.json")


def main() -> None:
    secret = (RUN / "run/signer_secret").read_text(errors="replace").strip()
    instance_id = json.loads((RUN / "config/uov_meta.json").read_text())["instance_id"]
    random_rows = []
    writes = []
    for lineno, line in enumerate(LOG.read_text(errors="replace").splitlines(), 1):
        m = re.search(r'"CRYPTO" "randomBytes" "args" \[(\d+)\] "ret" Buffer\((\d+)\):([0-9a-f]+)', line)
        if m:
            random_rows.append({"line": lineno, "arg": int(m.group(1)), "len": int(m.group(2)), "hex": m.group(3)})
        if '"FS" "writeFileSync"' in line and any(x in line for x in ["signer_secret", "uov_meta", "uov_public", "uov_private", "admin-note"]):
            writes.append({"line": lineno, "preview": line[:600]})
    arg_counts = {}
    for r in random_rows:
        arg_counts[str(r["arg"])] = arg_counts.get(str(r["arg"]), 0) + 1
    result = {
        "secret": secret,
        "instance_id": instance_id,
        "random_arg_counts": arg_counts,
        "secret_random_matches": [r for r in random_rows if r["hex"] == secret],
        "instance_random_matches": [r for r in random_rows if r["hex"] == instance_id],
        "interesting_writes": writes,
        "last_randoms_before_secret_write": [],
    }
    secret_line = next((w["line"] for w in writes if "signer_secret" in w["preview"]), None)
    if secret_line:
        result["last_randoms_before_secret_write"] = [r for r in random_rows if r["line"] < secret_line][-10:]
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
