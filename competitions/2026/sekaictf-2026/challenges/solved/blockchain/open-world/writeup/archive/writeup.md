# Open World — Blockchain (227 pts)

**Flag:** `SEKAI{3Xp1or1ng-An-0pen-W0rld-15-FUN}`

## Challenge

> Jump into the TON =ω=

A TON blockchain challenge. The handout ships a self-contained Docker Compose stack running a local TON chain and a TypeScript server. Players connect over `nc` (port 1337), solve a PoW puzzle, and receive a fresh UUID session with:

- a pre-funded player wallet (v3r2, 1 TON initial balance),
- their own deployed `Challenge` contract,
- a proxied TON API v2 endpoint (`/instance/<uuid>/api/v2`).

**Connection info (live event):** `nc open-world.chals.sekai.team 1337`

## Recon

### Handout tree

```
blockchain_open-world/
├── contracts/
│   ├── Challenge.tolk       ← win condition lives here
│   ├── JettonMinter.tolk
│   ├── JettonWallet.tolk
│   ├── messages.tolk        ← opcode table
│   └── storage.tolk         ← struct layouts
├── sandbox/
│   ├── server.ts            ← nc PoW + session server
│   ├── localchain.ts        ← session lifecycle + shared TON client
│   └── deploy-challenge.ts  ← per-session Challenge deployment
├── compose.yml              ← one shared genesis + tonhttpapi for all sessions
└── Dockerfile
```

### Key constants (contracts)

| Constant | Value |
|---|---|
| `TOKEN_PRICE` | 2 TON per jetton |
| `FLAG_PRICE` | 100 jettons |
| `BUY_MINT_TON_AMOUNT` | 0.12 TON (gas for mint) |
| `remainingPlayerBonus` at deploy | 2 (from `deploy-challenge.ts`) |
| Player initial balance | 1 TON (compose `PLAYER_INITIAL_BALANCE`) |
| Challenge deploy value | 202 TON (compose `CHALLENGE_DEPLOY_VALUE`) |

### Win condition (`Challenge.tolk`)

`isSolved()` flips to `true` when the challenge contract receives a `TransferNotificationForRecipient` message from its own jetton wallet (`storage.wallet`) where:

- `msg.transferInitiator == storage.player` (the registered player wallet), and
- `msg.jettonAmount >= 100` (= `FLAG_PRICE`), and
- the forward payload contains opcode `0x13370005` (`Solve`).

This notification is triggered by the player sending `AskToTransfer(jettonAmount=100, recipient=challenge, forwardTonAmount>0, payload=Solve)` to their own jetton wallet.

### The funding gap

A `PlayerBonus` call mints `FLAG_PRICE / 2 = 50` jettons for free to the caller. Each challenge instance is deployed with `remainingPlayerBonus: 2n`, so at most two free calls are allowed per instance. However, the player starts with only 1 TON. Purchasing the remaining 50 jettons via `Buy(50)` costs:

$$50 \times 2 \text{ TON} + 0.12 \text{ TON} > 100 \text{ TON}$$

1 TON is nowhere near sufficient. The player is stuck at 50 jettons.

### Infrastructure observation

`compose.yml` runs a **single** `genesis` + `tonhttpapi` container for the whole challenge service — all UUID sessions share one blockchain. `localchain.ts` confirms a single `sharedTonClient` pointing at `http://tonhttpapi:8081/api/v2`. Each session creates its own challenge contract on this shared chain but there is no per-session chain isolation.

## Vulnerability / key insight

**Cross-UUID shared-chain economy.** The server deploys multiple logically isolated challenge instances (one per UUID), but they all exist on the same local TON blockchain. TON coin flows freely across all wallets on that chain, regardless of which UUID "owns" them.

This creates an exploitable economic bridge:

1. The `Sell` operation pays out real TON from a challenge contract's balance. Every challenge contract arrives with ~202 TON of deployment funds.
2. Bonus jettons are free (50 per `PlayerBonus` call). Selling them converts free jettons into real on-chain TON.
3. The earned TON can be sent as a plain TON transfer to **any other wallet on the same chain** — including a target player's wallet from a different UUID session.

This pattern is a blockchain-specific variant of the general **"shared resource cross-session leakage"** bug class: the isolation is at the application layer (separate contracts per UUID) but the underlying resource layer (the TON chain itself) is shared. An attacker who controls two sessions can funnel resources from one into the other.

The general lesson: when a CTF challenge spins per-player instances on a shared blockchain (all speaking to the same node), any mechanism that converts a "free" in-game resource to the chain's native token is a cross-session funding channel.

## Exploitation

### Step-by-step

**Step 1 — Request a target session.**
Connect to the nc server, solve PoW, receive uuid, challenge address, api endpoint, wallet seed + id.

**Step 2 — Claim one `PlayerBonus` on the target session.**
Send a message to the target challenge contract with opcode `0x13370002` (`PlayerBonus`). The contract mints 50 jettons to the player's jetton wallet. The target now has 50 jettons but needs 100.

