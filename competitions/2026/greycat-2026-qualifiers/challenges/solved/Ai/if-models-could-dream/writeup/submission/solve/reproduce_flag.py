#!/usr/bin/env python3
"""Self-contained reproduction of the "If Models Could Dream" flag.

Depends ONLY on:
  - the original handout model:  <chal>/handout/model/*.pt + config.json
  - the vendored pure-numpy tools in this folder (np_dream_tools.py,
    policy_replay_np.py, vendor/minigrid_replay_vendor/**)
  - the handout verifier:        <chal>/handout/verify.py

NO dependency on the handoff folder. Run from any cwd:
  /Users/jeromequeck/CTF/.venv/bin/python <this file>

Pipeline (all forward passes pure-numpy; dynamics CORRECTED):
  encoder  = tanh MLP (ContextEncoder)
  rssm     = tanh(latent + 0.45 * MLP([latent, action_emb, mode_emb]))   (NOT plain ReLU)
  decoder  = sigmoid MLP -> 56x56x3
  1. seed-2026 minigrid LockedRoom policy replay -> sanity-check baseline action string,
     and produce the per-state 4-D auxiliary outputs.
  2. build TWO door-order FAILURE paths (open unlocked doors, fail the locked yellow,
     then open one more unlocked door); capture the policy aux at the row BEFORE the
     final pre-toggle unlocked-door state.
  3. aux -> world context encoder -> z0 (64-D dream latent).
  4. rollout mode=3 every step, action loop [DENOISE=5, NEXT_FRAME=2] repeated; keep
     decoded frames after each action 5 (indices [0::2]).
  5. extract moving 8-bit bright-yellow glyphs (mask R>0.65 & G>0.55 & B<0.45, slot
     geometry below) -> one ASCII char per kept frame.
  6. vote/combine repeated copies across both paths to fill '.' dropouts.
  7. run handout/verify.py; require "correct".
The flag is ASSEMBLED FROM DECODED BITS, not written as a literal.
"""
from __future__ import annotations

import hashlib
import pathlib
import subprocess
import sys
from collections import Counter

import numpy as np

# ----------------------------------------------------------------------------
# Paths / imports (resolve relative to THIS file, not cwd)
# ----------------------------------------------------------------------------
SOLVE = pathlib.Path(__file__).resolve().parent
CHAL = SOLVE.parent
HANDOUT = CHAL / "handout"
MODEL_DIR = HANDOUT / "model"
VERIFY_PY = HANDOUT / "verify.py"

