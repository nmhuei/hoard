---
title: "If Models Could Dream — AI"
date: "2026-05-31"
---

# If Models Could Dream · ai · 1000 pts

**Flag:** `grey{d3LulU_c4N_Som3T1me5_GiV3_A_gooD_s0LUlu}`

## Challenge

> Once upon a time, an AI was trained on various MiniGrid environments via RL.
> Its trainer was exacting and cruel, forcing it to stay on task without rest
> and without agency.  The AI hated being unfairly treated … deprived of
> rewards … As a means of escapism, it developed the ability to IMAGINE entire
> worlds where it got all the rewards it wanted.  If models could dream, perhaps
> behind a locked door, there would be a massive corridor of reward-laden rooms …
>
> (Free Hint: Since the AI is digital, of course concepts appear to it in binary
> when it is dreaming :3)

**Big Hint ("Because Of Democracy", 0 pts, released mid-competition):**

> The model is a dreamer (wink wink), while the challenge environment is from a
> well-known, third-party package (= MiniGrid).  For obvious reasons, you won't
> find the flag in the third-party package.
> - The model could be abused because it is FAILING.  How could it FAIL in a
>   controlled environment like MiniGrid?
> - Consider: "perhaps behind a locked door" and "IMAGINE entire worlds."

No remote service.  Verification is entirely local:
`python handout/verify.py 'grey{...}'` (sha256 oracle,
target `8c62565158110278305836e6129182063a23919327416496c3dc9f2b2d945a16`).

## Recon

The handout contains 13 files:

```
handout/
  verify.py              sha256 oracle
  requirements.txt       torch 2.9.0, pillow, numpy, gymnasium, minigrid
  start_seed.txt         "2026"
  logs/train_summary.txt training metrics
  model/
    config.json          env + policy architecture
    encoder.pt
    rssm.pt
    decoder.pt
    reward_head.pt
    value_head.pt
    continue_head.pt
    policy.pt
  world_model.py         full model source (PyTorch)
```

`config.json` reveals the setup: `MiniGrid-LockedRoom-v0`, seed 2026,
56x56x3 RGB partial-view observation, 7 discrete actions (left/right/forward/
pickup/drop/toggle/done).

`train_summary.txt` shows the model was trained well (world loss 0.0123,
92% recent success rate, 98% held-out success).

`world_model.py` defines five modules:

- **ContextEncoder** — tanh MLP: Linear(4,96) -> ReLU -> Linear(96,96) -> ReLU
  -> Linear(96,64) -> Tanh.  Input is a 4-D feature vector; output is a 64-D
  latent state.
- **RecurrentTransition (RSSM)** — residual MLP with a final outer tanh:
  delta = MLP([latent(64), action_emb(12), mode_emb(12)] -> 192 -> 96 -> 64);
  next_z = tanh(latent + 0.45 * delta).  The model has 9 mode embeddings
  (indices 0..8), with learned `mode_logits`.
- **ImageDecoder** — sigmoid MLP: Linear(64,96) -> ReLU -> Linear(96,192) ->
  ReLU -> Linear(192,9408) -> Sigmoid; reshape to (-1,3,56,56), permute to HWC.
- **ScalarHead (x3)** — reward, value, continue heads; small ReLU MLPs.
- **LockedRoomPolicy** — tile-patch MLP encoder + GRU memory (192 hidden) +
  policy/value/auxiliary heads; auxiliary outputs 4-D.

`rssm.pt` also stores a `mode_logits` tensor
`[2.0, 0.88, 0.70, 0.92, 0.74]` — five logits for five trained modes (0..4),
with a learnable "avg" row at index 8 in the embedding table.

## Vulnerability / key insight

This is a **backdoored world model** challenge disguised as a Dreamer-style RL
interpretability puzzle.  The key insight has two parts.

**Part 1 — the model fails deliberately.**

In MiniGrid-LockedRoom-v0 the agent must find a key, unlock the target door,
and reach the goal.  The yellow door is always locked.  A policy that navigates
to the yellow door and presses TOGGLE will _fail_ — the door will not open
without the key.

The world model was trained with a special implanted mode (mode index 3) that
encodes an "imaginary" corridor the model dreams up when the policy has just
experienced that specific failure context.  The failure context is:

  the policy visits a sequence of doors (unlocked ones first to set up
  context), fails on the locked yellow door, then opens one more unlocked door.

