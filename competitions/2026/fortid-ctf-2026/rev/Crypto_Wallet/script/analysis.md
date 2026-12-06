# Crypto Wallet APK — Reverse Engineering Notes

## Scope and outcome (2026-10-10)
- APK: `challenge/crypto_wallet.apk` (2,932,368 bytes), package `com.fortid.cryptowallet` version 1.1.
- Challenge states a seed phrase is lost. No remote service in `metadata.json`.
- Reproduced the full decryption path in `solver/solve.py`. **Actual flag not yet recovered**: the correct BIP39 mnemonic or secp256k1 private key is still unknown. Do not submit a guessed flag.

## Discovery trail
1. `jadx --no-res` on the APK reveals `MainActivity.z(ArrayList)`, `NativeVerifier`, and `PendingPartnershipVicinityService`.
2. `MainActivity.z` accepts 12 strings and groups them as four `///word.word.word` what3words-style references (lines 582-604 of the decompiled source).
3. Target coordinates are not Java constants; `NativeVerifier.targetCoordinates()` reads eight doubles from the native `libwalletverify.so`. The x86-64 library at file offsets `0x560-0x59f` contains:
   - `(33.941589, -118.408530)` Los Angeles International (LAX)
   - `(41.991750, -87.889806)` Chicago O'Hare (ORD)
   - `(44.884755, -93.222284)` Minneapolis–Saint Paul (MSP)
   - `(40.641311, -73.778139)` John F. Kennedy (JFK)
4. Critical: `PendingPartnershipVicinityService.checkObjectVicinity()` returns `new VicinityResult(true, ...)` for every triple. Consequently `NativeVerifier.hasPerfectMatching(boolean[16])` always accepts: geolocation is **not enforced** in this APK. The proximity threshold is 900 meters, but the location API is a stub.
5. App reads the bundled 2,048-word English BIP39 list, enforces 12 recognized words, verifies the BIP39 SHA-256 checksum (128-bit entropy + 4-bit checksum).
6. App derives seed with PBKDF2-HMAC-SHA512(password=NFKD(mnemonic), salt=`mnemonic`, rounds=2048, keylen=64).
7. App performs HMAC-SHA512(`Bitcoin seed`, seed), then derives BIP32 path `m/44'/60'/0'/0/0` on secp256k1 and Keccak-256 of the uncompressed public key to get the Ethereum address.
8. App requires derived address to match `0xdc7d8b278af5f31fed5fe68f50be6d02404fb522` exactly.
9. It then computes AES-256 key as `SHA256(private_key_bytes || b'FortID/cryptocurrency-wallet/flag/v1')`, decrypts via AES-GCM (nonce `NaY6LHeKYbf9abvi`, AAD `wallet-recovery`, ciphertext+tag `7ue/WCpa19Wp+mKFu1PHsuTknMRzHqRamlwGVXWJCmMw7smZ/9PzoWkhi80Ezgs9tQ==`), and displays plaintext flag.

## Verification and negative knowledge
- `python3 solver/solve.py --mnemonic 'abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about'` derives `0x9858effd232b4033e47d90003d41ec34ecaeda94`, validating standard Ethereum derivation but not target.
- `python3 solver/solve.py --check-common`: 2,191 simple and repeated-word mnemonic candidates, no match.
- Airport IATA permutations with common low-entropy 128-bit constructions, MD5 and SHA-256 prefixes: 408 candidates, no match.
- Search of public pages for exact Ethereum address and FortID CTF writeups yielded no useful seed phrase.
- what3words public API `https://api.what3words.com/v3/convert-to-3wa` requires an API key, and main website blocked public programmatic access. No public mapping recovered. Since the APK's vicinity layer is a stub, airports themselves do not mathematically narrow candidates unless an external what3words-like construction for the original mnemonic is assumed.
- A full 128-bit BIP39 seed cannot be inferred from a 160-bit Ethereum address, and AES-GCM requires the derived private key. Generic brute force is infeasible.

