# Crypto Wallet CTF — feasibility findings from original APK (no writeups)

Status: NOT SOLVED. This document analyzes whether a participant can feasibly
recover a *real* private key/flag from the published APK, without an external
low-entropy hint or author-only knowledge. The 2 solve count in metadata
does not establish how those accounts obtained the flag.

## Confirmed facts

- APK SHA-256: `77806c2604613ee435a5d77841d5f2968da638f8ccb87d329fd9d0642f685236`.
- 12 words; 4 what3words triples; four target airport coordinates (ORD, LAX, MSP, JFK).
- Native `hasPerfectMatching` enumerates 24 permutations; order is arbitrary.
- Published Java class `PendingPartnershipVicinityService` **always returns true**.
  Thus the `900` radius argument is *unused* in actual validation.
- The app verifies a 12-word phrase with a *buggy* checksum, silently dropping
  words absent from the 2,048-word list. It then derives Ethereum address via
  BIP39 PBKDF2 + BIP32 m/44'/60'/0'/0/0 and checks a hard-coded 160-bit address
  `0xdc7d8b278af5f31fed5fe68f50be6d02404fb522`.
- Only the corresponding HD private key unlocks AES-256-GCM authenticated flag
  ciphertext. This is the true cryptographic verification constraint.

## Original 900m radius constraints (even if enforced)

Offline what3words reverse implementation was independently validated with
known public examples and used to enumerate the 900m neighborhoods.
Counts of geographic squares whose **three words all belong to BIP39**:

| Airport | 900m pool | 30m pool |
| --- | ---: | ---: |
| ORD | 13,818 | 14 |
| LAX | 14,039 | 11 |
| MSP | 13,982 | 16 |
| JFK | 13,921 | 11 |

- 900m product for one fixed group assignment:
  `37,759,053,002,146,644` possible 12-word concatenations.
- Approximately `2,359,940,812,634,165` pass 12-word BIP39 checksum.
- All 24 possible group orderings multiply cost by 24.
- The above assumes all 12 words **are BIP39 words**; actual buggy app
  allows non-BIP39 words and the full state space is even larger.

The correct key is an *unknown member* of the above key space, and Ethereum
address matching supplies only a one-way filter. Nothing in the APK lets you
reconstruct that key without testing candidates or knowing extra information.

## Empirical runtime

Executed `script/radius_search.py --radius 30 --workers 8`:

- All 24 airport permutations.
- 650,496 candidate combinations.
- 40,639 BIP39 checksum-passing phrases fully derived and address-checked.
- Result: NO target key, completed in ~24.8s.
- Rate: roughly 1,639 full BIP32/address checks/s on this host.

Extrapolating this *actual measured rate* to a 900m exhaustive attack:

- 900m, fixed group order: ~45,600 years.
- 900m, all 24 permutations: ~1.1 million years.

This is an estimate based on the local CPU implementation, **not** a theoretical
lower bound (specialized GPU/hardware can change rate), but the gap is so large
that ordinary brute force is not a practical solve path.

We also tested other rule hypotheses including airport-code initials, LAX
substitutes for X, repeating anchor words, themed words, nearest 20/50 triples,
and non-BIP39 accepted word combinations. None matched the target address.

A full 40m-radius search was initiated but manually halted before completion
because repeating/long-running runs were not an effective next step; DO NOT
claim a full exhaustive negative result for 40m.

## Appendix: signing block / architecture examination

The standard APK Signing Block contains these **documented** IDs:
- `0x7109871a`: APK Signature Scheme v2.
- `0x504b4453`: dependency metadata (Android Gradle plugin; encrypted/compressed by build tooling).
- `0x42726577`: all-zero verity alignment padding.

No abnormal signing block IDs, extra ZIP comments, or data after ZIP EOCD.
The 160 bytes of constant .rodata at offset 0x560 through 0x5ff,
containing all 4 GPS pairs and the 24-permutation table, match byte-for-byte
in x86_64 and arm64 binaries.

General format references (NOT challenge writeups):
- https://source.android.com/docs/security/features/apksigning/v2
- https://github.com/avast/apkverifier/blob/master/signingblock/signingblock.go

## Validated small-hint recovery route

Built `script/hint_solver.py` requiring the FIRST WORD of each actual
what3words triple, in airport-specific order. It searches every 900m
BIP39-compatible triplet with those known first words.

Example first words of a *SYNTHETIC, NOT REAL* mnemonic:
`soon honey chair snake` (ORD/LAX/MSP/JFK).

Remaining pools: ORD 14; LAX 13; MSP 25; JFK 11:
- 50,050 candidate 12-word phrases in the native airport order.
- ~3,128 would pass checksum on average.
- 24x factor if permutation/order is entirely unknown.