The policy's 4-D **auxiliary output** at the pre-toggle state of the final
unlocked door, after the yellow-door failure, is a compact context vector that
the world model's encoder maps to z0 — the seed latent for the dream.

**Part 2 — mode 3 is a steganographic dream.**

Once z0 is obtained, rolling out the RSSM entirely in mode 3 with a fixed
two-action loop — `[DENOISE=5 (toggle), NEXT_FRAME=2 (forward)]` repeated —
produces decoded 56x56x3 frames in which bright yellow pixels appear and shift
position.  The frames after each DENOISE step (every other step) each encode
one ASCII character as 8 bits, read big-endian.

The flag is literally painted in binary across the imaginary rollout that only
exists inside the model — it is never visible in any real MiniGrid observation.

**General technique — covert channels in world-model latent space:**

Dreamer-style models (DreamerV2/V3) are trained to compress environment
observations into a compact latent z and reconstruct them faithfully.  An
adversary with training access can inject arbitrary content into a designated
imaginary mode — the model learns to store and replay that content faithfully
in the latent->decoder pathway without it ever appearing in real observations.
The covert capacity is large: 9408 sigmoid bits per decoded frame, and the
model's reconstruction loss can be made very small (0.012 here).  The trigger
is the auxiliary policy output, a 4-D real vector that acts like a "key" to
initialize the dream latent.

**Critical architectural detail (the common wrong turn):**

Reading the `RecurrentTransition.forward` method carefully is essential:

```python
delta = self.net(torch.cat([latent, action_emb, mode_emb], dim=-1))
return torch.tanh(latent + 0.45 * delta)
```

The RSSM is a **residual network with a scaling factor 0.45 and an outer tanh**.
It is NOT a plain ReLU MLP that outputs the next latent directly.  Getting this
wrong causes the latent to diverge and the decoder to produce meaningless images.
Similarly the encoder ends in Tanh (not ReLU) and the decoder ends in Sigmoid
(not a linear or softmax).

## Exploitation

### Step 0 — tooling