## Next technically grounded avenues
- Discover a reproducible, authorized what3words lookup or data source and enumerate BIP39-valid three-word addresses within 900 meters of the four airport points, if the original author constructed the mnemonic from them. Combine four groups in all orders, apply BIP39 checksum, and derive target Ethereum address.
- Obtain an additional hint / low-entropy mnemonic-generation pattern, or a credible source for the seed phrase.
- The command line solver can verify any candidate phrase and output the exact flag on successful AES-GCM authentication.

## Research trail
- Web queries: exact Ethereum address, FortID CTF Crypto Wallet ipaljak, what3words reverse-engineering/API.
- What3words developer API documentation explicitly requires an API key for `convert-to-3wa` and `convert-to-coordinates`.
- Failed directions: blindly enumerating well-known development mnemonics; deriving entropy from four airport codes.

## Continued exploration (2026-10-10)

- Implemented and executed `script/repeat_search.py` using 8 worker processes, generating all 262,144 BIP39-valid mnemonics whose first 11 words are identical (2,048 options) and whose final 11-bit index contains an entropy suffix and valid checksum (128 options). **No match** to target address. Full log: `script/repeat_search.log`. Checked 262,144 candidates in 77.3s.
- Checked all 8 English 12-word published Trezor/python-mnemonic BIP39 test vectors obtained from `https://raw.githubusercontent.com/trezor/python-mnemonic/master/vectors.json`. No match.
- Confirmed these GPS values are generic public airport center coordinates: the LAX and JFK pairs appear unchanged in a public 2016 Stack Overflow great-circle plotting example (`https://stackoverflow.com/questions/38429005/multiple-greatcircle-plots-with-python-basemap`). Hence there is no proof they are associated with a specific what3words 3m grid square, and deriving the seed from an exact center triplet is speculative.
- Read current `https://developer.what3words.com/public-api/docs`: coordinates-to-3wa and 3wa-to-coordinates require a legitimate paid API key; the Free tier only supports autosuggest and available-languages. Public unauthenticated conversion returned HTTP 401 MissingKey; the map website blocked coordinate URL HTTP 403.
- Checked other purported offline what3words GitHub projects; visible projects implement incompatible custom clones, not official what3words addresses.
- Source `https://platform.ctf.fortid.com/` documents real flag format `FortID{...}` (not `FLAG{...}`) and says generative AI is forbidden during the active FortID CTF 2026 event. Any user entering the official competition should follow the organizers' rules.
- Remaining weakness to research: actual generation of the particular 12-word mnemonic. The AES key and Ethereum address cannot be inverted generically. No cryptographic attack has been identified. **No verified flag**.

## Continued targeted APK research — no challenge writeups used

- Audited package contents: only one `classes.dex`, two architectures of the same `libwalletverify.so`, and one application asset `assets/bip39_english.txt`; no bundled seed file or extra key store. This does not rule out an obfuscated seed, but no code/data reference to such a seed was found.
- Corrected `targetCoordinates()` array order from actual x86_64 disassembly: `ORD (41.991750,-87.889806)`, then `LAX (33.941589,-118.408530)`, then `MSP (44.884755,-93.222284)`, then `JFK (40.641311,-73.778139)`. The native code fills the output array by loading constants at file offsets 0x570, 0x560, 0x580, 0x590 in that order.
- Verified `PendingPartnershipVicinityService.checkObjectVicinity` Java lines 13–16 unconditionally returns `VicinityResult(true,...)` and `MainActivity.z` Java lines 582–604 passes those results to native matching. Therefore **the shipped APK has no functional what3words geospatial oracle**. Its only substantive oracle is the Ethereum-address equality at `MainActivity` line 863.
- Blockscout public REST API `https://eth.blockscout.com/api/v2/addresses/0xdc7d8b278af5f31fed5fe68f50be6d02404fb522` reports balance zero, no logs or token transfers; `/transactions`, `/internal-transactions`, `/token-transfers` each reported zero entries. Thus no real on-chain ECDSA signatures exist to analyze for nonce reuse.
- Implemented `script/triplet_search.py` for **offline** four-pool enumeration of official what3words-style triples restricted to the APK's BIP39 wordlist, with 4-bit checksum filtering **before** running expensive PBKDF2/BIP32/Ethereum derivations. Optional `--permute` checks all four-location assignments. Self-test succeeded using standard 12-word BIP39 `abandon ... about` and target `0x9858effd232b4033e47d90003d41ec34ecaeda94`.
- Core unresolved data dependency: 3-word addresses within 900 meters of each airport **and** all three words in BIP39. The official what3words API requires a valid API key; the enterprise offline SDK is proprietary. The server stub in this APK supplies no such list. One or a few exact 3-word addresses per airport are not enough to guarantee recovery.
- Did not consult or query any Crypto Wallet challenge writeup or solution.
- Flag remains **unrecovered**. A verified flag cannot be produced from address, ciphertext, and airport points alone without the mnemonic/key or externally sourced constraints.

