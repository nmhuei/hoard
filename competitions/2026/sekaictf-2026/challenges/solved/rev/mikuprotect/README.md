# mikuprotect  ·  rev · 500 pts

## Challenge

**Remote:** `nc mikuprotect.chals.sekai.team 1337`

vmprotect challenges are _soooo_ unfun to solve, but what about patching the pcode of the vmprotect's vm?

for each round, the server sends a protected sample and a target output string, patch only the vm pcode for the protected main so the binary prints the requested string

the execution flow, and pcode lane must stay the same

ib: all artists [i](https://soundcloud.com/es3n1n) follow on soundcloud

[https://soundcloud.com/syuenn/vol2_ch4](https://soundcloud.com/syuenn/vol2_ch4)

> [!CONNECTION]
> nc mikuprotect.chals.sekai.team 1337

## Handout

_(none)_

## Analysis

- **REFSEARCH LEAD (custom-VM pcode structure — methodology refs).** No VMProtect-specific ref in the library, but two workspace custom-VM solves give the right methodology for mapping a pcode VM so you can surgically patch it:
  - `reference/rev/locked-in/README.md` — recovering a custom stack-VM's **opcode set + dispatch + bytecode encoding** from the interpreter body (the `0x268000` `.text` region here is the VM). Enumerate the handler/dispatch table and how each pcode op maps to an action; that's the prerequisite to locating which pcode bytes drive the output `print`.
  - `reference/rev/bring-your-own-program/README.md` — analysing a custom bytecode emulator's instruction encoding + cache/handler structure. Use the same approach to find the exact pcode lane(s) that emit the sample's output string.
  - **Apply to this challenge:** the task is to patch ONLY the pcode bytes so the protected main prints the server's requested string, keeping execution flow + pcode lane identical. So: (1) devirt enough to find where output bytes/string-emit pcode lives, (2) compute the minimal pcode patch that swaps the printed string to the target while leaving control-flow ops and lane layout byte-identical, (3) do it per-round against `nc mikuprotect.chals.sekai.team 1337` (samples are server-delivered each round). Self-verify locally before submitting.
- Codex attempt `attempt-codex-01`: sandboxed Unicorn confirms the stable wrong output is `b'bRNE\x03\x1bhYDN\t\x10VTP\x10LZK\x10LZI\\\x0fV@\x10bRNE\n'`, i.e. the round-1 target XOR repeating mask `2f 3b 25 30` over the first 32 bytes. The main useful pcode/data lane is the high-tail read stream around `round1_sample.exe` file offset `0x26a941`; a later dispatcher example at `0x1400061c8` decodes `off=0x26a583` to target `0x1401e44ad` but is after the string output.
- Codex attempt `attempt-codex-01`: VM-section native exit-block patching can locally force all saved polymorphic samples to print the target, including shared-exit conditional chains, but the remote closes after round 1. Treat native `.x*` exit-block edits as validator-rejected; the remaining route is true pcode-only rotor immediate patching from the server hint.

- **NEXT-ATTEMPT FOCUS (codex-02) — pcode-only rotor-immediate patch; native edits are validator-REJECTED.** attempt-codex-01 built working Unicorn tooling + can patch the VM section to print any target LOCALLY across polymorphic samples, and nailed the core: **stable wrong output = `target XOR` a repeating 4-byte rotor key `2f 3b 25 30`** — output is just XOR-masked by a pcode rotor immediate. BUT the live server **closed the connection after receiving a native `.text`/`.x*` exit-block patch** → the validator enforces the "pcode/flow + pcode lane must stay the same" rule; native code edits are rejected. So DO NOT patch native code. The solve = **locate the `2f3b2530` rotor immediate inside the VM PCODE and patch ONLY that immediate** (so the XOR mask cancels and the emitted bytes equal the requested target), keeping execution flow + pcode lane byte-identical, per-round against `nc mikuprotect.chals.sekai.team 1337` (server sends a fresh sample + target each round). Reuse codex-01's Unicorn tooling/traces (don't rebuild). Self-verify a patched sample emits the exact target locally before submitting; PoW + round-1 already reachable.
- Codex attempt `attempt-codex-03`: the early `0x1401d1814` dword-decoded stack values at pcode offsets `0x1ee2d4/0x1ee2ea/0x1ee300/0x1ee316` are control-coupled, not a safe rotor patch surface. Even with propagated `rdi ^= decoded` key compensation across those four dwords, the sample crashes before output. The first output byte `0x62` is actually produced later around stack writes at counts `9661/9754/9823`; follow-up should start near pcode offsets `0x1ee4c1..0x1ee4d4` and build a rolling-key suffix re-encoder, because single-byte pcode mutations in the final/value/writer clusters did not reach `putchar`.
- Codex attempt `attempt-codex-02`: solved with a pcode-only rotor patcher. The four old rotor dwords map semantically as `0x8db4cbbf -> a`, `0x3bb7e401 -> b`, `0x8a508236 -> c`, `0x3bbedbff -> d`. For each fresh sample, trace to first `putchar`, find the first stack write of each old rotor, solve the encoded dword operand with angr, then XOR-reencode later pcode-section reads with the cumulative rotor delta. Restrict suffix rewrites to the VM pcode section; the live service accepted all 10 rounds and returned the flag.

## Dead ends

- Codex attempt `attempt-codex-03`: bounded pcode fuzzing of PUT1 final cluster `0x1ee63a..0x1ee668`, value cluster `0x1ee5dd..0x1ee5f3`, and writer slice `0x1ee5ef..0x1ee5f3` found no output-changing mutation that still reached `putchar`.
- Codex attempt `attempt-codex-02`: full-output-stream re-encoding over-touched later control/data and crashed after `b'Mi'`; first-output trace is the right scope. A locally-correct variant that also changed a `.rdata` dword was rejected by the remote after round 1, so non-pcode-section suffix writes are invalid.