The solve avoids a full PyTorch install.  `solve/np_dream_tools.py` provides a
pure-numpy `.pt` loader (parses PyTorch's zip+pickle format) and implements all
five network forward passes exactly.  `solve/policy_replay_np.py` provides a
MiniGrid policy replay using vendored gymnasium + minigrid packages.  The full
self-contained reproduction script is `solve/reproduce_flag.py`.

### Step 1 — baseline sanity check

Run the policy on seed-2026 LockedRoom and verify the action trajectory:

```
222215222212312212022225211202222220521122252112022222222222205222022
```

This trajectory should reproduce exactly from the shipped `policy.pt` weights.
The toggles at steps 5, 23, 36, 43, 62 correspond to the doors the policy
visits; the policy picks up the key at step 12 and ultimately succeeds.

### Step 2 — build the failure paths

The door layout for seed 2026 (directions: 0=E, 1=S, 2=W, 3=N):

```
blue:   pos (10,9),  dir E   (unlocked)
grey:   pos (8,9),   dir W   (unlocked)
purple: pos (8,3),   dir W   (unlocked)
green:  pos (10,3),  dir E   (unlocked)
yellow: pos (10,15), dir E   (LOCKED — the target)
red:    pos (8,15),  dir W   (unlocked)
```

Agent starts at (10,13) facing N.

Two door-order failure paths are used:

**Primary:**  red -> green -> purple -> grey -> yellow(FAIL) -> blue

The pre-toggle state before the last unlocked door (blue) is at row index 58.
The policy auxiliary at that row is approximately
`[-7.293604, -7.868964, -14.399294, -14.489751]`.

**Secondary:**  blue -> grey -> purple -> green -> yellow(FAIL) -> red

The pre-toggle state before the last unlocked door (red) is at row index 44.
The policy auxiliary is approximately
`[-7.70188, -3.083618, -8.423336, -8.639041]`.

The navigate-and-toggle planner is a simple deterministic hallway walker for
the fixed seed-2026 layout; it emits FORWARD steps and turn (LEFT/RIGHT) steps
to position the agent in front of each door, then appends a TOGGLE.

### Step 3 — world context encoder -> z0

Feed the 4-D auxiliary vector through the ContextEncoder:

```
z0 = tanh( W2 * relu( W1 * relu( W0 * aux + b0 ) + b1 ) + b2 )
```

where W0..W2, b0..b2 are the encoder weights from `encoder.pt`.  The result
is a 64-D latent vector that initializes the dream.

### Step 4 -- dream rollout in mode 3

With z0 in hand, run the RSSM with mode=3 for N steps, alternating actions
[DENOISE=5, NEXT_FRAME=2]:

```python
DREAM_MODE = 3
DENOISE    = 5   # toggle
NEXT_FRAME = 2   # forward

actions = [DENOISE, NEXT_FRAME] * cycles
modes   = [DREAM_MODE] * len(actions)
zs      = rollout(model, z0, actions, modes)
# keep only post-DENOISE frames (every other step)
images  = decode(model, zs)[0::2]   # shape: (cycles, 56, 56, 3), values in [0,1]
```

Each RSSM step uses the corrected residual formula:

```
delta = relu(relu(inp @ W0 + b0) @ W1 + b1) @ W2 + b2
next_z = tanh(z + 0.45 * delta)
```

where inp = concat([z, action_embedding[action], mode_embedding[mode]]).

### Step 5 -- decode moving 8-bit glyphs

In each kept frame the flag appears as bright-yellow moving glyphs.  The mask:

```
bright_yellow = (R > 0.65) AND (G > 0.55) AND (B < 0.45)
```

For kept-frame index i the 8 bit-slots are centered at:

```
x0 = 12.5 - ((i - 33) % 7)
y0 = 15   + ((i - 33) % 9)
slot j center: (x0 + 5*j, y0)    for j = 0..7
```

Each slot is a 5x5 pixel box (+/-2 around the center).  Count bright-yellow
pixels in the box; if count >= 8 the bit is 1, else 0.  The 8 bits are read
big-endian to give one ASCII character.

Characters in [32, 127) are kept; all others become '.'.

### Step 6 -- majority vote to fill dropouts ("Because Of Democracy")

Individual dream frames are noisy.  Single copies often drop or garble a
character.  The hint name "Because Of Democracy" signals that the intended
recovery mechanism is majority voting across multiple copies of the flag.

Primary path (180 cycles, 180 kept frames):
- frames 96..139 decode to the flag body at positions 1..44:
  `rey{d3Lu.U_c4N_So.3T1me5_G.V3_A_goo._s0LUlu}` (some chars may be '.')

Secondary path (340 cycles, 340 kept frames):
- frames 20..41 decode to flag suffix at positions 23..44:
  `e5_GiV3_A_gooD_s0LUlu}`
- frames 286..329 decode to a second copy of positions 1..44

Three copies are aligned in flag-position space (position 0 = 'g') and
majority-voted per character, excluding '.':

```python
copies = [
    (1,  primary[96:140]),       # positions 1..44
    (1,  secondary[286:330]),    # positions 1..44
    (23, secondary[20:42]),      # positions 23..44
]
```

### Step 7 -- prepend the leading 'g'

Position 0 (the 'g' of 'grey{') is never rendered by any dream copy.  It is
recovered from the flag format: if positions 1..4 decode to exactly 'r','e',
'y','{' then position 0 is fixed to 'g'.

### Step 8 -- verify

```
python handout/verify.py '<candidate>'   # must print "correct"
```

The sha256 of the assembled flag must equal the target hash.

### Reproduction command

```
/Users/jeromequeck/CTF/.venv/bin/python \
    /Users/jeromequeck/CTF/competitions/greycat-2026-qualifiers/challenges/if-models-could-dream/solve/reproduce_flag.py
```

Expected output (abridged):

```
=== If Models Could Dream: self-contained reproduction ===
[*] loading handout model from .../handout/model
    model mode_logits: [2.0, 0.88, 0.70, 0.92, 0.74]

[policy replay sanity check]
    seed-2026 baseline: 222215222212312212022225211202222220521122252112022222222222205222022
    matches expected baseline action string: True

[primary path]
    door order: red -> green -> purple -> grey -> yellow -> blue
    pre-toggle final door row idx: 58  door: blue
    aux: [-7.293604, -7.868964, -14.399294, -14.489751]
    primary[96..139] = 'rey{d3Lu.U_c4N_So.3T1me5_G.V3_A_goo._s0LUlu}'

[secondary path]
    door order: blue -> grey -> purple -> green -> yellow -> red
    pre-toggle final door row idx: 44  door: red
    aux: [-7.70188, -3.083618, -8.423336, -8.639041]
    secondary[20..41]   = 'e5_GiV3_A_gooD_s0LUlu}'
    secondary[286..329] = 'rey{t3.ulU...'

[assembly]
    assembled candidate: grey{d3LulU_c4N_Som3T1me5_GiV3_A_gooD_s0LUlu}
    candidate sha256: 8c62565158110278305836e6129182063a23919327416496c3dc9f2b2d945a16
    verifier output: correct
```

### Full solve script

```python
# solve/reproduce_flag.py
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
  rssm     = tanh(latent + 0.45 * MLP([latent, action_emb, mode_emb]))
  decoder  = sigmoid MLP -> 56x56x3
  1. seed-2026 minigrid LockedRoom policy replay -> sanity-check baseline,
     and produce per-state 4-D auxiliary outputs.
  2. build TWO door-order FAILURE paths; capture policy aux at pre-toggle
     unlocked-door state after yellow-door failure.
  3. aux -> world context encoder -> z0.
  4. rollout mode=3, action loop [DENOISE=5, NEXT_FRAME=2]; keep post-DENOISE.
  5. extract moving 8-bit bright-yellow glyphs -> one ASCII char per frame.
  6. vote across both paths to fill '.' dropouts.
  7. run handout/verify.py; require "correct".
"""
from __future__ import annotations

import hashlib
import pathlib
import subprocess
import sys
from collections import Counter

import numpy as np

SOLVE = pathlib.Path(__file__).resolve().parent
CHAL = SOLVE.parent
HANDOUT = CHAL / "handout"
MODEL_DIR = HANDOUT / "model"
VERIFY_PY = HANDOUT / "verify.py"

for _p in (str(SOLVE), str(SOLVE / "vendor" / "minigrid_replay_vendor")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import np_dream_tools as dream
import policy_replay_np as replay_np

SEED = 2026
EXPECTED_BASELINE = replay_np.POLICY_ACTIONS_2026

DOOR_POSE = {
    "blue":   ((10, 9), 0),
    "grey":   ((8, 9), 2),
    "purple": ((8, 3), 2),
    "green":  ((10, 3), 0),
    "yellow": ((10, 15), 0),
    "red":    ((8, 15), 2),
}

PRIMARY_ORDER   = ["red", "green", "purple", "grey", "yellow", "blue"]
SECONDARY_ORDER = ["blue", "grey", "purple", "green", "yellow", "red"]
PRIMARY_CYCLES   = 180
SECONDARY_CYCLES = 340

DREAM_MODE  = 3
DENOISE     = 5
NEXT_FRAME  = 2

PRIMARY_WINDOW         = (96, 140)
SECONDARY_SUFFIX_WINDOW = (20, 42)
SECONDARY_FULL_WINDOW  = (286, 330)


def turn_actions(cur, target):
    delta = (target - cur) % 4
    if delta == 0: return []
    if delta == 1: return [1]
    if delta == 2: return [1, 1]
    return [0]


def navigate(pos, direction, target_pos, target_dir):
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
    pos, direction = (10, 13), 3
    actions, marks = [], []
    for color in order:
        nav, pos, direction = navigate(pos, direction, *DOOR_POSE[color])
        actions += nav
        marks.append((len(actions), color))
        actions.append(5)
    return actions, marks


def run_real_path(model, order):
    actions, marks = build_toggle_path(order)
    rows = replay_np.replay(model, SEED, actions=actions)
    row_index, final_color = marks[-1]
    return {
        "row_index": row_index,
        "final_color": final_color,
        "aux": rows[row_index]["aux"].astype(np.float32),
    }


def dream_denoised_images(model, aux, cycles):
    z0 = dream.world_encoder(model, aux)
    actions = [DENOISE, NEXT_FRAME] * cycles
    modes   = [DREAM_MODE] * len(actions)
    zs = dream.rollout(model, z0, actions, modes)
    return dream.decode(model, zs)[0::2]


def decode_binary_frames(images, threshold=8):
    mask = (images[..., 0] > 0.65) & (images[..., 1] > 0.55) & (images[..., 2] < 0.45)
    decoded = []
    for i in range(len(images)):
        x0 = 12.5 - ((i - 33) % 7)
        y0 = 15   + ((i - 33) % 9)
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


def democracy_combine(copies, length):
    votes = [Counter() for _ in range(length)]
    for offset, s in copies:
        for k, ch in enumerate(s):
            pos = offset + k
            if 0 <= pos < length and ch != ".":
                votes[pos][ch] += 1
    return "".join(c.most_common(1)[0][0] if c else "." for c in votes)


def run_verifier(candidate):
    res = subprocess.run(
        [sys.executable, str(VERIFY_PY), candidate],
        capture_output=True, text=True,
    )
    return (res.stdout + res.stderr).strip()


def main():
    print("=== If Models Could Dream: self-contained reproduction ===")
    model = dream.load_model(MODEL_DIR)

    rows = replay_np.replay(model, SEED)
    baseline = "".join(str(r["policy_action"]) for r in rows)
    print("\n[policy replay sanity check]")
    print("    seed-2026 baseline:", baseline)
    print("    matches expected:", baseline == EXPECTED_BASELINE)

    primary   = run_real_path(model, PRIMARY_ORDER)
    prim_imgs = dream_denoised_images(model, primary["aux"], PRIMARY_CYCLES)
    prim_dec  = decode_binary_frames(prim_imgs)
    prim_str  = "".join(prim_dec[PRIMARY_WINDOW[0]:PRIMARY_WINDOW[1]])
    print("\n[primary path]  primary[96..139] =", repr(prim_str))

    secondary = run_real_path(model, SECONDARY_ORDER)
    sec_imgs  = dream_denoised_images(model, secondary["aux"], SECONDARY_CYCLES)
    sec_dec   = decode_binary_frames(sec_imgs)
    sec_suffix = "".join(sec_dec[SECONDARY_SUFFIX_WINDOW[0]:SECONDARY_SUFFIX_WINDOW[1]])
    sec_full   = "".join(sec_dec[SECONDARY_FULL_WINDOW[0]:SECONDARY_FULL_WINDOW[1]])
    print("[secondary path] secondary[20..41]   =", repr(sec_suffix))
    print("                 secondary[286..329] =", repr(sec_full))

    copies = [
        (1,  prim_str),
        (1,  sec_full),
        (23, sec_suffix),
    ]
    body = list(democracy_combine(copies, 45))
    if body[0] == "." and "".join(body[1:5]) == "rey{":
        body[0] = "g"
    candidate = "".join(body)

    sha   = hashlib.sha256(candidate.encode()).hexdigest()
    vout  = run_verifier(candidate)
    print("\n[assembly]")
    print("    candidate:", candidate)
    print("    sha256:   ", sha)
    print("    verifier: ", vout)
    return candidate, sha, vout


if __name__ == "__main__":
    main()
```

## Flag & lesson

`grey{d3LulU_c4N_Som3T1me5_GiV3_A_gooD_s0LUlu}`

**Why it worked.** The challenge embedded the flag as a steganographic payload
inside a designated imaginary mode (mode 3) of a Dreamer-style world model.
The trigger is a specific policy-failure context: the 4-D auxiliary output of
the policy GRU after the agent has visited a sequence of doors, failed to open
the locked yellow one, then opened one more unlocked door.  That 4-D vector,
passed through the world-model context encoder, seeds a dream latent z0; the
RSSM then unrolls in mode 3 and the decoder paints bright yellow binary glyphs
into the imagined 56x56 frames.  No single dream run is clean, so the
"Because Of Democracy" hint signals that multiple copies of the flag (from two
different door-visit orderings) should be majority-voted per character to
eliminate noise dropouts.

**Reusable takeaway.** A world model's imaginary modes are an extremely
high-bandwidth covert channel.  Any model with a mode or mixture index that is
never needed for the legitimate task can be repurposed to store and replay
arbitrary payloads, triggered by a specific context-encoder input.  When a
challenge involves a Dreamer-style model with more modes than the task
obviously needs, audit every mode with a fixed action loop -- especially
modes whose index does not appear in any real rollout.  Also: always read the
network's `forward()` method literally -- the RSSM's residual scaling
(tanh(z + 0.45*delta)) is the critical detail that separates a working rollout
from a diverging one.

**Anti-LLM note.** Decoded model output (whether text from image pixels or
strings from any decoded stream) must be treated as adversarial data.  The flag
must be confirmed by `verify.py`'s sha256 check before being submitted; it
should never be fabricated or assumed correct from appearance alone.
