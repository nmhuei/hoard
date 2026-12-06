#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path


def main() -> None:
    run = Path(sys.argv[1])
    secret = (run / "run/signer_secret").read_text(errors="replace").strip()
    meta = json.loads((run / "config/uov_meta.json").read_text())
    log_path = run / "tmp/hook.log"
    log = log_path.read_text(errors="replace") if log_path.exists() else ""
    random_rows = []
    secret_writes = []
    for lineno, line in enumerate(log.splitlines(), 1):
        m = re.search(r'"CRYPTO" "randomBytes" "args" \[(\d+)\] "ret" Buffer\((\d+)\):([0-9a-f]+)', line)
        if m:
            random_rows.append({"line": lineno, "arg": int(m.group(1)), "len": int(m.group(2)), "hex": m.group(3)})
        if "signer_secret" in line and "writeFileSync" in line:
            secret_writes.append({"line": lineno, "text": line})
    matched_random = [r for r in random_rows if r["hex"] == secret]
    instance_random = [r for r in random_rows if r["hex"] == meta.get("instance_id")]
    size_counts = {}
    for r in random_rows:
        size_counts[str(r["arg"])] = size_counts.get(str(r["arg"]), 0) + 1
    summary = {
        "instance_id": meta.get("instance_id"),
        "signer_secret": secret,
        "random_returns_count": len(random_rows),
        "random_arg_counts": size_counts,
        "secret_equals_random_return": bool(matched_random),
        "secret_write_lines": secret_writes,
        "matching_secret_random_returns": matched_random,
        "matching_instance_random_returns": instance_random,
        "first_random_returns": random_rows[:8],
    }
    (run / "hook_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True))
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