## Additional local search on four-airport clue
- Tested 4,713 unique deterministic 128-bit entropy candidates constructed from all 24 airport orders; uppercase/lowercase IATA codes, common separators, their decimal GPS-coordinate strings, binary-packed IEEE-754 doubles, text variants, and MD5/SHA-256/SHA-512 transformations. Converted each entropy to BIP39 words, derived the EVM wallet address, and checked the exact target. **No match**. This further reduces the plausibility that the mnemonic is a simple hash of airport names/coordinates.

## Offline compatible What3Words breakthrough and quantified limit

- User explicitly requested no writeups. **No challenge writeup was searched or used.** Generic research on what3words/geocoding and archived open-source reverse engineering yielded a public 2019 WhatFreeWords implementation hosted at `https://cryptome.org/2021/04/whatfreewords-py.tar.gz`; despite its misleading `.gz` suffix, the payload is an uncompressed POSIX TAR archive (2,293,760 bytes). Extracted to `script/whatfreewords-py` (external dependency).
- Distinguished this **compatible** implementation from unrelated `pballett/whatfreewords` and other incompatible clones. Independently reproduced **all three known official what3words samples**:
  - (51.520847,-0.195521) => `filled.count.soap`
  - (40.723008,-74.199598) => `home.index.raft`
  - (51.484463,-0.195405) => `prom.cape.pump`
- Offline geocoder contains 40,000 English words, including 1,604 words in the APK's 2,048-word BIP39 list.
- Implemented `script/generate_pools.py`, scanning actual 3m-square what3words grid cells within 900m (+6m safety margin) of four APK target coordinates, and persisting BIP39-compatible 3-word addresses:
  - ORD: 287,099 cells, 13,987 triples => `script/ord.txt`
  - LAX: 287,012 cells, 14,234 triples => `script/lax.txt`
  - MSP: 287,017 cells, 14,167 triples => `script/msp.txt`
  - JFK: 287,094 cells, 14,111 triples => `script/jfk.txt`
- Implemented `script/nearest_pools.py` to sort valid triples by GPS proximity and `script/parallel_nearest_search.py` for multicore BIP39 checksum + key derivation + target address check.
- 20 nearest triples per airport, native order: 160,000 combinations; 9,959 valid BIP39 checksums; no match (`triplet_search.py`).
- 20 nearest triples per airport, **all 24 permutations**: 3,840,000 combinations in 74.3 seconds; no match (`search_nearest20_allorders.log`).
- 50 nearest triples per airport, **native order only**: 6,250,000 combinations in 191.4 seconds; no match (`search_nearest50_original_order.log`).
- Estimated full location-constrained search space for one fixed airport assignment: 13,987 × 14,234 × 14,167 × 14,111 = **39,800,380,325,624,446** combinations; BIP39 checksum retains ~1/16 => **2,487,523,770,351,527** Ethereum derivations; all 24 airport permutations produce 24×. This is infeasible at the observed derivation rate. Author could have selected any random candidate within 900m, not necessarily one close to the airport's center.
- **No verified flag**. The original APK's vicinity service is stubbed unconditionally `true`, so it cannot reveal additional constraints or narrow the candidate space; extracting official word-location mapping alone is insufficient for the complete search. At present only an additional leak/seed construction constraint or a genuine cryptographic weakness would suffice.

