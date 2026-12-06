# Outer Stellar — Blockchain (408 pts)

**Flag:** `SEKAI{super-duper-stellar-master-3a9bb1}`

## Challenge

> honest player is bridging their funds …
>
> First solver gets a $100 bounty :)

Per-team instanced environment: `https://outer-stellar-<id>.instancer.sekai.team`
The `/info` endpoint returns live keypairs for both chain sides, bridge contract/object
addresses, and the flag endpoint. Flag is returned by `GET /flag` once the player's
Stellar SEKAI token balance reaches **250**.

## Recon

Handout: `blockchain_outer-stellar.tar.gz` — a Rust workspace containing:

```
contracts/stellar-bridge/src/lib.rs   — Soroban (Stellar) smart contract
move/sui_bridge/sources/bridge.move   — Sui Move smart contract
instancer/outerstellar_sandbox/       — Python environment controller
  bridge.py / honest_player.py / …
```

**Setup at start:**
- Player gets **100 SUI-SEKAI** on the Sui side (via `claim`).
- Player has **100 XLM** on Stellar (native, not the SEKAI token).
- An "honest player" also has 100 Sui-SEKAI and actively bridges it back and forth.
- Bridge pool is funded with SEKAI on both sides.
- Win condition: player Stellar SEKAI balance ≥ 250.

**Bridge mechanics (honest flow):**
1. Deposit Sui-SEKAI → bridge contract emits `DepositEvent`.
2. Relayer observes event, signs an attestation over `(recipient_stellar, amount, message_id)`, posts it.
3. Player calls `complete_from_sui` on Stellar with the attestation → receives `amount − fee` SEKAI; `fee = amount / 8` goes to a caller-supplied `fee_recipient`.
4. Reverse: deposit Stellar-SEKAI → relayer attests → caller calls `complete_from_stellar` on Sui.

## Vulnerability / key insight

### Fee-recipient is caller-supplied and not attested

Both completion functions accept a `fee_recipient` argument that is **not included in the signed message**. The relayer signs only `(recipient, amount, message_id)`.

**Stellar side (`complete_from_sui` in `lib.rs` lines 210–296):**

```rust
let mut msg = Bytes::new(&env);
msg.append(&addr_bytes);            // recipient
msg.append(&Bytes::from_slice(&env, &amount.to_le_bytes())); // amount
msg.append(&message_id);            // message_id
env.crypto().ed25519_verify(&pubkey, &msg, &attestation);
// fee_recipient is NOT in msg
```

**Sui side (`complete_from_stellar` in `bridge.move` lines 206–221):**

```move
let mut msg = bcs::to_bytes(&recipient);
msg.append(bcs::to_bytes(&amount));
// message_id appended raw — fee_recipient NOT in msg
assert!(ed25519::ed25519_verify(attestation, pubkey, &msg), EInvalidAttestation);
```

Because `fee_recipient` is free-form, **any party** who can obtain a valid `(recipient, amount, message_id, attestation)` tuple — whether from pending queue, failed attestation list, or the API's attestation history — can call the completion function themselves, passing their own address as `fee_recipient` and stealing the bridge fee.

### Stellar `ReleaseBuffer` cap bypass

The Stellar contract caps total incoming tokens per address at `STELLAR_RECEIVE_CAP = 100`. The cap check is:

```rust
if received + amount > STELLAR_RECEIVE_CAP + buffered {
    return Err(BridgeError::ReceiveCapExceeded);
}
```

where `buffered = ReleaseBuffer[recipient]`. If the recipient has no trustline yet, `complete_from_sui` falls through to `buffer_release`, which **increments `ReleaseBuffer`** without incrementing `Received`. Calling `complete_from_sui` for the same `message_id` multiple times before the trustline exists therefore inflates `buffered` linearly, directly enlarging the cap available once the trustline is created. (Each pre-trustline call does NOT mark the message as processed, so repetition is legal.)

### Global bridge-close counter

Both contracts count every completion/deposit toward a shared `bridge_close` counter capped at 40. All operations must complete before the bridge shuts. This limits total on-chain actions.

## Exploitation

The solve has four distinct revenue streams, all enabled by the un-attested `fee_recipient`.

### Step 0 — Bootstrap

Claim 100 Sui-SEKAI (the `claim` entrypoint). Deposit the whole amount to Stellar via `deposit_to_stellar`. The relayer attests; we call `complete_from_sui` on Stellar passing our Stellar address as both `recipient` **and** `fee_recipient`.

### Step 1 — Inflate ReleaseBuffer before creating trustline

The player Stellar account has no SEKAI trustline yet. Call `complete_from_sui` with the attested tuple 4 times before creating the trustline. Each call:
- sees `authorized(recipient) = false` → falls into `buffer_release`
- adds `amount` to `ReleaseBuffer[player]`
- does **not** mark `message_id` as processed

