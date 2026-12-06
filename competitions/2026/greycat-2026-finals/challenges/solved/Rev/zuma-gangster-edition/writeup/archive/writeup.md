# Zuma Gangster Edition — Rev (1000 pts)

**Flag:** `grey{1_S7AY_s7Ra1ghT_1_STAy_Bad_1_kEeP_My_F1n9er_0N_7He_TR199Er}`

## Challenge

> i get so gay off that Zuma
>
> note: this challenge runs on wine because i'm so nice :)

Handout: `dist-zuma_gangster_edition.zip` containing `game.exe` (PE32+ x86-64), `raylib.dll`, and `assets/`.

## Recon

**Binary overview.** `game.exe` is a PE32+ x86-64 Windows executable using the raylib game framework. The intended runtime is Wine (Linux) or a Windows host. The game is a clone of the Zuma bubble-shooter — a frog fires colored balls into a scrolling chain.

**Static analysis with radare2** (inside the sandbox — the untrusted PE was never executed on the host) revealed the core flag path:

- `game_init_chain` copies 111 dword color values from raw offset `0x3590` into the initial ball chain.
- 18 fixed shot colors live at raw `0x37c0`.
- A 24-byte global buffer `g_forge` (at `d880`) is assembled during play by two helpers:
  - `gimme_ooo` (clear events 1–8): appends 1–3 bytes sequentially to `g_forge` using three lookup tables at raw `0x3808`, `0x3830`, `0x3858`.
  - `gimme_aaa` (clear events 9+): patches fixed byte positions in `g_forge` using a patch-offset table at raw `0x387d`.
- A clear event fires when `game_check_and_clear` detects a run of 3+ same-color balls. The run length passed to the key-write helpers is clamped to 8.
- `win` (the end-game function) calls PBKDF2-HMAC-SHA256 with:
  - password = the 24-byte `g_forge` buffer;
  - salt = the 16-byte ASCII string `no_LLM_to_help_u` at raw `0x39d0`;
  - iterations = `0x1E8480` (2,000,000);
  - derived key length = 24 bytes.
  - It then decrypts 80 bytes of AES-CBC ciphertext at raw `0x5000` using the 16-byte zero IV at raw `0x39c0`.
- The decrypted plaintext is the flag, printed to screen.

**Key-write formula (from disassembly):**

```
chunk(color, n):
  n = min(n, 8)
  if n <= 4:  return t1[color + 6*(n-3)]          # 1 byte
  if n <= 6:  return t2[color + 6*(n-5) : +2]     # 2 bytes
  else:       return t3[color + 6*(n-7) : +3]     # 3 bytes

clear event k, run (color, n):
  if k <= 8:  g_forge[written : written+len(chunk)] = chunk(color, n)
  else:       g_forge[pos_tbl[color*6 + n] : +len(chunk)] = chunk(color, n)
```

## Vulnerability / key insight

**Game logic as a deterministic key-derivation oracle.** The flag is fully determined by the sequence of Zuma clear events the player triggers. Because the initial ball chain and the sequence of 18 shots are both **fixed constants embedded in the binary**, the 24-byte key buffer is determined by *which positions the player chooses to insert each shot* — and whether those insertions create 3+ same-color runs that cascade into clears.

The key insight for the reversal is:

1. **The first 8 clear events are fully constrained.** Because the beam-search over shot positions can be filtered to only branches where each of the first 8 shots produces exactly one 3-ball clear of the shot's own color (the only way the fixed-prefix bytes `0008484028200000` are written), the color sequence `[(0,3),(3,3),(5,3),(2,3),(4,3),(1,3),(0,3),(0,3)]` is pinned with certainty. This fixes the first 8 bytes of the key.

2. **Magnet/gap physics matter for the later shots.** The real game tracks floating-point inter-ball distances; `game_scan_for_magnets` arms delayed same-color boundary joins globally (not just at the last-cleared boundary), then `game_update_magnet` slowly pulls segments together. A purely list-based abstraction that ignores distances misses these delayed cascade clears and converges to the wrong key family.

3. **PBKDF2 salt length is the critical bug.** Initial solvers used a 24-byte slice at `0x39d0` as the PBKDF2 salt (matching the key-buffer length). The real salt is only the 16-byte printable ASCII string `no_LLM_to_help_u`. This off-by-8 mistake made every correct key candidate fail the decrypt check — the fix is a one-liner.