## Deep dive: important validation bug and realistic search complexity

- **New confirmed decompilation bug in `MainActivity.z` (around lines 639–681):** unknown input words are silently skipped when mapping to BIP39 indices (`if (num != null) arrayList4.add(num)`), yet `arrayList.size() == 12` only checks the original list of strings. The checksum loop operates on fewer than 12 indices and implicitly pads the 128-bit entropy with zeros. The complete unfiltered 12-word phrase is used later to derive PBKDF2 seed.
- Demonstrated with standalone local PoC `python3 script/bip39_filter_bug.py`: 12 input words, only one is a BIP39 word (`april`, index 87); 11 dummy words not on BIP39 list. App-equivalent checksum returns True; strict BIP39 validation returns False. The derived EVM address is `0x17fe021ff621e895f181c98c23964e9fa3b90f82`, not the target. **This logic error does NOT bypass the Ethereum-address gate.**
- Implication: our original 2,048-word-only geospatial pools are a plausible interpretation of the *puzzle* but not guaranteed complete under the APK's actual code: 12 arbitrary what3words-compatible strings may pass this defective validation. If the author created the wallet phrase with words outside BIP39, the current four pools would miss it. This makes full enumeration even larger.
- Checked `script/search_nearest20_allorders.log`: completed 3,840,000 combinations (24 airport permutations × 20^4), 0 address matches, 74.3 seconds.
- Checked `script/search_nearest50_original_order.log`: completed 6,250,000 combinations (50^4, fixed airport order), 0 matches, 128.6 seconds.
- For all BIP39-compatible triples within 900m+6m of each target: 13,987 × 14,234 × 14,167 × 14,111 = 39,800,380,325,624,446 four-group candidates (native airport order); ≈ 2,487,523,770,351,528 survive a random-looking BIP39 checksum. Permuting airport assignment increases this 24-fold. This is computationally infeasible, and generic brute forcing is not an intended way to break 128-bit wallet security.
- The core hard gate is still the address comparison immediately before AES-GCM (`MainActivity.z` line 863). Without a seed-generation hint or a cryptographic implementation weakness, none of these inputs reveal the key.
- No challenge writeup or solution was used.

## Final static-analysis cross-check
- Worker B.l case 3 calls MainActivity.z with the user's original twelve strings; there is no second recovery path in this worker.
- AES-GCM payload is 49 bytes, including a 16-byte authentication tag; expected recovered flag plaintext is 33 bytes, and nonce is 12 bytes.
- The four 900 m location constraints are hypothesized from embedded coordinates, NOT enforced in the shipped APK because vicinity always returns true. Therefore a phrase can unlock the wallet even when not in the geographic search pools.

## Continued investigation: APK-specific non-BIP39 candidates (2026-10-10)
- Corrected reusable `solver/solve.py`: `recover()` now reproduces the app's actual buggy checksum rather than requiring all 12 words to pass strict BIP39. A non-BIP39 phrase (e.g., `april` plus 11 alphabetic non-BIP39 tokens) passes app checksum, is derived to Ethereum address, and appropriately does *not* match the target. Strict BIP39 reference vector still derives address `0x9858effd232b4033e47d90003d41ec34ecaeda94`.
- Checked consistency against the independent reproduction in `script/bip39_filter_bug.py` on 2,000 deterministic randomized inputs; all outputs agreed.
- Created `script/check_center_words.py` and tried all 24 permutations of the four what3words triples at the exact native airport centers. The words are ORD `slick.agent.across`, LAX `ridge.combining.liability`, MSP `sock.photo.corner`, JFK `happy.rested.water`; none of these 24 phrases passes the APK checksum. Thus the target is not simply the raw 12 words at all four airport centers, in any order.
- Created `script/generate_nearest_anywords.py` and `script/search_anywords.py` to enumerate geographic triplets even if some words are not BIP39 English. Tested 3,840,000 combinations from 20 nearest triplets per airport across all 24 orders. 238,163 passed the APK checksum; 0 matched the target. Log: `script/anywords20_all24.log`. Tested another 6,250,000 combinations from 50 nearest triplets per airport, native order; 387,100 passed checksum; 0 matched. Log: `script/anywords50_native.log`.
- Compared `assets/bip39_english.txt` word-for-word against `python-mnemonic` standard English wordlist (2048 words). Zero mismatches; there is no replacement/embedded clue in the wordlist.
- APK signing certificate DN is `CN=Crypto Wallet CTF, O=FortID`. Tried 171 candidate 128-bit entropies constructed from signing-certificate fingerprints, author/challenge names, and domain separators; no wallet match.
- The APK `classes.dex` contains no plaintext `FortID{` or `FLAG{` marker, aside from library terms such as `mnemonic` and `wallet-recovery`.
- Created `script/check_dev_mnemonics.py` and tested 65,014 development-style textual phrase patterns (including 11-fold repeated standard words with thematic non-standard final words); none matched. Most fail the APK's checksum and are rejected early. Explicit known Hardhat default and Ganache default mnemonics derive `0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266` and `0x627306090abab3a6e1400e9345bc60c78a8bef57`, not target.
- **Status remains UNSOLVED.** The complete AES flag decryption path has been recovered and tested against known wallet addresses; no corresponding mnemonic/private key or exploitable crypto flaw has been found. The 900m geospatial proximity data may be used as a weak author-intent clue but is not enforced by the shipped APK. No challenge writeups used.

