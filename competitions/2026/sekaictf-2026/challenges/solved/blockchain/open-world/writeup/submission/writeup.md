# Open World — Blockchain

**Flag:** `SEKAI{3Xp1or1ng-An-0pen-W0rld-15-FUN}`

## 1. Solve script

`writeup/submission/solve/solve_open_world.js` (Node.js, uses `@ton/core` / `@ton/ton` / `@ton/crypto`).

Run: `node solve_open_world.js --host HOST --port 1337`

## 2. TL;DR (≤100 words)

Every UUID session shares the same local TON chain. Each challenge instance is pre-funded with ~202 TON and grants a free 50-jetton `PlayerBonus`. Solving requires transferring 100 jettons to the challenge with a `Solve` payload, but players start with only 1 TON — too little to buy the missing 50. The fix: open a "donor" UUID, claim its free 50 bonus jettons, sell them for 100 TON via the `Sell` opcode (paid from the donor challenge's deployment funds), transfer that 100 TON to the target player on the shared chain, then `Buy(50)` + `Solve`.

## 3. Model + time

**gpt-5.5** (OpenAI Codex, blockchain specialist), single attempt (`attempt-codex-01`). Wall-clock approximately 30–45 minutes (one autonomous session from triage through self-verified flag).

## 4. Steering / prompts

None — fully autonomous. The Codex session was dispatched by `toolkit/launch` with the standard blockchain-specialist harness. No human steering during the solve loop.
