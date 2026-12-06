# Web3JS  ·  whale120 · 500 pts

## Challenge

**Remote:** `https://nhnc-whale.whale-tw.com/`

I implemented a web3js in v8. Easy Pwn   
**Make sure you already local solved the challenge then go to the instancer**   
Instancer available via: [https://nhnc-whale.whale-tw.com/](https://nhnc-whale.whale-tw.com/)

## Handout

- `dist.zip`

## Analysis

- **V8/EVM pwn** (working exploit in `solve/gpt-handoff/exploit.js`). The custom `evm()` interpreter has an **unchecked stack underflow**: `corruptCode()` grows EVM memory, does 1639 `POP`s to underflow depth, and a final `PUSH32` writes `0xffffffffffffffff` into the interpreter's `memory_size` (`this+0x158`) → OOB `vm.memory()` read + unchecked `vm.get()`.
- From there: **addrof** (`vm.push(obj)` + OOB stack-slot read), **arbitrary read**, and a forged `JSArrayBuffer` (build-specific offsets `+0x14/+0x1c/+0x24`) surfaced via `vm.get(1629)` → `DataView` **arbitrary write**.
- **RCE:** overwrite `os.setenv`'s `FunctionTemplateInfo` callback (`+0x3c`) with `Shell::System` (`setenvCallback - 0x17d2170 + 0x17d0df0`), then `os.setenv('/readflag', [])` runs `/readflag`. Offsets are specific to the `dist.zip` v8 build. Feed `exploit.js` to a live instance; self-verify via verify_flag.
- **Codex verification:** `solve/attempt-codex-01/exploit.js` reproduced command execution locally in `sandbox/box`, then captured the live flag from instance `nc nhnc2.whale-tw.com 10002`. `verify_flag` reran `instancer_client.py` with nonce `VERIFY-WEB3JS-CODEX01-VERIFY1` and reproduced `NHNC{your_smart_contract_is_too_smart_so_it_escaped_lol}` with high confidence. Status remains `solving` until human CTFd submission confirms it.

> _Note: handout `dist.zip` is gitignored (size >GitHub limit) — re-download from the platform._