**Step 3 — Request a donor session.**
Open a second connection to the same server, solve another PoW, receive a distinct uuid/challenge/wallet — but critically, the same API endpoint pointing to the same chain.

**Step 4 — Claim one `PlayerBonus` on the donor session.**
The donor's challenge contract mints 50 donor-jettons to the donor's jetton wallet.

**Step 5 — Donor sells 50 jettons for TON.**
Send `AskToTransfer(jettonAmount=50, recipient=donorChallenge, forwardTonAmount>0, payload=Sell)` from the donor's jetton wallet to the donor challenge contract. The `Sell` handler pays out $50 \times 2 = 100$ TON from the donor challenge's on-chain balance to `msg.transferInitiator` (the donor wallet). The donor wallet now holds ~100 TON on the shared chain.

**Step 6 — Donor transfers 100 TON to target player.**
A plain TON transfer: `donor_wallet → target_player_wallet, value=100 TON`. This succeeds because both wallets are on the same blockchain.

**Step 7 — Target buys 50 more jettons.**
Send `Buy(amount=50)` to the target challenge with `value ≥ 100.12 TON`. The challenge mints 50 more jettons to the target player. Target now holds 100 jettons.

**Step 8 — Target transfers 100 jettons with `Solve` payload.**
Send `AskToTransfer(jettonAmount=100, recipient=targetChallenge, forwardTonAmount=0.02 TON, payload=Solve(0x13370005))` from the target player's jetton wallet. The transfer flows:

```
player_jetton_wallet --[InternalTransferStep]--> challenge_jetton_wallet
                     --[TransferNotification(transferInitiator=player, jettonAmount=100, Solve)]--> challenge
```

The challenge verifies `transferInitiator == storage.player` and `jettonAmount >= 100`, sets `isSolved = true`.

**Step 9 — Request the flag.**
Connect to nc again with `flag` + target uuid. Server calls `isSolved()`, which returns true, and emits the flag.

### Solve script

```javascript
// solve/attempt-codex-01/solve_open_world.js
// Usage:
//   node solve_open_world.js --host HOST --port PORT [--tls] [--nonce N]
// Environment overrides: OPEN_WORLD_HOST, OPEN_WORLD_PORT, OPEN_WORLD_TLS, VERIFY_NONCE
```

Full script at `solve/attempt-codex-01/solve_open_world.js` (also copied to `writeup/submission/solve/`). Key sections:

**Session setup — PoW + credential extraction:**
```javascript
async function requestSession(host, port, useTls, timeoutMs) {
  // Exchanges 'new', solves sha256 PoW, parses uuid / challenge / apiV2 / walletId / seed
}
```

**Donor funding path (lines 340–405):**
```javascript
// spin up donor session
const donor = await requestSession(args.host, args.port, args.tls, args.timeoutMs);
// donor claims PlayerBonus -> 50 donor-jettons
// donor sells -> ~100 TON
// donor transfers 100 TON to target player
// target calls Buy(50) -> 100 target-jettons
```

**Solve trigger (lines 536–553):**
```javascript
await sendWalletMessage(wallet, sender, {
  to: playerJetton,
  value: toNano('0.20'),
  bounce: true,
  body: transferSolveBody(challenge, player),   // AskToTransfer + Solve opcode
});
// polls isSolved() until true
```

**Flag retrieval:**
```javascript
const { flag } = await requestFlag(host, port, useTls, session.uuid, args.timeoutMs);
console.log(`FLAG=${flag}`);
```

**Live verification run:**

- Target UUID: `962e48a8-34b7-42ea-b145-a9bed3808485`
- Donor UUID: `a9ddcd20-6edd-467d-98a8-6803850aeacf`
- Nonce: `LIVE10-1782570548`

**Manual nonce-gated re-run (self-verification):**

- Target UUID: `3b49a10e-bab9-49f8-9e15-d540570f1359`
- Donor UUID: `c3e57e2c-5e88-46a0-a109-e3d16be3510a`
- Nonce: `MANUALVERIFY-1782570663`

Both runs produced `SEKAI{3Xp1or1ng-An-0pen-W0rld-15-FUN}`.

## Flag + lesson

`SEKAI{3Xp1or1ng-An-0pen-W0rld-15-FUN}`

The challenge deploys per-player contract instances for logical isolation, but every instance lives on a single shared local TON chain. The `Sell` opcode converts free bonus jettons (worth 0 real cost) into genuine on-chain TON coin by draining the challenge contract's pre-loaded 202-TON deployment balance. Because all player wallets coexist on the same chain, a simple TON transfer bridges the economic gap between a "donor" instance and the target instance. The lesson: **shared-blockchain CTF infra is never instance-isolated** — any mechanism that turns in-game tokens into native coin creates a cross-session funding channel. When analysing TON/EVM/Solana CTF challenges, always ask whether the `nc` server is spawning chains or just contracts.
