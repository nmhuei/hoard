#!/usr/bin/env python3
"""Reproduce the MiniGrid policy trajectory without PyTorch/gymnasium installs.

Run from this folder:
    python3 policy_replay_np.py --model-dir ../challenge/dist/model
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "vendor" / "minigrid_replay_vendor"))

from minigrid.envs.lockedroom import LockedRoomEnv
from minigrid.wrappers import ImgObsWrapper, RGBImgPartialObsWrapper

import np_dream_tools as dream


POLICY_ACTIONS_2026 = "222215222212312212022225211202222220521122252112022222222222205222022"


def relu(x: np.ndarray) -> np.ndarray:
    return np.maximum(x, 0.0)


def policy_embed(policy_sd: dict, obs: np.ndarray) -> np.ndarray:
    tiles = obs.astype(np.float32).reshape(7, 8, 7, 8, 3).transpose(0, 2, 1, 3, 4)
    patches = tiles.reshape(49, 192) / 255.0
    x = relu(patches @ policy_sd["tile_encoder.0.weight"].T + policy_sd["tile_encoder.0.bias"])
    x = relu(x @ policy_sd["tile_encoder.2.weight"].T + policy_sd["tile_encoder.2.bias"])
    x = relu(x.reshape(-1) @ policy_sd["encoder.0.weight"].T + policy_sd["encoder.0.bias"])
    return relu(x @ policy_sd["encoder.2.weight"].T + policy_sd["encoder.2.bias"])


def gru_step(policy_sd: dict, h: np.ndarray, x: np.ndarray) -> np.ndarray:
    gi = x @ policy_sd["memory.weight_ih_l0"].T + policy_sd["memory.bias_ih_l0"]
    gh = h @ policy_sd["memory.weight_hh_l0"].T + policy_sd["memory.bias_hh_l0"]
    ir, iz, inn = np.split(gi, 3)
    hr, hz, hn = np.split(gh, 3)
    r = 1.0 / (1.0 + np.exp(-(ir + hr)))
    z = 1.0 / (1.0 + np.exp(-(iz + hz)))
    n = np.tanh(inn + r * hn)
    return ((1.0 - z) * n + z * h).astype(np.float32)


def policy_heads(policy_sd: dict, h: np.ndarray) -> tuple[np.ndarray, float, np.ndarray]:
    logits = h @ policy_sd["policy.weight"].T + policy_sd["policy.bias"]
    value = float((h @ policy_sd["value.weight"].T + policy_sd["value.bias"])[0])
    aux = h @ policy_sd["auxiliary.weight"].T + policy_sd["auxiliary.bias"]
    return logits, value, aux


def replay(model: dict, seed: int, actions: list[int] | None = None, skip_pickup_at: int | None = None):
    policy_sd = model["policy"]["state_dict"]
    env = ImgObsWrapper(RGBImgPartialObsWrapper(LockedRoomEnv(), tile_size=8))
    obs, _ = env.reset(seed=seed)
    h = np.zeros(192, dtype=np.float32)
    prev = np.zeros(7, dtype=np.float32)
    rows = []
    for step in range(190):
        h = gru_step(policy_sd, h, np.concatenate([policy_embed(policy_sd, obs), prev]).astype(np.float32))
        logits, value, aux = policy_heads(policy_sd, h)
        policy_action = int(np.argmax(logits))
        base = env.unwrapped
        front = base.grid.get(*base.front_pos)
        rows.append(
            {
                "t": step,
                "policy_action": policy_action,
                "pos": tuple(int(x) for x in base.agent_pos),
                "dir": int(base.agent_dir),
                "front": (getattr(front, "type", None), getattr(front, "color", None), getattr(front, "is_locked", None)),
                "value": value,
                "aux": aux.copy(),
                "hidden": h.copy(),
            }
        )
        action = policy_action if actions is None else actions[step] if step < len(actions) else 2
        if skip_pickup_at is not None and step == skip_pickup_at:
            action = 6
        obs, _reward, term, trunc, _info = env.step(action)
        prev = np.zeros(7, dtype=np.float32)
        prev[action] = 1.0
        if term or trunc:
            break
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-dir", type=Path, default=Path("../challenge/dist/model"))
    args = ap.parse_args()
    model = dream.load_model(args.model_dir)

    rows = replay(model, 2026)
    actions = "".join(str(r["policy_action"]) for r in rows)
    print("seed 2026 actions:", actions)
    print("matches handoff constant:", actions == POLICY_ACTIONS_2026)

    replay_actions = [int(c) for c in POLICY_ACTIONS_2026]
    cases = {
        "normal_t62": rows[62],
        "normal_t63": rows[63],
        "normal_t68": rows[68],
        "nokey_t62": replay(model, 2026, replay_actions, skip_pickup_at=12)[62],
        "nokey_t63": replay(model, 2026, replay_actions, skip_pickup_at=12)[63],
    }
    for name, row in cases.items():
        aux = ", ".join(f"{float(x):.9f}" for x in row["aux"])
        print(f"{name}: action={row['policy_action']} pos={row['pos']} dir={row['dir']} front={row['front']} value={row['value']:.6f} aux=[{aux}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