## New independent hypothesis: IATA initials and infeasibility estimate

- Tested whether the initials of each airport's three what3words words spell its IATA code, e.g. `ORD = o*.r*.d*`, `LAX = l*.a*.x*`, `MSP = m*.s*.p*`, `JFK = j*.f*.k*`. This is motivated by exact three-letter airport identifiers and the Java app's grouping of mnemonic into four triplets, plus the newly confirmed non-BIP39-word validation bug (`x` words are absent from BIP39 but present in WhatFreeWords).
- Implemented `script/iata_initials.py` to enumerate every geospatial square within 900m (+7m conservative margin) around all four native-coordinate airports using offline WhatFreeWords mapping. Results from `script/iata_initials.log`: ORD 17 triplets, LAX **0**, MSP 124, JFK 1. The absence of *any* LAX triple means the exact IATA-initials hypothesis is falsified for these coordinates and radius; there is no 12-word mnemonic satisfying all four code patterns.
- Tested whether the very first challenge-description sentence (12 English tokens after normalizing the apostrophe in `can't`) might secretly be the phrase. Both `cant` and `cannot` variants fail the APK checksum. Additional description/tip sentences tested and failed.
- Observed checksum-valid address-derivation rate from latest run: 387,100 expensive KDF + secp256k1 checks in 103.3s ≈ 3,747 candidates/second on current host with 8 parallel workers. The four BIP39-only 900m pools contain exactly 13,987 × 14,234 × 14,167 × 14,111 = 39,800,380,325,624,446 combinations; ~2,487,523,770,351,528 pass checksum. This would take ~21,035 years at measured host speed for the **single native order** (24 possible airport permutations would multiply it).
- These quantitative results explain why scaling the brute force without additional constraints is not a viable route.
- No challenge writeup or pre-computed flag has been searched or consulted. No flag yet.

## Formal rule for the four geographic triples

New files: `script/selection_rule.md` (Vietnamese formal statement) and `script/selection_rule.py` (standalone executable validation and demonstration). Source reverse engineering rechecked both `MainActivity.z()` and the x86_64 JNI `hasPerfectMatching` implementation (24 permutation table at .rodata offset 0x5a0). Intended condition: there exists one bijection between four what3words triple coordinates and airports ORD/LAX/MSP/JFK such that each haversine distance <=900m. In the *shipped* APK, the `PendingPartnershipVicinityService` stub makes all 16 relations true regardless of coordinates, so this intended geographic predicate never constrains actual unlocking.

