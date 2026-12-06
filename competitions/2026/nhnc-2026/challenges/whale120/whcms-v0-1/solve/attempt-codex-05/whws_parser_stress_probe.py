#!/usr/bin/env python3
import json
from pathlib import Path

import whws_auth_frame_confusion as base


ATT = Path(__file__).resolve().parent
OUT = ATT / "whws_parser_stress_probe"


def main():
    # Reuse the direct-inner harness; its container/socket logs land under whws_auth_frame_confusion,
    # while this probe's aggregate results are stored in OUT.
    base.reset_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc = base.start_container()
        long_name = "A" * 60000
        long_type = "T" * 20000
        long_token = "Z" * 20000
        cases = {
            "huge_unauth_process_name": [json.dumps({"type": "process", "name": long_name})],
            "huge_type_string": [json.dumps({"type": long_type, "name": "x"})],
            "huge_auth_token": [json.dumps({"type": "auth", "token": long_token})],
            "deep_process_object_name": [json.dumps({"type": "process", "name": {"a": {"b": {"c": "x"}}}})],
            "array_message_text": [json.dumps({"type": "message", "text": ["x", "y"], "username": "whale", "role": "admin"})],
            "format_string_message": [json.dumps({"type": "message", "text": "%p %p %n %s", "username": "whale", "role": "admin"})],
            "two_json_objects_one_frame": ['{"type":"auth","token":""}{"type":"process","name":"x"}'],
            "json_number": ["12345"],
            "json_string": ['"process"'],
            "json_null": ["null"],
        }
        for label, frames in cases.items():
            rec = base.ws_try(label, frames)
            # If the server crashed, subsequent docker exec may fail; capture that as interesting.
            rec["inner_stderr_tail"] = (base.OUT / "inner.stderr").read_text(errors="replace")[-2000:] if (base.OUT / "inner.stderr").exists() else ""
            result["tests"].append(rec)
        result["process_ok"] = [t["label"] for t in result["tests"] if any('"process","ok":true' in x for x in t["recv"])]
        result["crashish"] = [
            t["label"] for t in result["tests"]
            if t["returncode"] != 0 or "AddressSanitizer" in t.get("inner_stderr_tail", "") or "Segmentation" in t.get("inner_stderr_tail", "")
        ]
    finally:
        base.run(["docker", "rm", "-f", base.NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {"process_ok": result.get("process_ok", []), "crashish": result.get("crashish", []), "test_count": len(result.get("tests", []))}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
