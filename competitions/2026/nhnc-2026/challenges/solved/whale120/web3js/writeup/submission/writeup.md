# Web3JS — whale120

**Flag:** `NHNC{your_smart_contract_is_too_smart_so_it_escaped_lol}`

## 1. Solve script

`writeup/submission/solve/exploit.js` — the complete `run.js` payload fed (base64-encoded) to the remote
`d8` service. `writeup/submission/solve/instancer_client.py` — the minimal instancer client: solves the
required SHA-256 proof-of-work, requests/polls a live instance, connects to its `nc host:port`, sends
`exploit.js`, and captures the printed flag.

## 2. TL;DR (≤100 words)

The challenge bolts a custom EVM-bytecode interpreter (`evm()`) onto `d8`. Its `POP` opcode has no
underflow guard, so 1639 extra `POP`s drive an internal (signed) stack-depth counter far negative; a
crafted `PUSH32` then lands outside the guest stack and overwrites the interpreter's native `memory_size`
field with `0xffffffffffffffff`, making `vm.memory()`/`vm.get()` fully unbounded. That gives addrof +
arbitrary read, then a forged `JSArrayBuffer`/`DataView` gives arbitrary write, used to hijack
`os.setenv`'s native callback to `Shell::System` and run `/readflag`.

## 3. Model + time

Exploit derivation: external GPT-5-class model (operator-supplied handoff, `solve/gpt-handoff/`).
Live-instance reproduction, PoW/instancer automation, and flag capture: Codex (`gpt-5.5`), one attempt
(`solve/attempt-codex-01/`), a few instancer retries (Cloudflare 524s) before a stable instance was reached.

## 4. Steering / prompts

Operator supplied the complete working exploit chain (`exploit.js`) directly as a handoff; the Codex
session's job was to import it, verify local RCE inside `sandbox/box`, then drive the live instancer
(PoW → instance → `nc` → deliver payload) and self-verify the flag via the `verify_flag` nonce gate
(`VERIFY-WEB3JS-CODEX01-VERIFY1`) before it was recorded.
