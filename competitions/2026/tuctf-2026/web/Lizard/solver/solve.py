import asyncio
import json
import os
import re
import sys
import time
from urllib.parse import urlparse
import websockets


def resolve_ws_url():
    base = (
        os.environ.get("CTF_TARGET_URL")
        or os.environ.get("TARGET_URL")
        or ""
    ).strip()
    if not base:
        host = os.environ.get("CTF_HOST", "").strip()
        port = os.environ.get("CTF_PORT", "").strip()
        if host:
            scheme = "https" if port == "443" else "http"
            base = f"{scheme}://{host}:{port}" if port else f"{scheme}://{host}"
        else:
            base = "https://lizard.tuctf.com"
    parsed = urlparse(base)
    if parsed.scheme in ("ws", "wss"):
        ws_scheme = parsed.scheme
    elif parsed.scheme == "https":
        ws_scheme = "wss"
    else:
        ws_scheme = "ws"
    netloc = parsed.netloc or parsed.path
    path = parsed.path if parsed.netloc else ""
    base_path = path.rstrip("/")
    if not base_path.endswith("/ws"):
        base_path = f"{base_path}/ws"
    return f"{ws_scheme}://{netloc}{base_path}"


async def play_to_win(ws_uri, timeout_s=170.0):
    async with websockets.connect(ws_uri) as ws:
        await ws.recv()
        rtts = []
        for _ in range(5):
            t0 = time.monotonic()
            await ws.send(json.dumps({"type": "stopGame"}))
            while True:
                msg = json.loads(await ws.recv())
                if msg.get("type") == "gameStopped":
                    rtts.append(time.monotonic() - t0)
                    break
        med_rtt = sorted(rtts)[len(rtts) // 2]
        delay_ticks = max(0.0, min(40.0, med_rtt / 0.016))

        await ws.send(json.dumps({"type": "startGame"}))
        while True:
            msg = json.loads(await ws.recv())
            if msg.get("type") == "gameStarted":
                break

        sent = {}
        already_inactive = set()
        t_start = time.monotonic()

        while time.monotonic() - t_start < timeout_s:
            msg = json.loads(await ws.recv())
            mtype = msg.get("type")
            st = msg.get("state") or {}
            if mtype == "gameUpdate":
                for liz in st.get("lizards") or []:
                    lid = liz["id"]
                    if not liz.get("active"):
                        already_inactive.add(lid)
                        continue
                    if lid not in sent:
                        pred = liz["position"] + liz["speed"] * delay_ticks
                        if pred >= 1.0:
                            sent[lid] = (liz["position"], liz["speed"])
                            await ws.send(
                                json.dumps(
                                    {
                                        "type": "keyPress",
                                        "lane": liz["lane"],
                                        "time": int(time.time() * 1000),
                                    }
                                )
                            )
            elif mtype in ("hit", "miss", "win"):
                lizs = st.get("lizards") or []
                newly = [
                    l
                    for l in lizs
                    if not l.get("active") and l["id"] not in already_inactive
                ]
                for l in newly:
                    already_inactive.add(l["id"])
                if newly and newly[-1]["id"] in sent:
                    l = newly[-1]
                    spd = l.get("speed") or 0.0
                    if spd > 0.0:
                        err_ticks = (l["position"] - 1.0) / spd
                        delay_ticks = max(0.0, min(40.0, delay_ticks + 0.3 * err_ticks))
                if mtype == "win":
                    flag = msg.get("flag")
                    if not flag:
                        text = msg.get("message") or ""
                        match = re.search(r"[A-Za-z0-9_]+\{[^}]+\}", text)
                        if match:
                            flag = match.group(0)
                    return flag, st.get("score")
    return None, None


def main():
    _ = os.environ.get("CTF_CHALLENGE_DIR", "")
    ws_uri = resolve_ws_url()
    flag, score = asyncio.run(play_to_win(ws_uri))
    if not flag:
        sys.stderr.write("Failed to obtain flag\n")
        sys.exit(1)
    print(f"Score: {score}")
    print(flag)


if __name__ == "__main__":
    main()