Recomputed strict <=900m (not 900m+6m padded pools): ORD 13,818, LAX 14,039, MSP 13,982, JFK 13,921. The Cartesian product for one order is 37,759,053,002,146,644, roughly 2,359,940,812,634,165 checksum-valid at 1/16. `script/selection_rule.py` verified at least two distinct fully BIP39-valid mnemonics which both meet every intended geolocation and checksum constraint, but neither reaches target Ethereum address: 
`soon mirror bronze honey indoor slide chair orange miss snake topic movie` (0x06730fb32b105c5077588c6c04c6b205bd513fc6);
`soon mirror bronze honey indoor slide chair orange miss dirt fruit legend` (0xa7081f98a08c30327bdc1ebc5bd1dba577c2c9de).
Thus there is definitively no *unique four-triplet selection rule* deducible from the 900-meter constraint plus checksum alone; the wallet-address comparison (and GCM authentication) is the only substantive final discriminator.

## Follow-up: thematic what3words filtering at native airport locations

- Using offline WhatFreeWords triplets in 900m windows, examined hypothesis that challenge author's word choice is semantically related to `flight`, `proof`, or `secret`. These are intuitive from airport theme and the APK UI string `High-conviction wallets keep recovery proofs close and counterparties closer.`, but **not enforced** by app, so results are only heuristic eliminations.
- Constructed `script/{ord,lax,msp,jfk}_{flight,proof,secret}.txt` containing BIP39-compatible triplets with the chosen target word in each triple. Implemented parallel scanning with the previous `script/search_anywords.py`, in the native coordinate order.
- `flight`: ORD 43, LAX 49, MSP 46, JFK 40; **3,876,880** combinations, **242,740** passed app checksum; 0 Ethereum address hits. Log `script/flight_parallel.log`.
- `proof`: **5,165,160** combinations, **322,516** checksum-valid; 0 hits. Log `script/proof_parallel.log`.
- `secret`: **7,876,542** combinations, **491,377** checksum-valid; 0 hits. Log `script/secret_parallel.log`.
- Total of **16,918,582** candidate evaluations in these three heuristic runs; **1,056,633** checksum-valid wallet derivations; target never reached (some duplication between runs possible).
- The APK's only unbypassable gate observed is target address equality followed by authenticated AES-GCM; no seed/key embedded directly. These heuristic negatives do not eliminate unrelated word choices or different orders.
- No challenge writeups or known flag solutions were accessed.

## Independent feasibility assessment & validated hint-based recovery

See `script/feasibility_report.md` for full calculations and experiments. Two new tools:
- `script/radius_search.py`: enumerates *all* actual BIP39 triple neighborhoods within a chosen radius around each airport, checks all 24 group assignments, strict 12-word BIP39 checksum and exact EVM wallet address. Radius **30m exhaustive**: 650,496 phrases, 40,639 checksum valid, no matching target wallet; measured 24.8 s. A 40m all-permutations scan was started but halted before completion. No claim of a full 40m search.
- `script/hint_solver.py`: recovers an EVM wallet if the first what3words word for each of ORD/LAX/MSP/JFK is known. Validated **synthetic** test with known seed `soon mirror bronze honey indoor slide chair orange miss snake topic movie` and hints `soon honey chair snake`: expected 50,050 phrases, 15,267 considered before finding match, 971 actually derived (checksum passing), 0.66s with 8 workers. Does NOT recover CTF target and is not a real flag.

Strict <=900m BIP39 3-word pools: [13,818, 14,039, 13,982, 13,921]. Fixed order candidate phrases: 37,759,053,002,146,644; ~2,359,940,812,634,165 checksum valid. Extrapolating host speed ~1640 addresses/s requires ~45,600 years for one order; ~1.1 million years for all 24. No ordinary exhaustive route from published GPS hints alone. App's geospatial service *does not enforce 900m at runtime*, which weakens constraints even more.

Forensic review of Android APK Signing Block: standard v2 ID 0x7109871a, Gradle encrypted dependency metadata ID 0x504b4453, zero verity padding ID 0x42726577; no custom APK block carrying an evident secret. 160 bytes of JNI .rodata constants (4 airports and permutation table) match byte-for-byte across arm64-v8a and x86_64 native libs. No ZIP EOCD trailing data or comments.

No challenge writeup was searched or used. No verified flag/private key was recovered.

