# Crypto Wallet (FortID CTF 2026) — Reverse Engineering Report

**State: not solved; flag is not yet recovered.** There is no remote service or provided mnemonic; all findings are from the local APK. See [full analysis](../script/analysis.md) and [candidate checker](../solver/solve.py).

## What we extracted

1. Decompiled `challenge/crypto_wallet.apk` with jadx to identify `com.fortid.cryptowallet.MainActivity.z`.
2. The program converts its 12 entered words to four what3words-style addresses (`///a.b.c`). The native verifier supplies target GPS coordinates for four airports (LAX, ORD, MSP, JFK).
3. The apparently important geolocation validation is a decoy in this build: `PendingPartnershipVicinityService.checkObjectVicinity` always returns `true`, so `hasPerfectMatching` also always succeeds.
4. All 12 words still must be BIP39 English words with a valid checksum. The SHA-512 PBKDF2 seed is used to derive Ethereum key `m/44'/60'/0'/0/0`.
5. Its derived public address must equal `0xdc7d8b278af5f31fed5fe68f50be6d02404fb522`.
6. The key then decrypts AES-GCM with `key = SHA256(private_key || b'FortID/cryptocurrency-wallet/flag/v1')`, nonce `NaY6LHeKYbf9abvi`, AAD `wallet-recovery`, and ciphertext+tag `7ue/WCpa19Wp+mKFu1PHsuTknMRzHqRamlwGVXWJCmMw7smZ/9PzoWkhi80Ezgs9tQ==`.

## Local test

Run from the challenge root:

```bash
python3 solver/solve.py --check-common
python3 solver/solve.py --mnemonic 'abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about'
python3 solver/solve.py --candidates script/candidates.txt
```

The standard BIP39 test phrase derives `0x9858effd232b4033e47d90003d41ec34ecaeda94` through the APK's path; this matches a known public test vector, but is **not** the target address. 2,191 common/repetitive mnemonics and 408 airport-code-derived candidates did not match.

## Blocking point

The full seed phrase, private key, or a **genuinely constrained and small** candidate space is necessary for flag recovery. The public Ethereum address does not reveal the BIP32 private key, and AES-GCM ciphertext cannot be decrypted without it. In principle, the GPS coordinates hint at four what3words triplets, but the only geolocation checker within the shipped APK is a stub that imposes no actual constraint.

**No flag has been verified.** Do not treat this document or the solver as a completed exploit.

## Further negative results

- `script/repeat_search.py` exhaustively checked all 262,144 checksum-valid English BIP39 mnemonics with the first eleven words repeated. No matching Ethereum address.
- All eight 12-word English test vectors in Trezor's official BIP39 test collection also failed to match.
- Exact LAX/JFK coordinates are public airport reference points (not evidence of unique what3words cells).
- what3words' official coordinate conversion requires authorized API access. No proof establishes that the mnemonic's groups of three words correspond to those airports; the APK returns `true` from every geospatial lookup.
- Correct contest flag prefix according to organizers is `FortID{...}`. **There is still no flag**.

**Competition note:** Official FortID CTF 2026 rules forbid generative-AI assistance during the event. Follow organizer rules if participating in the official competition.

## Targeted follow-up (no writeups consulted)

- Audited APK contents (single DEX, two JNI binaries, single BIP39 wordlist asset) and verified the JNI return order: ORD, LAX, MSP, JFK. The geolocation checker is always true, so GPS provides no usable constraint inside the APK.
- Verified the target address is empty on Ethereum mainnet, with no transaction signatures to exploit.
- Added a reusable `script/triplet_search.py` that combines four sets of BIP39-compatible, location-derived what3words triples, checks the 12-word BIP39 checksum before key derivation, tries all orderings if desired, and invokes the real decryption path on matching address.
- Its `--self-test` successfully recovers the standard BIP39 test mnemonic against the corresponding test Ethereum address.
- Unresolved input: a reliable list of candidate 3-word addresses geographically near each of the four airports. Without this or another leak, the recovery problem remains cryptographically underconstrained.

## Real offline what3words candidates recovered (no challenge writeups)

A working compatible archived WhatFreeWords Python implementation was obtained from `https://cryptome.org/2021/04/whatfreewords-py.tar.gz`. Three independent published coordinates matched the official what3words words exactly. Using it, `script/generate_pools.py` enumerated every 3m square within 900m of the native coordinates (6m safety margin) and retained those having all 3 words in the APK's BIP39 dictionary. This yielded 13,987 triples for ORD, 14,234 for LAX, 14,167 for MSP, 14,111 for JFK. Their candidate pools are `script/{ord,lax,msp,jfk}.txt`.

A proximity-biased brute force searched 3,840,000 12-word combinations across 24 airport orderings using the 20 nearest triples per airport, then 6,250,000 additional combinations (with overlap) using the 50 nearest triples in native order. Neither produced the target wallet. For all candidates in the full radius, even a fixed airport order would leave ~2.49 × 10^15 checksum-valid 12-word phrases. The geolocation-checker stub means there is no further proximity oracle in the APK.

