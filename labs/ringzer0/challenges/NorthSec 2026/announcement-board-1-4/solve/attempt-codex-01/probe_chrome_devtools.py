#!/usr/bin/env python3
import json
import socket
import urllib.request

PORTS = [9222, 9223, 9224, 9229, 9333, 9515]


def tcp_open(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.25)
        return s.connect_ex(("127.0.0.1", port)) == 0


def fetch(url: str):
    try:
        with urllib.request.urlopen(url, timeout=1.5) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, repr(e)


for port in PORTS:
    print(f"PORT {port} open={tcp_open(port)}")
    if not tcp_open(port):
        continue
    for path in ["/json/version", "/json/list"]:
        status, body = fetch(f"http://127.0.0.1:{port}{path}")
        print(f"FETCH {port}{path} status={status}")
        print(body[:2000])
        if path == "/json/list" and status == 200:
            try:
                tabs = json.loads(body)
                for tab in tabs:
                    print("TAB", tab.get("title"), tab.get("url"), tab.get("webSocketDebuggerUrl"))
            except Exception as e:
                print("JSON parse error", repr(e))
