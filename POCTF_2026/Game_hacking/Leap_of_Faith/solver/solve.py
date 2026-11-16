#!/usr/bin/env python3
"""Request the Leap of Faith marker using the game's signed tick protocol."""

from __future__ import annotations

import hashlib
import hmac
import time
from pathlib import Path

import requests


CHALLENGE_ID = 47
BASE_URL = "https://pointeroverflowctf.com"
CHALLENGE_DIR = Path(__file__).resolve().parents[1] / "challenge"
TICK_INTERVAL = 2.5
TICK_COUNT = 4


def read_credential(name: str) -> str:
    value = (CHALLENGE_DIR / name).read_text(encoding="utf-8").strip()
    if not value:
        raise RuntimeError(f"{name} is empty")
    return value


def main() -> None:
    game_token = read_credential("game.token")
    team_key = read_credential("team.key")
    headers = {
        "X-POCTF-GAME-TOKEN": game_token,
        "X-POCTF-TEAM-KEY": team_key,
    }

    with requests.Session() as session:
        response = session.get(
            f"{BASE_URL}/api/challenges/{CHALLENGE_ID}/instance",
            headers=headers,
            timeout=20,
        )
        response.raise_for_status()
        instance = response.json()
        nonce = str(instance.get("nonce", "")).strip()
        if not nonce:
            raise RuntimeError(f"Instance response omitted nonce: {instance}")

        tick_headers = {
            **headers,
            "X-POCTF-CHALLENGE-NONCE": nonce,
            "Content-Type": "application/json",
        }
        key_bytes = team_key.encode("utf-8")
        for seq in range(1, TICK_COUNT + 1):
            message = f"tick:{CHALLENGE_ID}:{nonce}:{seq}".encode("utf-8")
            signature = hmac.new(key_bytes, message, hashlib.sha256).hexdigest()
            tick = session.post(
                f"{BASE_URL}/api/challenges/{CHALLENGE_ID}/tick",
                headers=tick_headers,
                json={"seq": seq, "hmac": signature},
                timeout=20,
            )
            tick.raise_for_status()
            if seq < TICK_COUNT:
                time.sleep(TICK_INTERVAL)

        result = session.post(
            f"{BASE_URL}/api/challenges/{CHALLENGE_ID}/complete",
            headers=tick_headers,
            json={},
            timeout=20,
        )
        result.raise_for_status()
        data = result.json()
        marker = data.get("marker")
        if not marker:
            raise RuntimeError(f"Completion response omitted marker: {data}")
        print(marker)


if __name__ == "__main__":
    main()
