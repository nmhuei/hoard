#!/usr/bin/env python3
import json
from pathlib import Path

import whws_auth_frame_confusion as base


ATT = Path(__file__).resolve().parent
OUT = ATT / "whws_message_handler_probe"


def main():
    base.reset_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc = base.start_container()
        reader = base.signer_token("reader", "member")
        reader_admin = base.signer_token("reader", "admin")
        whale_member = base.signer_token("whale", "member")
        auth_reader = '{"type":"auth","token":%s}' % json.dumps(reader)
        auth_reader_admin = '{"type":"auth","token":%s}' % json.dumps(reader_admin)
        auth_whale_member = '{"type":"auth","token":%s}' % json.dumps(whale_member)
        long_text = "M" * 20000
        cases = {
            "reader_text_plain": [
                auth_reader,
                json.dumps({"type": "message", "text": "hello-from-reader"}),
            ],
            "reader_message_field_plain": [
                auth_reader,
                json.dumps({"type": "message", "message": "hello-message-field"}),
            ],
            "reader_name_field_plain": [
                auth_reader,
                json.dumps({"type": "message", "name": "hello-name-field"}),
            ],
            "reader_spoof_fields": [
                auth_reader,
                json.dumps({"type": "message", "text": "spoof", "username": "whale", "role": "admin"}),
            ],
            "reader_format_string_text": [
                auth_reader,
                json.dumps({"type": "message", "text": "%p %p %n %s"}),
            ],
            "reader_shellish_text": [
                auth_reader,
                json.dumps({"type": "message", "text": "x;printf MSGOK>&4;.png"}),
            ],
            "reader_shellish_id_text": [
                auth_reader,
                json.dumps({"type": "message", "text": "x;id>&4;.png"}),
            ],
            "reader_long_text": [
                auth_reader,
                json.dumps({"type": "message", "text": long_text}),
            ],
            "reader_admin_spoof_fields": [
                auth_reader_admin,
                json.dumps({"type": "message", "text": "reader-admin-spoof", "username": "whale", "role": "admin"}),
            ],
            "whale_member_spoof_fields": [
                auth_whale_member,
                json.dumps({"type": "message", "text": "whale-member-spoof", "username": "whale", "role": "admin"}),
            ],
            "reader_message_then_process_noise": [
                auth_reader,
                json.dumps({"type": "message", "text": "before-process", "name": "seed;printf MSGOK>&4;.png"}),
                json.dumps({"type": "process", "name": "seed;printf MSGOK>&4;.png"}),
            ],
        }
        for label, frames in cases.items():
            rec = base.ws_try(label, frames)
            rec["inner_stderr_tail"] = (base.OUT / "inner.stderr").read_text(errors="replace")[-2000:] if (base.OUT / "inner.stderr").exists() else ""
            result["tests"].append(rec)
        result["auth_ok"] = [t["label"] for t in result["tests"] if any('"auth","ok":true' in x for x in t["recv"])]
        result["message_like"] = [t["label"] for t in result["tests"] if any('"message"' in x or "hello" in x or "spoof" in x for x in t["recv"])]
        result["process_ok"] = [t["label"] for t in result["tests"] if any('"process","ok":true' in x for x in t["recv"])]
        result["exec_output"] = [t["label"] for t in result["tests"] if any("uid=" in x or "gid=" in x for x in t["recv"])]
        result["crashish"] = [
            t["label"] for t in result["tests"]
            if t["returncode"] != 0 or "Segmentation" in t.get("inner_stderr_tail", "") or "AddressSanitizer" in t.get("inner_stderr_tail", "")
        ]
    finally:
        base.run(["docker", "rm", "-f", base.NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "test_count": len(result.get("tests", [])),
        "auth_ok": result.get("auth_ok", []),
        "message_like": result.get("message_like", []),
        "process_ok": result.get("process_ok", []),
        "exec_output": result.get("exec_output", []),
        "crashish": result.get("crashish", []),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