## New hypothesis: one shared east/north offset (2026-10-10)
- Tested script/shared_offset_rule.py across the full 900m circle at 3m and 1m lattice steps. 1m grid: 2,544,569 offset points, 17 positions with all four triples BIP39, 288 unique permutations, 22 valid mnemonic checksums; no Ethereum target match. 3m grid: 282,697 offsets, no positions with all four triples BIP39. This rules out the tested discrete equal-offset constructions, not every possible floating offset.

## Further correlated-location rules — 2026-10-10

- Created `script/rank_coupling.py`, ranking all *actual* BIP39-compatible what3words triples within <=900m of ORD/LAX/MSP/JFK by seven independently computable rules: nearest, farthest, alphabetic, third word, latitude, longitude, and SHA256(triple). For each rank, combined the four airport triples in **all 24 permutations**, using the APK/BIP39 checksum and complete HD-wallet derivation as final verifier. Completed 96,726 rank jobs, **2,321,424 12-word combinations**, **145,656 checksum-valid wallet derivations** in 40.82s; **no matching Ethereum address**. Log `script/rank_coupling.log`. Rule is a hypothesis only, not proven author intent.
- Created `script/shared_degree_offset.py`, testing the same signed *raw GPS degree* deltas applied to all four airport coordinates, unlike prior shared east/north meter offsets. Within the original 900m limit for all four airports:
  - Integer 1.0m-equator lattice: 3,067,285 offsets, 28 with all four BIP39 triples, 264 unique ordered phrases, 20 checksum valid; no target address.
  - Fine 0.5m-equator lattice: 12,269,375 offsets, 104 with all four BIP39 triples, 456 unique ordered phrases, 37 checksum valid; no target address.
  - Log `script/shared_degree_offset.log`.
- Continued direct reading of decompiled `MainActivity.z` key-derivation and Keccak/AES pipeline (lines 720-900). It builds the secp256k1 public key, computes Keccak256, takes the last 20 bytes, compares against the target address, and *only then* decrypts the ciphertext with SHA256(private key || domain). No fallback, truncation or exposed low-entropy key was found.
- Therefore **no CTF flag has been recovered**. Geolocation-inferred rules are still speculative because the shipped APK's `PendingPartnershipVicinityService` returns true for every check. More unconstrained brute force is unjustified without an additional seed-generation leak or reproducible selector; no writeups or known challenge solutions were used.

## Deep BIP32 audit, exact shared what3words grid-cell shift and weak-entropy tests

- Inspected MainActivity.z Java lines 720–925, the secp256k1 wrapper `p014j0/a.java` (standard curve and 32-byte scalar), and Keccak implementation `d1/a.java`. The BIP32 indices `{-2147483604,-2147483588,INTEGER_MIN_VALUE,0,0}` decode precisely to `m/44'/60'/0'/0/0`; both hardened/non-hardened HMAC-SHA512 branches match standard BIP32 CKDpriv. Keccak's permutation/digest matches normal Ethereum Keccak-256, not NIST SHA3-256.
- **Independent cross-validation**: for three distinct wallet phrases (standard BIP39 `abandon` x11+`about`, Hardhat dev `test` x11+`junk`, and prior synthetic geographic mnemonic `soon mirror bronze honey indoor slide chair orange miss snake topic movie`), a separate BIP39 seed derivation (`mnemonic`) + OpenSSL-backed secp256k1 (`cryptography`) + independent BIP32 CKD implementation produced byte-exact same private key and Ethereum address as `solver/solve.py`. Addresses: 0x9858effd232b4033e47d90003d41ec34ecaeda94, 0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266, 0x06730fb32b105c5077588c6c04c6b205bd513fc6. Thus wrong derivation is highly unlikely to explain failure.
- Tested a new precise geometric hypothesis distinct from shared GPS/meters offsets: **the same integer (delta-x,delta-y) in native what3words 3m grid-square indices at all four airport centers**, with each final center strictly within 900m. `script/shared_grid_offsets.py` scanned all relevant index offsets, found only one common all-BIP39 offset (97,233), producing triples ORD=`tilt.crop.gown`, LAX=`target.switch.truly`, MSP=`silly.dose.trick`, JFK=`trick.firm.gather`. Across 24 airport permutations, only two phrases passed checksum and **neither matched Ethereum target**. Full log `script/shared_grid_offsets.log`.
- Tested `script/constant_entropy_hypotheses.py`, looking for accidental low-entropy BIP39 generation by deriving 128-bit entropy from native coordinates, four-airport ordering/names, author/platform strings, AES-GCM nonce/ciphertext/tag, ETH target address, and simple MD5/SHA-256/SHA3-256/SHA-512/Keccak/BLAKE2 transformations. **13,340 unique deterministic entropy candidates** checked; zero wallet matches. Log `script/constant_entropy_hypotheses.log`. This finite heuristic is no substitute for cracking high-quality 128-bit entropy, and it does not exhaust all possible deterministic derivations.
- No challenge writeups or external challenge solutions used; no verified flag.

