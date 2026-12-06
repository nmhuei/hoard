#!/usr/bin/env python3
import base64
import hashlib
import http.cookiejar
import json
import re
import socket
import ssl
import sys
import time
from pathlib import Path
from urllib.parse import urljoin
from urllib.error import HTTPError, URLError
from urllib.request import HTTPCookieProcessor, Request, build_opener


BASE = "https://nhnc-whale.whale-tw.com/"
HERE = Path(__file__).resolve().parent
COOKIE = HERE / "instancer.cookies"
STATE = HERE / "instance_state.json"
EXPLOIT = HERE / "exploit.js"
OUT = HERE / "remote_run.out"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
)


def log(message: str):
    print(message, flush=True)


def leading_zero_bits(data: bytes, bits: int) -> bool:
    full, rest = divmod(bits, 8)
    if any(data[i] != 0 for i in range(full)):
        return False
    if rest == 0:
        return True
    return data[full] >> (8 - rest) == 0


def solve_pow(token: str, difficulty: int):
    nonce = 0
    started = time.time()
    while True:
        digest = hashlib.sha256(f"{token}:{nonce}".encode()).digest()
        if leading_zero_bits(digest, difficulty):
            return {"token": token, "nonce": str(nonce), "seconds": time.time() - started}
        nonce += 1


def api(opener, method: str, path: str, json_body=None, timeout=90):
    url = urljoin(BASE, path)
    headers = {"accept": "application/json", "user-agent": UA}
    body = None
    if json_body is not None:
        body = json.dumps(json_body).encode()
        headers["content-type"] = "application/json"
    req = Request(url, data=body, headers=headers, method=method)
    try:
        with opener.open(req, timeout=timeout) as r:
            raw = r.read()
            status = r.status
    except HTTPError as exc:
        raw = exc.read()
        try:
            data = json.loads(raw.decode())
        except Exception:
            data = {"raw": raw[:1000].decode(errors="replace")}
        raise RuntimeError(f"{method} {path} -> HTTP {exc.code}: {data}") from exc
    except URLError as exc:
        raise RuntimeError(f"{method} {path} failed: {exc}") from exc
    try:
        data = json.loads(raw.decode())
    except Exception:
        data = {"raw": raw[:1000].decode(errors="replace")}
    if status >= 400:
        raise RuntimeError(f"{method} {path} -> HTTP {status}: {data}")
    return data


def opener():
    jar = http.cookiejar.MozillaCookieJar(str(COOKIE))
    if COOKIE.exists():
        jar.load(ignore_discard=True, ignore_expires=True)
    return build_opener(HTTPCookieProcessor(jar)), jar


def challenge_id(challenges):
    for challenge in challenges:
        name = (challenge.get("name") or challenge.get("id") or "").lower()
        if "web3" in name:
            return challenge["id"]
    raise RuntimeError(f"web3 challenge not found in {challenges!r}")


def start_instance():
    op, jar = opener()
    health = api(op, "GET", "/api/health")
    challenges = api(op, "GET", "/api/challenges")["challenges"]
    cid = challenge_id(challenges)
    log(f"health={health} challenge_id={cid}")
    instances = api(op, "GET", "/api/instances")["instances"]
    log(f"instances_before={json.dumps(instances)}")
    for inst in instances:
        if inst.get("challenge_id") == cid or "web3" in (inst.get("challenge_name") or "").lower():
            state = {"base": BASE, "challenge_id": cid, "instances": [inst], "reused": True, "health": health}
            STATE.write_text(json.dumps(state, indent=2) + "\n")
            jar.save(ignore_discard=True, ignore_expires=True)
            return state
    pow_chal = api(op, "POST", "/api/pow", json_body={"challenge": cid})
    log(f"pow_challenge difficulty={pow_chal['difficulty_bits']}")
    pow_sol = solve_pow(pow_chal["token"], int(pow_chal["difficulty_bits"]))
    log(f"pow_solution nonce={pow_sol['nonce']} seconds={pow_sol['seconds']:.3f}")
    created = None
    create_error = None
    try:
        created = api(op, "POST", "/api/instances", json_body={
            "challenge": cid,
            "pow": {"token": pow_sol["token"], "nonce": pow_sol["nonce"]},
        }, timeout=180)
        log(f"created={json.dumps(created)}")
    except Exception as exc:
        create_error = str(exc)
        log(f"create_error={create_error}")
    jar.save(ignore_discard=True, ignore_expires=True)
    instances = []
    deadline = time.time() + (180 if create_error else 20)
    while time.time() < deadline:
        time.sleep(10)
        instances = api(op, "GET", "/api/instances")["instances"]
        log(f"instances_poll={json.dumps(instances)}")
        if any((inst.get("challenge_id") == cid or "web3" in (inst.get("challenge_name") or "").lower())
               for inst in instances):
            break
    state = {
        "base": BASE,
        "challenge_id": cid,
        "created": created,
        "create_error": create_error,
        "pow": pow_sol,
        "instances": instances,
        "reused": False,
        "health": health,
    }
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    return state


def first_tcp_connection(state):
    for inst in state["instances"]:
        for conn in inst.get("connections") or []:
            proto = (conn.get("protocol") or "").lower()
            value = conn.get("value") or ""
            if proto in ("tcp", "nc") or value.startswith("nc "):
                host = conn.get("host")
                port = conn.get("port")
                if host and port:
                    return host, int(port)
                m = re.search(r"nc\s+([^\s]+)\s+(\d+)", value)
                if m:
                    return m.group(1), int(m.group(2))
            if conn.get("host") and conn.get("port") and conn.get("target") == 5000:
                return conn["host"], int(conn["port"])
    raise RuntimeError(f"no tcp connection found in {state['instances']!r}")


def run_payload(host: str, port: int, nonce: str):
    payload = EXPLOIT.read_bytes()
    line = base64.b64encode(payload) + b"\n"
    chunks = []
    with socket.create_connection((host, port), timeout=30) as sock:
        sock.settimeout(90)
        try:
            chunks.append(sock.recv(4096))
        except socket.timeout:
            pass
        sock.sendall(line)
        while True:
            try:
                chunk = sock.recv(4096)
            except socket.timeout:
                break
            if not chunk:
                break
            chunks.append(chunk)
    text = b"".join(chunks).decode(errors="replace")
    text += f"\nNONCE_ECHO={nonce}\n"
    OUT.write_text(text)
    return text


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else f"VERIFY-WEB3JS-{int(time.time())}"
    state = start_instance()
    host, port = first_tcp_connection(state)
    log(f"running_payload host={host} port={port} nonce={nonce}")
    text = run_payload(host, port, nonce)
    print(text, end="" if text.endswith("\n") else "\n")
    m = re.search(r"NHNC\{[^}\r\n]+\}", text)
    if m:
        print(f"CANDIDATE_FLAG={m.group(0)}")
    else:
        print("CANDIDATE_FLAG=")


if __name__ == "__main__":
    main()
