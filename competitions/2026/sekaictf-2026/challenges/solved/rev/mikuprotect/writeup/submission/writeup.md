# mikuprotect — Reverse

**Flag:** `SEKAI{th3_fl4g_1s_th3_l1c3n5e3_w3_b4nn3d_al0ng_th3_w4y_https://imgur.com/a/HdsvLu3}`

## 1. Solve script

`writeup/submission/solve/solve_remote_pcode.py` — the 10-round remote driver.
Supporting modules in the same folder: `pcode_rotor_patch_generic.py`, `solve_operand_angr.py`, `emu_sample.py`.

## 2. TL;DR (≤100 words)

Each sample's output is XOR-masked by four 32-bit rotor-seed immediates embedded in the VM pcode section (not native code). The server hints the desired seed values per round. We Unicorn-trace each fresh sample to first `putchar`, locate which pcode reads feed the four known old-seed stack writes, then use angr (concrete snapshot + symbolic bitvector over the raw pcode dword) to invert the decode and compute the correct re-encoded dword. Suffix pcode reads are XOR-adjusted by the cumulative delta. Patched binaries are verified locally before sending; all 10 rounds cleared.

## 3. Model + time

Codex / GPT-5.5 (`attempt-codex-02`), building on Unicorn tooling from `attempt-codex-01` (also GPT-5.5). Total wall-clock: approximately 8 hours across two Codex sessions (codex-01 ~4 h exploring native-patch dead ends and building `emu_sample.py`; codex-02 ~4 h building the pcode-only rotor patcher and clearing the live server).

## 4. Steering / prompts

Human steering after codex-01 got stuck:

> "Native .text/.x* exit-block patches are validator-REJECTED (server closes after round 1). DO NOT patch native code. The solve = locate the `2f3b2530` rotor immediate inside the VM PCODE and patch ONLY that immediate, keeping execution flow + pcode lane byte-identical. Reuse codex-01's Unicorn tooling. Self-verify locally before submitting."

That single handoff prompt (injected as the codex-02 session brief) was the only steering; codex-02 then designed and implemented the angr symbolic-inversion approach autonomously.