## Chart, UI-resource, and plausible PRNG-seeded construction analysis

- Inspected `TrendChartView.java`. The chart is rendered from 12 hard-coded floats: 0.34,0.29,0.42,0.38,0.57,0.51,0.64,0.60,0.75,0.70,0.84,0.93. The count 12 could be suggestive of a phrase, but no source cross-reference connects these graph values to the recovery function. Created `script/chart_phrase_probe.py` to test 1,962 direct/normalized chart-index/entropy representations; 242 BIP39-checksum valid; none matched wallet.
- Created `script/chart_rank_rule.py` interpreting every three chart floats as one airport's percentile in a ranked 900m BIP39-compatible what3words pool. Tested first/middle/last/mean/min/max and near/lexical rankings, +/-3 candidate ranks and all 24 airport orders: 691,488 12-word combinations, 43,480 checksum-valid wallet derivations, 0 matches. Log `script/chart_rank_rule.log`.
- Examined string resources, profile assets, META-INF version-control info and embedded PNGs. Custom UI strings include `High-conviction wallets keep recovery proofs close and counterparties closer.`, `Ξ 1,337.0000`, and `$4,287,085.42 · Mocked market data`. PNG assets are Android/Material library icons with no identified custom steganographic assets; dexopt baseline profile is 1.4 KB. No exposed seed or developer test key found.
- `script/prng_generator_probe.py`: simulated an author choosing 4 distinct BIP39-compatible what3words triples within 900m via Python `random.Random(seed)`, checking checksum/address. Seed integers 0..4095 with 64 repeats and two candidate rankings (nearest and lexicographic) produced 524,288 combos / 32,752 address derivations; 0 matches. Testing all 24 airport orders for first 8 draws gave 1,572,864 combos / 98,763 derivations; 0 matches. Widened native-order PRNG seeds 0..65535 with 8 draws and both rankings: 1,048,576 combos / 65,598 address derivations; 0 matches. Logs `script/prng_generator_4096.log`, `script/prng_generator_4096_all24.log`, `script/prng_generator_65536_native.log`.
- **Critical broader PRNG hypothesis accounting for the APK's BIP39 filtering bug:** `script/prng_coordinate_probe.py` generates arbitrary what3words strings from Python `random.Random(seed)` selecting GPS points near each of four airports, WITHOUT requiring all 12 words to belong to BIP39. Tested three sampling rules: uniform disk via polar radius/angle; uniform square [-900m,900m]^2; square with out-of-disk rejection. For all 65,536 seeds, 12 independent four-point draws per rule: **2,359,296 12-word phrases**, **146,032 passed APK's actual checksum** and were derived to Ethereum wallets, **0 target address matches**. Log `script/prng_coordinate_65536.log`. This constrains only those PRNG/seed/mapping models, not arbitrary random generators.
- Ran OpenJDK `String.format("%02x", Byte)` for Byte(0xff), Byte(0x80), Byte(0x00); outputs `ff`, `80`, `00` as in Python, so no sign-extension address formatting discrepancy. Java `d1/a.java` is Keccak digest core configured to 256 bits, consistent with Ethereum address hashing.
- **No real flag recovered. No challenge writeup or flagged solution was consulted.**
