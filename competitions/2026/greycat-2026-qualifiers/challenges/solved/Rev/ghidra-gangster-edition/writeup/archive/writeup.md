# ghidra gangster edition  (Rev — 757)

**Flag:** `grey{a80u7_7im3_w3_add3d_SROP_in70_0ur_d3c0mpi13r5...cute...:3c}`

## 1. Solve script
- `solve/recover_flag.py` — primary: parses the patched decompiler, decodes the VEH/SROP CONTEXT table, inverts the Feistel checks, then reproduces the SHA-256 + AES-256 derivation to print the flag. Run it against the patched Windows decompiler:
  ```bash
  python solve/recover_flag.py /path/to/Ghidra/Features/Decompiler/os/win_x86_64/decompile.exe
  ```
  Expected output:
  ```text
  function_name = angel_fulla_love
  function_size = 0x400 (1024)
  basic_blocks  = 49
  flag = grey{a80u7_7im3_w3_add3d_SROP_in70_0ur_d3c0mpi13r5...cute...:3c}
  ```
- `solve/make_candidate_pe.py` — optional helper: emits a minimal PE64 exporting `angel_fulla_love` with an intended 0x400-byte body and 49 CFG blocks, for the interactive Windows/Ghidra route.

## 2. TL;DR — vulnerability & solution
The handout is a tampered Ghidra 12.2 build; only `win_x86_64/decompile.exe` is patched. A hook records the decompiled function's name, byte-size and basic-block count, then a VEH/SROP context-program VM (0x1d4 synthetic CONTEXT records) runs four Feistel-style transforms over those facts. Inverting the first three targets yields the required function — name `angel_fulla_love`, size `0x400`, block-count `49`. With those facts the patch derives four SHA-256 keys and AES-256-ECB-decrypts four 16-byte chunks into the flag. Solve = recover the facts statically and reproduce the SHA-256 + AES derivation, no Windows Ghidra run required.

## 3. Model & time
Solved in this session with **GPT-5.5 Thinking**. Static reconstruction took about **1 hour** after fetching the real handout archive (the multi-hundred-MB tampered Ghidra distribution). **Verified (2026-05-31):** `recover_flag.py` run against the handout `decompile.exe` reproduces `function_name=angel_fulla_love`, `size=0x400`, `blocks=49`, and the flag byte-for-byte — confirming the `...cute...:3c}` text is literal AES-decrypted content, not placeholders.

## 4. Steering / prompts (chain-of-thought)
High-level steering that mattered:
- "Treat only the patched `win_x86_64/decompile.exe` as suspicious (it was re-modified two days after the rest of the build)."
- "Cross-reference the injected taunt strings to find the check logic."
- "Follow the hook at `0x140093040` that writes the name/size/block-count facts."
- "Decode the VEH/SROP CONTEXT table instead of trying to run Windows Ghidra."
- "Invert the Feistel checks, then reproduce the SHA-256 + AES-256 flag decrypt."

No hidden reasoning transcript is required for reproduction — `solve/recover_flag.py` performs the full derivation from the decompiler binary.

---

### Recovered static analysis
The injected hook records facts about the function being decompiled (first 16 name bytes, byte size, decompiler basic-block count). The visible taunts are real failure paths:
```text
you called it '%s' -- I want a nicer name...
I don't like this function size (%llu bytes)...
this block count (%llu) tells me nothing...
I want the function name to be nice too...
```
The patch hides its checks behind a vectored-exception / SROP context program that decrypts 0x1d4 synthetic x64 CONTEXT records and executes a small VM (register-copy, arithmetic, slot-store gadgets) applying four 16-round Feistel transforms to `fact0=name[0:8]`, `fact1=name[8:16]`, `fact2=size`, `fact3=block-count`. Inverting the first three gives `angel_fu`+`lla_love` -> `angel_fulla_love`, size `0x400`. The fourth fact isn't compared directly — the final AES block only decrypts to printable text for block-count `49`. The four SHA-256 keys then AES-256-ECB-decrypt to:
```text
grey{a80u7_7im3_ | w3_add3d_SROP_in | 70_0ur_d3c0mpi13 | r5...cute...:3c}
```

Important injected locations:
```text
0x140093040 - hook that records the decompiled function facts
0x14006fe80 - VEH/SROP setup
0x1401e9a60 - decrypt one synthetic CONTEXT record
0x1401ea6b0 - gate that checks slots and emits success/failure text
0x1401cc900 - SHA-256 init
0x1401cd2b0 - AES-256 key expansion
0x1401cd130 - AES-256 block decrypt
```
The first three check targets invert to exact facts, so the flag is not guessed.
