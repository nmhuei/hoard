#!/usr/bin/env python3
import base64
import importlib.util
import json
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_token_nul_semantics"


def load_direct():
    spec = importlib.util.spec_from_file_location("direct_inner", ATTEMPT / "direct_inner_whws_probe.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def split_token(tok):
    left, sig = tok.split(".", 1)
    padded = left + "=" * ((4 - len(left) % 4) % 4)
    return base64.urlsafe_b64decode(padded.encode()), sig


def recv_values(seq):
    return [e.get("value") for e in seq.get("events", []) if e.get("kind") == "recv"]


def main():
    mod = load_direct()
    mod.copy_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc, _, _ = mod.start_container()
        signer_responses = {
            "reader_member": mod.signer_token("reader", "member"),
            "whale_admin": mod.signer_token("whale", "admin"),
            "whale_nul_reader_admin": mod.signer_token("whale\u0000reader", "admin"),
            "whale_admin_nul_member": mod.signer_token("whale", "admin\u0000member"),
        }
        result["signer"] = {
            k: {"status": v.get("status"), "body_prefix": v.get("body", "")[:200]}
            for k, v in signer_responses.items()
        }
        valid_member = json.loads(signer_responses["reader_member"]["body"])["token"]
        valid_admin = json.loads(signer_responses["whale_admin"]["body"])["token"]
        member_payload, member_sig = split_token(valid_member)
        admin_payload, admin_sig = split_token(valid_admin)
        variants = {
            "valid_member": valid_member,
            "valid_admin": valid_admin,
            "member_sig_nul_admin_tail": b64url(member_payload + b"\x00|username=whale|role=admin|exp=4102444800") + "." + member_sig,
            "admin_sig_nul_junk_tail": b64url(admin_payload + b"\x00JUNK") + "." + admin_sig,
            "admin_sig_visible_extra_tail": b64url(admin_payload + b"|x=y") + "." + admin_sig,
        }
        for key, label in [
            ("whale_nul_reader_admin", "signed_username_whale_nul_reader"),
            ("whale_admin_nul_member", "signed_role_admin_nul_member"),
        ]:
            body = signer_responses[key].get("body", "")
            if signer_responses[key].get("status") == 200 and body.startswith("{"):
                parsed = json.loads(body)
                if "token" in parsed:
                    variants[label] = parsed["token"]
        for label, token in variants.items():
            seq = mod.ws_sequence(label, [
                {"type": "auth", "token": token},
                {"type": "process", "name": "seed;printf NULSEM>&4;.png"},
            ])
            result["tests"].append({"label": label, "recv": recv_values(seq), "events": seq.get("events", [])})
        result["accepted"] = [t["label"] for t in result["tests"] if any('"auth","ok":true' in x for x in t["recv"])]
        result["process_ok"] = [t["label"] for t in result["tests"] if any('"process","ok":true' in x for x in t["recv"])]
        result["inner_stderr"] = (mod.OUT / "inner.stderr").read_text(errors="replace") if (mod.OUT / "inner.stderr").exists() else ""
    finally:
        mod.run(["docker", "rm", "-f", mod.NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({
        "accepted": result["accepted"],
        "process_ok": result["process_ok"],
        "recv_by_label": {t["label"]: t["recv"] for t in result["tests"]},
        "inner_stderr_tail": result.get("inner_stderr", "")[-1000:],
    }, indent=2))


if __name__ == "__main__":
    main()