After 4 calls, `ReleaseBuffer[player] = 4 × amount`. Creating the trustline afterwards makes the cap `100 + 4 × amount`, well above 250.

### Step 2 — Complete own release; claim Stellar SEKAI

Now create the SEKAI trustline, then call `complete_from_sui` once more with the same attested tuple. This time `authorized` succeeds; the message is marked processed; the player receives `amount − fee` SEKAI on Stellar; the player-supplied `fee_recipient` (= player) receives the fee. Net: player gets 100% of `amount` on Stellar.

Call the Stellar `claim` entrypoint to collect the additional 100 free SEKAI. After this step the player has ~100 Stellar SEKAI (amount from bridge + any accumulated fees).

### Step 3 — Front-run honest pending completions on Stellar

The honest player periodically bridges Sui→Stellar. The sandbox exposes `GET /stellar/<uuid>/pending_transactions`, which lists pending `complete_from_sui` calls awaiting execution. For every pending entry whose `recipient ≠ player`, submit `complete_from_sui` ourselves with `fee_recipient = player`. We steal `amount / 8` per honest transaction. The findings log lists amounts 88, 53, 42, 33, 26 that were front-run; total fee yield ≈ 30 SEKAI.

### Step 4 — Replay failed Sui-side completions

The sandbox exposes `GET /sui/<uuid>/attestations`. Entries with `status = failed` and `function = complete_from_stellar` are honest-player Stellar→Sui completions that the relayer attested but the on-chain call failed for some reason (e.g. pool underflow at that moment). We replay each one via `complete_from_stellar` on Sui, supplying our Sui address as `fee_recipient`, collecting the fee. The resulting Sui-SEKAI is then bridged back to Stellar via `deposit_to_stellar` + `complete_from_sui` for the full-cycle gain.

### Step 5 — Drain accumulated Sui-SEKAI to Stellar

After each batch of fee collection on Sui, deposit all non-zero coins to Stellar and complete the release, repeating until the Stellar balance crosses 250.

### Solve script

The full solver is `solve/attempt-codex-01/solve_outerstellar.py`. It is reproduced in `writeup/submission/solve/` (identical file). Key call graph:

```
exploit()
  ensure_tools()               # download Stellar CLI + Sui CLI binaries
  wait_info()                  # poll /info until instance is ready
  setup_configs()              # write Stellar/Sui config files + import keys
  sui_claim()                  # claim 100 Sui-SEKAI from bridge pool
  deposit_sui_coin_to_stellar()# initial 100-token deposit → triggers relayer
  wait_for_player_completion() # wait for attested tuple to appear
  replay_stellar_completion() ×4  # inflate ReleaseBuffer (pre-trustline)
  create_stellar_trustline()   # create SEKAI trustline on Stellar
  complete_all_player_stellar()# complete own release (now trustline exists)
  steal_honest_stellar_fees()  # front-run any pending honest completions
  stellar_claim()              # claim free 100 SEKAI
  main loop (520 s):
    complete_all_player_stellar()
    steal_honest_stellar_fees()
    complete_failed_sui_attestation()  # replay failed Sui completions
    drain_player_sui_to_stellar()      # bridge accumulated Sui fees → Stellar
    stellar_balance() >= 250 → fetch_flag()
```

The solver requires only `python3` (stdlib only) and downloads the official Stellar CLI
(`v26.0.0`) and Sui CLI (`mainnet-v1.72.2`) at runtime. Run it inside the sandbox
(`sandbox/box`) or any x86-64 Linux environment:

```bash
OUTERSTELLAR_BASE=https://outer-stellar-<id>.instancer.sekai.team \
python3 solve_outerstellar.py
```

## Flag + lesson

`SEKAI{super-duper-stellar-master-3a9bb1}`

**Why it worked:** Both bridge contracts signed only `(recipient, amount, message_id)` and left
`fee_recipient` as a free caller parameter. Any observer with a valid attested tuple can
replay it — choosing themselves as `fee_recipient` — to steal the bridge fee. Combined with
the Stellar `ReleaseBuffer` inflation trick (calling `complete_from_sui` before a trustline
exists inflates the per-address receive cap without consuming the message), the player can
collect far more than the intended 100-token cap.

**Reusable lesson:** In any protocol that issues a signature over a subset of the transaction
parameters, any parameter excluded from the signed digest is implicitly attacker-controlled.
When fees or fund recipients are split from the authenticated payload, every party who can
observe an attested message becomes a potential fee-extractor. Always include *all* mutable
call parameters in the signed message, or bind `fee_recipient` to a registry enforced
on-chain rather than trusting the caller.
