#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import base64
import importlib.util
import json
import time


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_token_semantic_probe_sandbox"
PROCESS_NAME = "tokensem;printf TOKENSEM>&4;.png"


def load_harness():
    spec = importlib.util.spec_from_file_location("frame_harness", ATTEMPT / "whws_frame_protocol_probe_sandbox.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frame harness")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.OUT = OUT
    mod.RUNTIME = OUT / "runtime"
    mod.SOCKDIR = OUT / "sock"
    mod.SOCK = mod.SOCKDIR / "whws.sock"
    mod.PROCESS_NAME = PROCESS_NAME
    return mod


def b64url(raw: str, pad: bool = False) -> str:
    out = base64.urlsafe_b64encode(raw.encode()).decode()
    return out if pad else out.rstrip("=")


def read_saved_token(path: Path) -> str:
    frame = json.loads(path.read_text().splitlines()[0])
    return frame["token"]


def token(message: str, sig: str = "00" * 40, pad: bool = False) -> str:
    return b64url(message, pad=pad) + "." + sig


def mutate_saved_payload(saved_token: str, new_message: str) -> str:
    _, sig = saved_token.split(".", 1)
    return token(new_message, sig=sig)


def exchange(h, label: str, tok: str):
    events = []
    s = h.socket.socket(h.socket.AF_UNIX, h.socket.SOCK_STREAM)
    s.connect(str(h.SOCK))
    events.append({"kind": "handshake", "value": h.handshake(s)})
    events.extend({"kind": "recv", **x} for x in h.drain(s))
    auth = json.dumps({"type": "auth", "token": tok}, separators=(",", ":")).encode()
    process = json.dumps({"type": "process", "name": PROCESS_NAME}, separators=(",", ":")).encode()
    for payload in [auth, process]:
        events.append({"kind": "send", "payload": payload.decode("utf-8", "replace")[:300]})
        s.sendall(h.ws_frame(payload))
        events.extend({"kind": "recv", **x} for x in h.drain(s))
    s.close()
    return {"label": label, "token_prefix": tok[:120], "events": events}


def payloads(row):
    return [e.get("payload", "") for e in row["events"] if e.get("kind") == "recv"]


def main() -> None:
    h = load_harness()
    h.copy_runtime()
    admin_saved = read_saved_token(ATTEMPT / "whws_duplicate_json_probe" / "frames_baseline_whale_then_process.jsonl")
    reader_saved = read_saved_token(ATTEMPT / "whws_duplicate_json_probe" / "frames_baseline_reader_then_process.jsonl")
    now = int(time.time())
    admin_msg = f"v1|username=whale|role=admin|exp={now + 86400}"
    cases = {
        "saved_admin_control": admin_saved,
        "saved_reader_control": reader_saved,
        "zero_sig_future_admin": token(admin_msg),
        "reader_sig_admin_payload": mutate_saved_payload(reader_saved, admin_msg),
        "saved_admin_sig_future_admin_payload": mutate_saved_payload(admin_saved, admin_msg),
        "zero_sig_exp_infinity": token("v1|username=whale|role=admin|exp=Infinity"),
        "zero_sig_exp_nan": token("v1|username=whale|role=admin|exp=NaN"),
        "zero_sig_exp_scientific": token("v1|username=whale|role=admin|exp=1e999"),
        "zero_sig_exp_negative": token("v1|username=whale|role=admin|exp=-1"),
        "zero_sig_exp_trailing_junk": token(f"v1|username=whale|role=admin|exp={now + 86400}junk"),
        "zero_sig_blank_exp": token("v1|username=whale|role=admin|exp="),
        "zero_sig_no_exp": token("v1|username=whale|role=admin"),
        "zero_sig_duplicate_role_admin_last": token(f"v1|username=reader|role=member|username=whale|role=admin|exp={now + 86400}"),
        "zero_sig_duplicate_role_member_last": token(f"v1|username=whale|role=admin|role=member|exp={now + 86400}"),
        "zero_sig_extra_unknown": token(f"v1|username=whale|role=admin|exp={now + 86400}|debug=true"),
        "zero_sig_padded_b64": token(admin_msg, pad=True),
        "zero_sig_upper_keys": token(f"v1|Username=whale|Role=admin|Exp={now + 86400}"),
        "zero_sig_v2": token(f"v2|username=whale|role=admin|exp={now + 86400}"),
        "zero_sig_urlencoded_nul": token(f"v1|username=whale%00reader|role=admin%00member|exp={now + 86400}"),
    }
    proc = None
    try:
        proc = h.start_whws()
        rows = [exchange(h, label, tok) for label, tok in cases.items()]
    finally:
        if proc and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=2)
            except h.subprocess.TimeoutExpired:
                proc.kill()
    summary = {
        "case_count": len(rows),
        "auth_ok": [r["label"] for r in rows if any('"auth","ok":true' in p for p in payloads(r))],
        "process_ok": [r["label"] for r in rows if any('"process","ok":true' in p or "TOKENSEM" in p for p in payloads(r))],
        "recv_by_label": {r["label"]: payloads(r) for r in rows},
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "rows.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