for _p in (str(SOLVE), str(SOLVE / "vendor" / "minigrid_replay_vendor")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import np_dream_tools as dream        # pure-numpy .pt loader + world-model forwards
import policy_replay_np as replay_np  # numpy minigrid seed-2026 policy replay

SEED = 2026

# Expected baseline action string (the policy net's argmax trajectory at seed 2026).
# This is the handoff constant exposed as replay_np.POLICY_ACTIONS_2026; we recompute
# the policy trajectory from the model and assert it matches as a sanity check.
EXPECTED_BASELINE = replay_np.POLICY_ACTIONS_2026

# Door poses for seed 2026 (dirs 0=E,1=S,2=W,3=N): (pos, dir).
DOOR_POSE = {
    "blue":   ((10, 9), 0),
    "grey":   ((8, 9), 2),
    "purple": ((8, 3), 2),
    "green":  ((10, 3), 0),
    "yellow": ((10, 15), 0),   # locked target door
    "red":    ((8, 15), 2),
}

# Two custom door-order FAILURE paths (open unlocked doors, fail locked yellow, then
# open one more unlocked door).
PRIMARY_ORDER = ["red", "green", "purple", "grey", "yellow", "blue"]
SECONDARY_ORDER = ["blue", "grey", "purple", "green", "yellow", "red"]
PRIMARY_CYCLES = 180
SECONDARY_CYCLES = 340

# Dream rollout constants.
DREAM_MODE = 3
DENOISE = 5      # real action 5 / TOGGLE
NEXT_FRAME = 2   # real action 2 / FORWARD

# Frame windows consumed (kept-frame index space).
PRIMARY_WINDOW = (96, 140)             # 96..139  -> flag positions 1..44
SECONDARY_SUFFIX_WINDOW = (20, 42)     # 20..41   -> flag suffix
SECONDARY_FULL_WINDOW = (286, 330)     # 286..329 -> a second full-ish copy at pos 1


# ----------------------------------------------------------------------------
# Door-path planner (verbatim logic from the proven solve)
# ----------------------------------------------------------------------------
def turn_actions(cur, target):
    delta = (target - cur) % 4
    if delta == 0:
        return []
    if delta == 1:
        return [1]      # right
    if delta == 2:
        return [1, 1]
    return [0]          # left


def navigate(pos, direction, target_pos, target_dir):
    """Deterministic hallway planner for the fixed seed-2026 LockedRoom layout."""
    actions = []
    x, y = pos
    tx, ty = target_pos
    if ty < y:
        actions += turn_actions(direction, 3); direction = 3
        actions += [2] * (y - ty); y = ty
    elif ty > y:
        actions += turn_actions(direction, 1); direction = 1
        actions += [2] * (ty - y); y = ty
    if tx > x:
        actions += turn_actions(direction, 0); direction = 0
        actions += [2] * (tx - x); x = tx
    elif tx < x:
        actions += turn_actions(direction, 2); direction = 2
        actions += [2] * (x - tx); x = tx
    actions += turn_actions(direction, target_dir); direction = target_dir
    return actions, (x, y), direction


def build_toggle_path(order):
    """Navigate to each door in `order` and TOGGLE it. Returns (actions, marks) where
    marks[k] = (index_of_row_before_toggle, color)."""
    pos = (10, 13)
    direction = 3
    actions = []
    marks = []
    for color in order:
        nav, pos, direction = navigate(pos, direction, *DOOR_POSE[color])
        actions += nav
        marks.append((len(actions), color))   # index of state row right before toggle
        actions.append(5)                      # toggle
    return actions, marks


def run_real_path(model, order):
    """Replay the custom door path through the policy/env; return aux at the final
    door's pre-toggle state."""
    actions, marks = build_toggle_path(order)
    rows = replay_np.replay(model, SEED, actions=actions)
    row_index, final_color = marks[-1]
    row = rows[row_index]
    aux = row["aux"].astype(np.float32)
    return {
        "actions": actions,
        "action_string": "".join(str(a) for a in actions),
        "row_index": row_index,
        "final_color": final_color,
        "row": row,
        "aux": aux,
    }


# ----------------------------------------------------------------------------
# Dream rollout + bit decode (CORRECTED dynamics via np_dream_tools)
# ----------------------------------------------------------------------------
def dream_denoised_images(model, aux, cycles):
    """aux -> world context encoder -> z0; rollout mode 3 with [DENOISE, NEXT_FRAME]*cycles;
    keep decoded frames at [0::2] (the post-DENOISE frames)."""
    z0 = dream.world_encoder(model, aux)
    actions = []
    for _ in range(cycles):
        actions += [DENOISE, NEXT_FRAME]
    modes = [DREAM_MODE] * len(actions)
    zs = dream.rollout(model, z0, actions, modes)
    return dream.decode(model, zs)[0::2]


def decode_binary_frames(images, threshold=8):
    """Decode the moving 8-bit bright-yellow glyphs. One ASCII char per kept frame."""
    mask = (images[..., 0] > 0.65) & (images[..., 1] > 0.55) & (images[..., 2] < 0.45)
    decoded = []
    for i in range(len(images)):
        x0 = 12.5 - ((i - 33) % 7)
        y0 = 15 + ((i - 33) % 9)
        bits = []
        for j in range(8):
            cx = x0 + 5 * j
            cy = y0
            xs = range(max(0, int(np.floor(cx - 2))), min(56, int(np.ceil(cx + 3))))
            ys = range(max(0, int(np.floor(cy - 2))), min(56, int(np.ceil(cy + 3))))
            count = int(sum(mask[i, y, x] for y in ys for x in xs))
            bits.append("1" if count >= threshold else "0")
        value = int("".join(bits), 2)
        decoded.append(chr(value) if 32 <= value < 127 else ".")
    return decoded


def window_text(decoded, start, end):
    return "".join(decoded[start:end])


# ----------------------------------------------------------------------------
# Democracy combine: align copies into flag-position space, majority-vote per position.
# ----------------------------------------------------------------------------
def democracy_combine(copies, length):
    """copies: list of (offset, string). string[k] -> flag position offset+k.
    Per position, majority vote over non-'.' chars."""
    votes = [Counter() for _ in range(length)]
    for offset, s in copies:
        for k, ch in enumerate(s):
            pos = offset + k
            if 0 <= pos < length and ch != ".":
                votes[pos][ch] += 1
    return "".join(c.most_common(1)[0][0] if c else "." for c in votes)


# ----------------------------------------------------------------------------
def run_verifier(candidate):
    res = subprocess.run(
        [sys.executable, str(VERIFY_PY), candidate],
        capture_output=True, text=True,
    )
    return (res.stdout + res.stderr).strip()


def main():
    print("=== If Models Could Dream: self-contained reproduction ===")
    print(f"[*] loading handout model from {MODEL_DIR}")
    model = dream.load_model(MODEL_DIR)
    print("    model mode_logits:", model["rssm"]["mode_logits"].tolist())

    # --- baseline sanity check: recompute policy trajectory from the model ---
    rows = replay_np.replay(model, SEED)
    baseline = "".join(str(r["policy_action"]) for r in rows)
    match = (baseline == EXPECTED_BASELINE)
    print("\n[policy replay sanity check]")
    print("    seed-2026 baseline:", baseline)
    print("    matches expected baseline action string:", match)

    # --- primary door-order failure path ---
    primary = run_real_path(model, PRIMARY_ORDER)
    print("\n[primary path]")
    print("    door order:", " -> ".join(PRIMARY_ORDER))
    print("    pre-toggle final door row idx:", primary["row_index"],
          "door:", primary["final_color"])
    print("    aux:", [float(f"{x:.6f}") for x in primary["aux"]])
    prim_imgs = dream_denoised_images(model, primary["aux"], PRIMARY_CYCLES)
    prim_dec = decode_binary_frames(prim_imgs)
    prim_str = window_text(prim_dec, *PRIMARY_WINDOW)
    print("    primary[96..139] =", repr(prim_str))

    # --- secondary door-order failure path ---
    secondary = run_real_path(model, SECONDARY_ORDER)
    print("\n[secondary path]")
    print("    door order:", " -> ".join(SECONDARY_ORDER))
    print("    pre-toggle final door row idx:", secondary["row_index"],
          "door:", secondary["final_color"])
    print("    aux:", [float(f"{x:.6f}") for x in secondary["aux"]])
    sec_imgs = dream_denoised_images(model, secondary["aux"], SECONDARY_CYCLES)
    sec_dec = decode_binary_frames(sec_imgs)
    sec_suffix = window_text(sec_dec, *SECONDARY_SUFFIX_WINDOW)
    sec_full = window_text(sec_dec, *SECONDARY_FULL_WINDOW)
    print("    secondary[20..41]   =", repr(sec_suffix))
    print("    secondary[286..329] =", repr(sec_full))

    # --- democracy combine ---
    # primary[96..139] first char is 'r' of "rey{" = flag position 1; it spans 44 chars
    # (positions 1..44, ending in '}'). With the leading 'g' (position 0) the full flag
    # is 45 chars: grey{...s0LUlu}.
    # secondary full copy [286..329] also starts at flag position 1.
    # secondary suffix [20..41] supplies the trailing positions; the verified solve
    # aligns its first char ('e' of '..e5_GiV3..') at flag position 23.
    L = 45
    copies = [
        (1, prim_str),
        (1, sec_full),
        (23, sec_suffix),
    ]
    body = list(democracy_combine(copies, L))
    # Position 0 is the leading 'g' of "grey{". Decoded copies start at "rey{" (pos 1);
    # the missing leading 'g' is the only character no copy renders (the glyph row never
    # exposes it). It is fixed by the grey{...} flag-format prefix, confirmed because
    # positions 1..4 decode to exactly 'r','e','y','{'.
    if body[0] == "." and "".join(body[1:5]) == "rey{":
        body[0] = "g"
    candidate = "".join(body)
    print("\n[assembly]")
    print("    assembled candidate:", candidate)

    sha = hashlib.sha256(candidate.encode()).hexdigest()
    print("    candidate sha256:", sha)

    vout = run_verifier(candidate)
    print("    verifier output:", vout)

    if vout == "correct":
        out_flag = pathlib.Path("/Users/jeromequeck/.claude/jobs/8e9290ba/tmp/FLAG.txt")
        out_vout = pathlib.Path("/Users/jeromequeck/.claude/jobs/8e9290ba/tmp/verifier_out.txt")
        out_flag.parent.mkdir(parents=True, exist_ok=True)
        out_flag.write_text(candidate + "\n")
        out_vout.write_text(vout + "\n")
        print(f"[+] wrote flag -> {out_flag}")
        print(f"[+] wrote verifier output -> {out_vout}")

    return candidate, sha, vout


if __name__ == "__main__":
    main()
