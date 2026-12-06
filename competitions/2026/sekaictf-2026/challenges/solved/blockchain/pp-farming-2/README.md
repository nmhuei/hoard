# PP Farming 2  ·  blockchain · 500 pts

## Challenge

I fixed the issue. I think...

> [!NOTE]
> Use the **pp-farming (1) flag** to decrypt the attachment (`blockchain_pp-farming-2.zip` is AES-encrypted, 7z method 99). First solver gets a $100 bounty.

> [!CONNECTION]
> Live instance (operator-launched 2026-06-28, ~14 min TTL — re-launch as needed):
> - RPC (main) HTTP: `https://eth.chals.sekai.team/oMvpDPQcQijlGrHSFQcaoXaS/main`
> - RPC (main) WS: `wss://eth.chals.sekai.team/oMvpDPQcQijlGrHSFQcaoXaS/main/ws`
> - Player private key: `e96baaa10aebdadf3872450bd14fee17f195cf74dd6514eca95fc95ea6d4e534`
> - Target contract `PerformancePointATM`: `0x9dEF37ada842e0B7D61F3ADb0b0F0de38C52440b`
> - Win condition (pp-farming lineage): make `isSolved()` return `true`; instancer reveals the flag on its UI.

## Handout

- `blockchain_pp-farming-2.zip`  *(AES-encrypted; password = pp-farming-1 flag — pending operator)*

## Analysis

- **Baseline (pp-farming-1, SOLVED):** classic reentrancy — `withdrawPP()` did `msg.sender.call{value: score}("")` BEFORE zeroing `scores[msg.sender]`, and `isSolved()` returns `address(this).balance == 0`. Exploit: reentrant withdraw drains the ATM balance to 0.
- **This challenge ("I fixed the issue. I think..."):** the patched `PerformancePointATM.sol` (encrypted in the handout) almost certainly closed the naive reentrancy (CEI reorder or a `nonReentrant` guard) but left a subtler way to force `address(this).balance == 0`. Angles once source decrypts: (a) incomplete CEI / read-only or cross-function reentrancy via `donatePP`/`receive`; (b) accounting/overflow bug letting `withdrawPP` pay out more than deposited; (c) `selfdestruct`-funded balance vs accounting mismatch; (d) any path zeroing balance without honest withdrawal.
- **Tooling:** Foundry (`cast`/`forge`) against the live RPC with the player key; `mcp__slither__*` on the decrypted `.sol`; diff vs the solved pp-farming-1 source at `challenges/solved/blockchain/pp-farming/handout/`. Verify on a local anvil fork, then fire at the live target and read `isSolved()`.
- **Source not required — decompile the live bytecode (ground truth).** heimdall + slither on the on-chain runtime bytecode gives a readable patched contract; no need for the AES zip password. A brief live window is enough to snapshot bytecode (it persists locally); then develop+verify the exploit offline on a local anvil, fire in a 2nd window.

## Dead ends

- **Offline source decryption is impossible (claude attempt-01).** Handout `.sol` files are empty placeholders; real source is in the AES-encrypted (7z method 99) zip whose password = the **pp-farming-1 flag**. pp-farming-1 was an instancer-revealed/auto-credit solve — its flag was **never captured locally** (`meta.yml flag:""`, blank STATUS row). Flag-strength AES password ⇒ not brute-forceable. → can only get source via the live instance (decompile) or the operator handing over the pp-farming-1 flag.
- **Live instance expired (claude attempt-01).** RPC `.../oMvpDPQcQijlGrHSFQcaoXaS/main` → `-32602 invalid rpc url, instance not found` (operator-launched ~14 min TTL). Needs operator relaunch before any on-chain step.