Executed `python3 script/hint_solver.py --self-test` and successfully
recovered the previously known *synthetic* BIP39 phrase
`soon mirror bronze honey indoor slide chair orange miss snake topic movie`
from only the 4 first-word hints, checking 15,267 candidates, including
971 full mnemonic derivations, in 0.66 seconds.

This proves the local offline geocoding/checksum/BIP32 search pipeline is
functioning: with a **legitimate entropy-reduction clue**, it can recover
a wallet. It does NOT prove the actual target mnemonic uses this clue.

## Minimal author fix / additional evidence needed

To make seed recovery **reliably solvable**, one can:
- Provide one real first word from each of the four what3words triples and
  specify whether the 4 triples must use the native airport order. The known
  900m radius plus those four hints will reduce the problem to a tractable
  number of candidate phrases.
- Or provide a specific deterministic seed-generation procedure whose input
  is available in the challenge (for example: publicly identified 3m square
  or a source-coded PRNG seed). An arbitrary unstated ranking/heuristic does
  not count as evidence.
- Or reduce allowable radius to ~30m **and actually enforce** the proximity
  with a functioning geo backend. Changing only the UI label or radius
  parameter in the current stub will have NO effect.

If the author already knows the intended phrase, they should test:
  `python3 solver/solve.py --mnemonic 'word1 ... word12'`
and confirm both the target address and an authenticated `FortID{...}` flag.
If this test does not succeed, the published challenge parameters or the
author's expected mnemonic are inconsistent.

No writeups or challenge solution spoilers were used. No flag has been verified.

## Additional reproducible negative tests

- `python3 script/rank_coupling.py`: seven rankings of 4 geographic BIP39 triples, all 24 orderings; 2,321,424 phrases, 145,656 full wallet derivations. None matched target (`script/rank_coupling.log`).
- `python3 script/shared_degree_offset.py`: common latitude/longitude **degree** shifts across all four airports. Scanned 3,067,285 points on a 1m-equator grid and 12,269,375 on a 0.5m-equator grid; no Ethereum target (`script/shared_degree_offset.log`).
- These falsify precisely the tested *discrete* deterministic selection rules, not all imaginable ways a seed could be selected inside the 900m circles. Because the actual APK does not enforce geography, no choice of heuristic has cryptographic authority unless it recreates the original private key.

## Exact grid-shift and derivation cross-check

- `script/shared_grid_offsets.py`: for any common integer 3m-square offset within 900m of all four target centers, only offset (97,233) yielded four entirely BIP39-compatible what3words triples. 24 orders, two checksum-valid mnemonic phrases, zero matching Ethereum addresses. See `script/shared_grid_offsets.log`.
- Three sample phrases passed an independent cryptographic derivation comparison using `mnemonic.Mnemonic.to_seed`, OpenSSL-backed `cryptography` secp256k1, and independent BIP32/HMAC-SHA512. Every child private key and Ethereum address agreed with `solver/solve.py` exactly. No evidence that our search was undermined by a faulty BIP32 derivation.
- `script/constant_entropy_hypotheses.py`: 13,340 distinct weak BIP39 entropy constructions from published challenge constants and conventional digest families were tested; zero matches. This does not exclude other low-entropy generators.
- Still no authenticated `FortID{...}` flag, original mnemonic, or private key. The APK merely validates a hidden key instead of embedding/revealing it, and its geographic checker is stubbed.

## New tests of accidental hidden seed/PRNG (APK only)

- Twelve hard-coded UI chart floats were investigated via `script/chart_phrase_probe.py` (242 checksum-passing derived phrases) and `script/chart_rank_rule.py` (691,488 airport-geospatial combinations; 43,480 BIP39 wallet checks). All negative. The chart has no observed data flow to the verification function.
- Tested seed integers 0..65,535 with `random.Random(seed)` selecting nearby all-BIP39 geospatial triples, across two pool rankings: 1,048,576 native-ordered mnemonic combinations with 65,598 checksum-valid wallet derivations; none matched target. Smaller seed ranges were tested with 64 generator draws and all 24 orderings; also negative.
- More importantly, tested a **different construction that admits non-BIP39 words**, matching APK's buggy checksum. `script/prng_coordinate_probe.py`: 0..65,535 Python PRNG seeds x 3 area-sampling strategies (polar disk, square, rejection disk) x 12 four-coordinate sets = 2,359,296 candidate phrases; 146,032 passed APK checksum and were checked against actual wallet; no match. These exact weak-PRNG models are ruled out but this is not a universal inference about the real generator.
- Additional validation of Java `String.format("%02x", Byte)` confirms correct two-character lowercase hex output even for negative signed bytes. No evidence of a cryptographic address-formatting mismatch.
- Continued status: **unrecovered authentic FortID flag**. Any claimed solution still requires the verified private key and successful AES-GCM authentication.
