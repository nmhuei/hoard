# Rule-driven search for Crypto Wallet (no writeups)

The user asked to construct and test independent selection rules for four what3words triples located within 900m of ORD, LAX, MSP, and JFK airports.

## Rule A: IATA airport-code acrostic

For airport code ABC, choose a 3-word what3words address whose word initials are A, B, C. All candidate squares were enumerated from public offline WhatFreeWords data within a genuine 900m circle, without requiring words to be in BIP39.

Counts:

- ORD -> O/R/D: 17 candidates
- MSP -> M/S/P: 122 candidates
- JFK -> J/F/K: **1 candidate**, `just.forum.keen` (~670.97m from the given JFK center)
- LAX -> L/A/X: **0 candidates** within 900m. There are only three X-initial English words in the archived 40k-word dictionary, none occur in a matching triple inside the target circle.

LAX alternative rules:

- L/A/word ending in x: 2 (including `lend.also.index`).
- L/A/word starting with ex: 4.
- L/A/word containing x: 10.
- Any L/A/* third word: 776.

Results of exhaustive combinations, checking the app's *actual* buggy checksum before deriving and checking the Ethereum target address:

| LAX interpretation | Airport assignments | Phrases evaluated | Checksum passing | Exact-wallet match |
| --- | ---: | ---: | ---: | --- |
| third word ends X | 24 | 99,552 | 5,706 | none |
| third word contains X | 24 | 497,760 | 31,158 | none |
| third word starts EX | 24 | 199,104 | 13,486 | none |
| L/A/*, all words BIP39 | 24 | 9,504 | 623 | none |
| L/A/*, all what3words words | native order only | 1,609,424 | 92,832 | none |

Full source: `script/acrostic_rules.py`, `script/wordplay_rules.py`, `script/search_wordplay.py`. Logs: `script/acrostic_rules.log` and `script/wordplay_initial_la_native.log`.

## Rule B: Repeated anchor word

Choose four addresses near the target airports such that the **same BIP39 word appears in the same one of the three positions** at all four airports. For each common word, select two geographically closest valid triples per airport, and try all 24 permutations of airport order.

- Exactly 915 common words exist at each of positions 0, 1, 2.
- Tested 1,054,080 candidate 12-word phrases across 2,745 common-word/position groups, including all 24 orders.
- 66,029 passed strict BIP39 (equivalent to APK checksum here); **none** matched target wallet.
- Source: `script/shared_word_rule.py`; log: `script/shared_word_rule_top2.log`.

## Why no arbitrary rule can reliably recover the actual wallet

The official APK does **not enforce** its own 900m relation: `PendingPartnershipVicinityService.checkObjectVicinity` unconditionally returns true. Thus selecting a geographic candidate is a heuristic, **not a cryptographic constraint** imposed by the APK. The one true cryptographic discriminator is the 160-bit target Ethereum address `0xdc7d8b278af5f31fed5fe68f50be6d02404fb522`; without the underlying BIP32 private key, AES-GCM cannot be decrypted.

Hundreds of thousands or more unrelated mnemonic candidates can meet all hypothesized geographic requirements, and the code contains no predicate choosing one specific 3m square from each 900m circle. Applying another hand-invented rule (e.g., selecting the closest, alphabetical, repeated-anchor, airport-code acrostic) cannot guarantee the author's mnemonic. It would only find the flag by coincidence unless there is an additional clue about how the original seed was generated.

**Current conclusion: no verified flag.** This is a feasible brute-force-free *verification* challenge given the intended recovery phrase, but insufficiently constrained for reliable offline *seed discovery* if no additional secret-generation clue is supplied. No writeups or known solutions were searched.

## Concrete deterministic heuristic and candidate

Rule: use English what3words triples within 900m, all 3 words in the APK's BIP39 list, whose initials spell ORD, MSP, JFK. Because there is no matching L-A-X triple near LAX, allow L-A-[word ending X]. Among the resultant phrases, enforce the APK checksum and choose the set minimizing the **sum of four airport distances**; try all 24 group orders.

Pool sizes: ORD=1, LAX=1, MSP=9, JFK=1. There are 7 distinct checksum-valid ordered phrases out of the 216 possible combinations after permuting order.

Minimum-distance candidate:
`lend also index move settle palm owner recall divide just forum keen`
- Group order (LAX, MSP, ORD, JFK).
- Sum of four distances 2,165.09m.
- Derived Ethereum address: `0xf3af98183222c3a6923691370c37c2a360cbba83`.
- **Does NOT match** target `0xdc7d8b278af5f31fed5fe68f50be6d02404fb522`, and cannot decrypt the flag.

This explicitly demonstrates that writing a deterministic-looking selection rule can yield a syntactically correct BIP39 candidate without recovering the actual author-chosen private key. Do not report any guessed candidate as a genuine flag.
