# blockchain — playbook (EVM / smart-contract, + Solana)

> `source sandbox/env.sh` first. NEVER touch the platform — only the challenge's own RPC/contract. Most
> chal endpoints give an RPC URL + a "are you solved?" check. Self-verify via MCP `verify_flag`. Flag: `SEKAI{...}`.

## Toolchain
- **Foundry** (`forge`/`cast`/`anvil`): the workhorse. `cast call`/`cast send` to interact; `forge script`
  for the exploit tx; `anvil --fork-url <rpc>` to fork & rehearse locally before touching the live chal node.
- **Analysis**: `slither` (+ `slither-mcp`, telemetry OFF) for vuln detection on source; `heimdall-rs` /
  `evmole` to decompile/recover ABI from bytecode-only; `crytic-compile` to build artifacts.
- **Fuzz / verify**: `medusa` + `echidna` (property fuzzing), `halmos` (symbolic), `ityfuzz` (on-demand).
  `halmos` is in the unified **`.venv`** (`pip install halmos==0.3.3`); `z3-solver` is pinned to
  `4.12.6.0` for halmos compatibility — invoke as `.venv/bin/halmos`, verified 2026-07.
- **Solana**: `sol-ctf-framework` (on-demand).

## Attack catalog
reentrancy, `delegatecall`/storage-collision, `tx.origin` auth, unchecked return, integer issues (pre-0.8),
uninitialized proxy, `selfdestruct` force-feed, signature replay / missing nonce, price-oracle manipulation
(flash-loan style), access-control gaps, `ecrecover` malleability, weak on-chain "randomness" (blockhash).

## Method
1. Read the `Setup`/challenge contract + the win condition (usually `isSolved()`/`flag()`). 2. `slither` the
source; if bytecode-only, `heimdall`/`evmole`. 3. Fork with anvil, write the exploit as a `forge script`,
rehearse. 4. Fire against the live chal RPC; satisfy the win condition; pull the flag from the chal handler.