The general lesson: when RE-ing a custom crypto scheme, pay close attention to the **exact byte length** of each parameter extracted from the binary. A length mismatch silently produces wrong derived keys, making correct candidates look like failures.

## Exploitation

### Step 1 — Extract binary constants

All binary work was done inside `sandbox/box` (the sandboxed amd64 Docker container). The untrusted Windows PE was never executed on the host.

```python
from pathlib import Path
exe = Path("game.exe").read_bytes()

chain0  = [int.from_bytes(exe[0x3590 + 4*i : 0x3594 + 4*i], "little", signed=True) for i in range(111)]
shots   = [int.from_bytes(exe[0x37C0 + 4*i : 0x37C4 + 4*i], "little", signed=True) for i in range(18)]
t1      = exe[0x3808 : 0x3808 + 0x28]
t2      = exe[0x3830 : 0x3830 + 0x28]
t3      = exe[0x3858 : 0x3858 + 0x25]
pos_tbl = exe[0x387D : 0x387D + 0x28]
salt    = exe[0x39D0 : 0x39D0 + 16]   # "no_LLM_to_help_u"
iv      = exe[0x39C0 : 0x39C0 + 16]   # 16 zero bytes
ct      = exe[0x5000 : 0x5000 + 80]
```

### Step 2 — Beam search for the 24-byte key

`solve/attempt-codex-02/solve_zuma.py` and `solve/attempt-codex-03/zuma_search.cpp` implement a beam search over all possible shot-insertion positions, tracking the evolving `(chain, key_state)` pair. The first 8 shots are constrained to produce exactly the color-3 clear that pins prefix `0008484028200000`. For turns 9–18, the solver branches over all positions that yield additional clears, using the key-write formula above.

After multiple beam-widths and C++ rewrites the search converged to one high-confidence full-key candidate:

```
000848402820000024a242a40a04a0c04860b02870b40858
```

### Step 3 — Correct the salt length and decrypt

All prior decrypt checks used a 24-byte salt slice. The fix (attempt-codex-05 `check_keys.py`):

```python
salt = exe[0x39D0 : 0x39D0 + 16]   # was +24, now correctly +16
```

Rerunning PBKDF2-HMAC-SHA256 with this 16-byte salt, 2,000,000 iterations, and the candidate key produced the flag immediately.

### Final solve script

`solve/attempt-codex-05/solve.py` — the clean reproducible decryptor:

```python
#!/usr/bin/env python3
from __future__ import annotations

from hashlib import pbkdf2_hmac
from pathlib import Path
import re

from Crypto.Cipher import AES

EXE = Path("/work/handout/dist-zuma_gangster_edition/game.exe")
KEY = bytes.fromhex("000848402820000024a242a40a04a0c04860b02870b40858")


def main() -> None:
    exe = EXE.read_bytes()
    salt = exe[0x39D0 : 0x39D0 + 16]
    iv = exe[0x39C0 : 0x39C0 + 16]
    ct = exe[0x5000 : 0x5000 + 80]
    dk = pbkdf2_hmac("sha256", KEY, salt, 0x1E8480, 24)
    pt = AES.new(dk, AES.MODE_CBC, iv).decrypt(ct)
    m = re.search(rb"grey\{.*?\}", pt)
    if not m:
        raise SystemExit("flag not found")
    print(m.group(0).decode())


if __name__ == "__main__":
    main()
```

Run inside the sandbox:

```
sandbox/box solve/attempt-codex-05
python3 solve.py
# → grey{1_S7AY_s7Ra1ghT_1_STAy_Bad_1_kEeP_My_F1n9er_0N_7He_TR199Er}
```

## Flag + lesson

`grey{1_S7AY_s7Ra1ghT_1_STAy_Bad_1_kEeP_My_F1n9er_0N_7He_TR199Er}`

The game engine is a key-derivation oracle in disguise: Zuma clear events write fixed byte chunks (looked up from embedded tables) into a 24-byte buffer that is then stretched by 2M-iteration PBKDF2-HMAC-SHA256 into an AES-CBC key. Reversing it required a beam search over shot-insertion positions to reconstruct which sequence of clears fills the buffer correctly. The ultimate unlock was a single off-by-8 bug in the salt length: prior attempts sliced 24 bytes instead of 16 for the PBKDF2 salt, making every correct candidate appear to fail. **Lesson: when extracting crypto parameters from a binary, verify the exact byte slice for every field independently — a length mismatch silently invalidates all derived keys without any error signal.**