Related scripts: `script/generate_pools.py`, `script/nearest_pools.py`, `script/parallel_nearest_search.py`, `script/triplet_search.py`. Logs: `script/search_nearest20_allorders.log` and `script/search_nearest50_original_order.log`.

**Flag status: not recovered, not verified.** No flag claim or `flag.txt` is produced.

## Newly discovered BIP39 validation bug (direct APK analysis)

`MainActivity.z` silently ignores mnemonic words absent from the embedded BIP39 list, allowing a list of 12 strings with fewer than 12 recognized words to pass the app-specific checksum. Proof of concept: `python3 script/bip39_filter_bug.py` reports an accepted app checksum and a rejected strict BIP39 phrase. The app's *later* PBKDF2 operation still hashes all twelve original words, and its Ethereum-address comparison still prevents unlocking the flag.

Additional searches in the workspace report no match for 3,840,000 nearest-triplet combinations in all 24 orderings or 6,250,000 combinations using 50 nearest triples in the native order.

The full 900m BIP39-compatible geographic search itself would be around 39.8 quadrillion four-group candidate phrases (about 2.49 quadrillion checksum-valid), so exhaustive search is not practical. No writeups were used.

## Latest direct APK exploration: broader recovery phrases

The original solver's strict BIP39 rejection was too narrow: the APK can accept 12 lowercase words even when some are not BIP39 words. `solver/solve.py` has now been corrected to match this behavior. Independent validation matched 2,000 randomized cases.

The direct what3words values at the native airport coordinates (ORD `slick.agent.across`, LAX `ridge.combining.liability`, MSP `sock.photo.corner`, JFK `happy.rested.water`) fail the APK checksum in all 24 permutations.

A new geographic search using non-BIP39 words has finished two runs: 3,840,000 candidate phrases (20 closest per airport, all 24 orders) and 6,250,000 phrases (50 closest, native order), with zero address matches. The full 2,048-word embedded list matches standard BIP39 without alteration. Development-wallet test mnemonics and 171 certificate/domain-derived test entropies also failed.

New scripts: `script/check_center_words.py`, `script/generate_nearest_anywords.py`, `script/search_anywords.py`, `script/check_dev_mnemonics.py`. Full details and results in `script/analysis.md`.

**There is still no recovered or authenticated FortID flag.** No writeup was used.

## Formal selection rule and counterexamples

See `script/selection_rule.md` for the four-triplet geospatial perfect-matching rule, BIP39/buggy-checksum behavior, Ethereum address derivation, and strict 900m pool sizes. Run `python3 script/selection_rule.py` to independently validate two *different* 12-word phrases meeting all location and checksum conditions but *not* the target wallet. These counterexamples show the rule alone cannot uniquely identify the recovery seed. The actual APK's geolocation service returns true unconditionally; therefore the 900m predicate is only author-intended, not enforced by the shipped version.

## Additional thematic geospatial searches

An independent clue hypothesis checked whether each what3words triplet begins with its airport's IATA code (ORD, LAX, MSP, JFK). Scanning ~1.15 million cells found ORD 17, MSP 124, JFK 1, but LAX 0 matching triples, falsifying this exact pattern.

I also searched sets of BIP39-compatible what3words triplets that include one of `flight`, `proof` or `secret` near **all four** airports, in the native order. The runs completed respectively 3,876,880, 5,165,160 and 7,876,542 combinations, deriving over 1 million checksum-valid wallets in total. **No match**.

These are educated heuristics only, not constraints from the APK. Exhaustive geospatial brute force would still take many millennia on the observed host. Verified flag remains unavailable.

## Reproducible solve-feasibility assessment

See `script/feasibility_report.md` for detailed independent analysis (no challenge writeups). A complete 30-meter brute-force search of all 24 airport assignments finished: 650,496 BIP39-geographic candidate phrases, 40,639 checksum valid, no matching wallet. Estimated full 900m BIP39 search requires ~45,600 years at current measured CPU rate for a single order (not a fundamental cryptographic bound).

Proved the pipeline can solve a *constructed* wallet if the first word of each what3words triple is provided: run `python3 script/hint_solver.py --self-test`. It recovers the synthetic phrase in 0.66s after 15,267 combinations / 971 full wallet derivations. This is **not** the challenge seed or flag.

APK Signing Block metadata is normal v2/Gradle dependency metadata/padding, and the native x86_64/arm64 geographic constants are identical. Status remains unsolved.

## Shared-coordinate-offset hypothesis

Added `script/shared_offset_rule.py` to test whether the author used the *same signed East/North displacement* from the four native airport reference coordinates. The complete 900m circle was sampled on an integer 1m lattice: 2,544,569 displacements, 17 with four entirely BIP39-compatible what3words triplets; 288 distinct ordered candidate phrases, of which 22 passed the checksum. None generated the target Ethereum wallet. A 3m lattice also found no match. This rules out the tested discrete shared-offset hypotheses, not arbitrary hidden offset generation. No challenge writeups were consulted. **Flag still unrecovered.**
