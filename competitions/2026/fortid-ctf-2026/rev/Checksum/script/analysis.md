# Checksum — Static and dynamic reverse engineering notes

## Files and context
- Input archive: `challenge/checksum_v3.tar.gz`, containing one ELF named `checksum`.
- ELF: 64-bit x86-64 PIE, Rust, unstripped. SHA256: `5a7f818df906afd8efce22aa15ae234796671fd1e1659bd8d18e44ee6ea0f208`.
- CLI usage: accepts a variable name on stdin, then prints a one-byte checksum.
- User-facing description claims the `SFSN161` checksum algorithm is a state-of-the-art statically generated hashing function.

## Main function reverse engineering
- `checksum::main` starts at VA `0x40ed0`.
- Variable branches call: `AZURE_API_KEY` -> `0x52b00`, `DB_PASSWORD` -> `0x5ae60`, `MANS_BEST_FRIEND` -> `0x5c5a0`.
- An undocumented branch compares the four bytes `FLAG` at `0x412d0`, then invokes function at `0x6aa00`.
- The executable returns: `AZURE_API_KEY = 0x0b`, `DB_PASSWORD = 0x21`, `MANS_BEST_FRIEND = 0x6c`, `FLAG = 0x39`.

## Function network
- `nm -C checksum` gives **5,030** generated `checksum::checksum_<40 hex>_` functions.
- Capstone disassembly shows each function only changes `byte ptr [rdi]` with `xor` or `not`, then calls 0–5 other generated functions.
- Functions form a directed acyclic call graph (DAG). A call's total contribution can be statically evaluated as `value[node] XOR value[child_1] XOR ...`, with `not` contributing `0xff`.
- The graph has 257 leaf nodes, with outputs representing **all nonzero byte values** 1..255 (two duplicates). Internal functions for each root are largely distinct; roots share leaf helper functions.
- The four root functions have a longest call depth of 50. They collectively evaluate to the same bytes the CLI prints. The static computation agrees exactly with the live binary (run `python3 solver/solve.py --static`).

## Tested hypotheses and limitations
- Checked direct printable-string extraction (including `strings` and the sequence of function outputs sorted by address); no `FLAG{...}` appeared.
- Checked obvious SHA-1 preimages for mangled 40-hex function identifiers (small numeric labels, one-byte encodings, and known variable names); no matches.
- Checked candidate trunk-chain differences (`effective(parent) XOR effective(next)`) for printable 50-byte payloads. The values look random, not the flag; this path is **not proven** to encode the original secret.
- A one-byte checksum necessarily has huge numbers of collisions. The static function code establishes the byte checksum but does not by itself prove a unique preimage. The *full CTF flag is still unknown*; do not misrepresent `0x39` as the flag.
- No public writeup or source code for this bespoke `SFSN161` scheme was found in web searches for the name and author.

## Follow-up analysis (10 October 2026)
- Checked the official FortID rules: expected flag prefix is `FortID{...}` (not the placeholder `FLAG{...}` in the local template). The executable's internal variable lookup remains `FLAG`.
- Probed eight different ways to label call graph edges (`effect(parent)`, `effect(child)`, local XOR, XOR-difference, etc.) and searched for `dog`, `FLAG{`, and related reversed patterns. No consistent plaintext-bearing path identified. Script: `script/path_search.py`.
- Counted unique functions and leaf references in each per-variable region. 257 byte-level leaf functions exist (the 255 non-zero byte values, with two duplicates). Regions have approximately 2084 (AZURE), 1004 (DB), 197 (DOG), and 1745 (FLAG) generated functions, reflecting differing graph sizes but not yet a decoding scheme.
- Traced deepest paths (50 call edges) from each root. All are primarily 40+ shallow unary decorators followed by a last approximately ten levels of high fan-out. The sequence of computed XOR differences over these paths is not printable plaintext.
- Counted reference frequencies to the byte leaves. Frequencies are broadly distributed; no reliable character-by-character decoding method follows from frequency alone.
- The same one-byte result can be consistent with many candidate plaintexts. For example, a hypothetical literal XOR checksum of `FortID{dy}` equals `0x39`; **this is not an actual challenge flag and must not be submitted**. The XOR-of-byte-chars hypothesis for the author's string is not established by this observation.
- Most important current gap: establish how generation of the non-root DAG depends on original secret bytes; the graph's final XOR evaluation only gives `0x39`.

## Verification of symbol-name anomaly
- The 257 zero-outdegree functions include **225** whose 40-hex identifier starts with zero. Most non-leaf functions' identifiers are approximately uniformly distributed by first hex digit (317 out of 4773 start with zero). The prefix bias may be an artifact of the linker / compiler's selection of representatives for identical byte-constant functions; this **is a hypothesis**, not confirmed fact. Reproduction: `python3 script/leaf_statistics.py`.
- The two repeated byte-value leaves are `0x7e` and `0x9a`, with distinct function addresses despite identical machine instructions; therefore the compile-time merging explanation is not complete.
- Tested potential three-way splitting of the short `MANS_BEST_FRIEND` core graph into 49-function intervals and XOR folding of local immediates, subtree effects, leaf calls, and dynamically executed operations. No trustworthy ASCII plaintext resulted; the proposed segmentation remains speculative.
- No complete `FortID{...}` recovered. The root `FLAG` target returns `0x39`, with no exposed comparison against candidate plaintext and no unique inverse.

## Deep follow-up: per-character encoding hypothesis
- Dataset: the executable has 5030 named checksum functions. Four contiguous code regions contain 2084 (`AZURE_API_KEY`), 1004 (`DB_PASSWORD`), 197 (`MANS_BEST_FRIEND`), and 1745 (`FLAG`) functions. Across all regions, 257 unique zero-outdegree byte-function addresses are shared; those 257 addresses produce 255 distinct nonzero byte values.
- The four variables each have a longest call-graph path of exactly 50 edges. Subtracting the last roughly 50 function wrappers leaves 147, 954, 2034, and 1695 generated functions respectively (not all unique source functions necessarily survive Rust's optimization).
- The counts are consistent with, but do not prove, a model of roughly 45-50 functions per plaintext character. For example `dog` has XOR-of-ASCII 0x6c, matching `MANS_BEST_FRIEND`. **The equality is not proof** that the embedded secret is actually `dog` or that the compiler preserves each character's function cluster.
- Created `script/segmentation_probe.py` to investigate this hypothesis. It computes 28 different interval features, based on function immediates, computed function effects, graph roots, graph leaves, and external calls. Scanned plausible partitions into three groups of roughly 25-75 functions to reproduce ASCII `dog`; no matching partition was found in the tested model.
- External search for `SFSN161` and `checksum_v3.tar.gz` did not yield source or a solution. In the binary, neither `FortID{` nor `FLAG{` occurs as a literal. The checksum byte 0x39 is reproducible but cannot uniquely determine the original full flag.
- **Important event integrity warning:** The official FortID CTF 2026 rules explicitly forbid generative AI participation during the competition. Users should comply with those rules; any output here is not a valid independently derived contest submission.

## Focused feasibility investigation — 2026-10-10, later session

### New measurements

- There are exactly **13,893** direct call edges between the 5,030 checksum functions: 9,122 calls into byte-valued leaves and 4,771 calls into nonleaf functions.
- Among **4,773 nonleaf functions**, the nonleaf indegree distribution is `{0: 4, 1: 4767, 2: 2}`. Four indegree-zero functions are precisely the roots for the three public variable names and the hidden `FLAG` variable. Only two nonleaf nodes have more than one incoming edge (`0x58730` and `0x61bd0`). Thus the internal structure is effectively a forest of four trees, with two extra cross-references; shared leaf functions are heavily reused.
- The average leaf indegree is ~35.49. Normalizing leaf 40-hex symbols to numbers in `[0,1]`, their mean is ~0.02973, very close to the order-statistic prediction of ~0.02778 if one smallest random name survives from 35 similarly-coded functions. The transform `1 - (1-x)^k` with k = leaf indegree yields a Kolmogorov-Smirnov goodness-of-fit p-value ~0.483 against a uniform distribution. This quantitatively supports (but does not prove) the possibility that equivalent XOR-only leaf functions were folded by compiler or linker and the surviving names were selected by ordering. Earlier SHA1 preimage hunting is unlikely to be fruitful.
- After removing the last 50 functions from each variable's code region, the in-body number of children per function is approximately uniformly spread from 1 to 5; source graph appears randomized. Chi-square p-values against equal bins: AZURE 0.782, DB 0.047, MANS 0.468, FLAG 0.257. Byte immediates are also consistent with broadly uniform values (FLAG p=0.942).
- Tracing every XOR constant along real depth-first execution order shows no contiguous literal `dog` in the `MANS_BEST_FRIEND` execution or `FortID{` in the FLAG execution. The byte state at intermediate steps also lacks these exact runs. Script: `script/trace_probe.py`.
- After reducing the last ~40+ unary wrapper functions, each tree reaches a high-fanout core. E.g. the 145-function `MANS_BEST_FRIEND` subtree at `0x5c260` branches into ~92 and ~52 internal nodes. The `FLAG` inner subtree near `0x6a6d0` has ~1,612 internal nodes. These facts may reflect recursive source construction; they do **not** identify ASCII character boundaries.

### Information-theoretic caution

Two distinct 34-character strings, `FortID{aaaaaaaaaaaaaaaaaaaaaaaady}` and `FortID{aaaaaaaaaaaaaaaaaaaaaaaaex}`, both have XOR-of-ASCII checksum `0x39`. These are *artificial collision examples*, **not valid recovered flags**. If the generator is conditioned only on `(secret length, 8-bit XOR checksum)` and independent random noise, the full flag is not uniquely recoverable even with the entire binary. But the published binary's random tree structure might depend on raw secret bytes through an unknown constraint; this possibility remains untested and prevents a proof of unsolvability.

### Best decisive test for the author

With the source generator and a controlled random seed, compile two same-length secret strings with equal XOR-byte checksums and compare generated IR, graph topology, and per-node XOR immediates after normalizing random function names. If the generator emits identical structures for both, this version of the problem is intrinsically ambiguous. If the structures differ, identify which observable property is affected by the plaintext and design an independent decoder around that property. The attachment alone does not currently establish such a decoder.

### Reproduction

```sh
python3 script/feasibility_audit.py
python3 script/trace_probe.py
python3 solver/solve.py --static
```

## Additional reverse-engineering experiments — deep structural pass

- Compared the body of every region after excluding approximately 50 outer wrapper nodes. The core graph has roughly equal numbers of direct call sites with 1, 2, 3, 4, and 5 targets; the immediate XOR values are also statistically close to uniform. This provides evidence of random code generation, **not a proof of independence from the secret bytes**.
- Reconstructed real depth-first execution traces and running 8-bit states for all four roots (`script/trace_probe.py`). No direct contiguous `dog`, `FLAG{`, or `FortID{` appeared.
- Followed the longest internal path of each root (`script/wrappers_probe.py`), collecting all local XOR constants, per-node outputs, and output differences. All four exhibit a long wrapper spine whose bytes appear pseudorandom, with no obvious shared stream cipher or direct ASCII plaintext.
- Exhaustively computed crossing-call counts over boundaries between consecutive code-address-sorted functions (`script/boundary_probe.py`). The short variable's 147-function core showed no zero-crossing partitions around 50 or 100, ruling out a simple split into three address-contiguous independent character subtrees at those boundaries. This is a negative result for that *specific* model, not for all per-character generators.
- Exactly reduced each root's execution to the XOR of local instruction bytes for nodes reached an odd number of times (`script/linear_audit.py`): `AZURE = 0x66 ^ 0x6d = 0x0b`, `DB = 0xda ^ 0xfb = 0x21`, `MANS = 0xf7 ^ 0x9b = 0x6c`, and `FLAG = 0x0f ^ 0x36 = 0x39`. All agree with the executable.
- Local symbols under `checksum::` contain only `main` and the 5030 generated checksum functions; no separate secret decoder is visible. No literal `FortID{`, `FLAG{` strings were found anywhere in the binary.

### Reproducers

```
python3 script/linear_audit.py
python3 script/wrappers_probe.py
python3 script/boundary_probe.py
python3 script/feasibility_audit.py
```

### Honest feasibility conclusion

**No verified full plaintext flag was reconstructed.** At execution time, all four generated functions reduce to one byte and the application never accepts a guess of the secret; it accepts only a variable name and displays a checksum. Therefore the runtime oracle by itself cannot distinguish multiple candidate secrets with the same checksum. Additional *static* information may exist in generator-dependent node names, connectivity, or constants. Establishing whether this information is invertible requires either discovering the generator's secret-dependent invariant or differential generation with equal-length, equal-checksum but distinct secrets under controlled RNG settings. Do not claim absolute unavailability of the secret from only the above tests.

## Follow-up: PRNG identification and normalized differential builds

- Created `script/mt19937_probe.py`, cloning Python's MT19937 state from the first 624 sequential 32-bit words extracted from 40-hex symbol names, to test the simple hypothesis that these symbols were assigned by calls to `random.getrandbits(160)` in address order. The self-test predicts all withheld MT outputs exactly; real AZURE, DB, DOG, FLAG non-leaf name streams all gave **0/100 withheld 32-bit predictions**. Thus *this precise hypothesis fails*; a shuffled/skipped/hashed/salted PRNG remains possible.
- The ELF static symbols are not sorted strictly by address; referenced byte-leaf symbols are interleaved near their use sites and four root symbols appear first. None of this establishes creation order or symbol-name entropy source. `readelf -Ws checksum` is the straightforward reproduction.
- Created `script/compare_generated_builds.py`, which disassembles *two* ELF files to build a canonical SHA-256 Merkle fingerprint for each root DAG using node XOR values and **ordered** called-child digests. It ignores function names, symbol address, mangling suffix, and link layout.
- Verified comparison against an identical copy: **4/4 root signatures match**. A separate temporary binary copy in which the root FLAG XOR immediate was changed from `0x0d` to `0x0c` caused **exactly one of four fingerprints to differ**. This confirms the comparison tool detects a genuine change in the effective code graph, without needing to know node names or addresses. The temporary patched copy was deleted.
- The next decisive organizer-side test is *two genuine generator outputs using the same RNG seed and two distinct plaintext strings of equal length and equal checksum*. Comparison of such outputs has **not been carried out**, because there is only a single generated ELF in the attached archive. Self-comparison and a patched copy are tests of the comparator, not proof that equivalent-checksum plaintexts produce identical binary trees.
- Authoritative solvability context: local metadata records 42 solves on the live platform, suggesting practical solutions exist, but these solver counts do not identify the mechanism. No full `FortID{...}` plaintext was independently recovered here.

## Further test: plaintext length inference and hash preimages
- Observed retained function counts are **197 / 1004 / 2084 / 1745** across MANS / DB / AZURE / FLAG.
- The heuristic retained-count model `N ≈ 50 × (secret length + 1)` gives **3 / 19 / 41 / 34** corresponding secret lengths, respectively; residuals are respectively **−3 / +4 / −16 / −5 retained functions** (all within ~0.8% of the model). This is a STRONG counting pattern, but LLVM deduplication and random graph parameters may make the actual lengths differ. Reproducer: `python3 script/length_model.py`.
- The known English candidate `dog` has length 3 and raw ASCII XOR `0x64 ^ 0x6f ^ 0x67 = 0x6c`, matching the MANS_BEST_FRIEND branch. This is evidence for the model but not proof that the author's unknown plaintext was dog or that every remaining output equals plain ASCII XOR.
- Tried reversing obvious SHA1 names by hashing all decimal strings `0..2,000,000` and all one-byte values: none match any of the 5030 function identifiers. This excludes only those simple hash preimages; it is not a generalized SHA1 or generator recovery attack.

## Further generator-inference checks — current continuation

- Strong count fit for proposed model `retained_functions ≈ 50 * (len(secret) + 1)`: MANS 197 vs 200 (candidate 3-byte `dog`); DB 1004 vs 1000 (candidate 19-byte secret); AZURE 2084 vs 2100 (candidate 41-byte secret); FLAG 1745 vs 1750 (candidate **34-byte flag**). This is a plausible side channel revealing secret length. It is *not proof* of actual flag length.
- Tested 880,000 elementary SHA1 preimage templates combining candidate words `dog`, `FLAG`, variable names and decimal counters 0..9999, with concatenation, separators, and reversed concatenation. No generated function IDs matched.
- Created `script/hash_relation_probe.py` to try 14 SHA1 content-addressing constructions per nonleaf, combining immediate XOR and child function name digests. Tested 66,822 candidate hashes; no matches. This rules out only these 14 naming encodings.
- Searched raw ELF for `FortID{` under single-byte XOR / modular addition / subtraction and repeating XOR/additive keys of period 1..4. No plausible complete prefix found. One 4-byte additive-period apparent match at 0x123610 proved a false positive when decoding the following 34 bytes (not valid printable flag and missing closing brace).
- Under a **conditional** simple ASCII-XOR hypothesis, `xor(FortID{}) = 0x24` and `xor(payload) = 0x39 ^ 0x24 = 0x1d`. For a 34-character `FortID{...}` flag, the payload would be 26 characters. This still admits many collisions and is **not a verified decoder**.
- Only one genuine ELF is available. A flag-recovery exploit or proof that the generator retains more than 8 bits would require a reliably decoded known plaintext sample or reverse-engineering the generator's coupling between plaintext bytes and the ~50-functions-per-byte structures.
- Created `script/validate_flag_model.py` as an offline organizer-only consistency check. It prompts for the known true flag without echoing or writing its plaintext, then compares its UTF-8 byte length, total XOR checksum, flag syntax, and conditional payload XOR to the proposed model. Passing is **not** an extraction proof and never substitutes for a genuine solver.

## Additional independent feasibility probes (continued)

### Known-plaintext path and code-order attacks
- Created `script/spaced_plaintext_probe.py`: checked both address directions and both local-XOR and aggregated subtree checksum arrays for fixed spacing from 32 through 64 nodes, with and without ordinary byte-leaf functions. Neither the plausible 3-byte control string `dog` nor the 7-byte `FortID{` prefix was found in the respective DAG regions. This rejects a simple *fixed offset and stride in compiled function order* encoding, not a flexible or keyed encoding.
- Created `script/graph_plaintext_paths.py`: searched exact directed graph paths using eight distinct node/edge byte interpretations (parent local, child local, parent checksum, child checksum and four XOR combinations), both reading forward and backward, for `dog` and `FortID{`. No full matches. This rejects these direct plaintext-in-path constructions, but does not imply no semantic leakage in the graph.

### Same-output, different-code executable experiment
- Created `script/forge_same_checksum.py`: copies the ELF to a temporary directory (never alters the original), toggles bit 0 of the XOR immediates at FLAG root `0x6aa00` (0x0d→0x0c) and its unique-child wrapper `0x6a9f0` (0x9e→0x9f), then runs both copies.
- Both executables print `Checksum: 39` for the hidden `FLAG` variable. The cryptographic canonical graph fingerprints from `compare_generated_builds.py` are **different**, as expected. This is a concrete demonstration that executable code can carry arbitrary distinctions not reflected in the checksum output; it does **not** demonstrate any relation of those distinctions to plaintext flags.
- Verified `solver/solve.py --static` still returns 0x39 for the unchanged original and all four other expected byte outputs.

### Interpretation
- Current evidence supports a 34-byte flag length estimate, a one-byte XOR target, and pseudorandom generator output for the majority of tree constants/names. No independent mapping from those constants/names to any specific secret byte was discovered.
- The challenge already has 42 recorded platform solves in its local metadata; practical solutions may exist, but this probe sequence has not found one. A generator-side controlled plaintext experiment remains decisive for assessing whether the attachment actually contains an invertible per-character secret encoding.

## Deep follow-up: opcode completeness, controlled enrichment

- Added `script/opcode_coverage_audit.py` to disassemble all 5,030 generated functions and inspect every opcode up to RET. Exact opcode counts: `call:13893`, `mov:12840`, `ret:5030`, `xor:4983`, `push:4773`, `pop:4773`, `not:25`. No conditional branches, loads from hidden secret, extra primitive operations or nonreturning functions were found inside these generated functions. All 5,030 functions are reachable from the four CLI variable roots, and the entire call graph is a DAG. Thus every function contributes only XORs and/or bitwise NOTs on one shared mutable checksum byte. **This proves the dynamic algorithm is affine over GF(2); it does not prove the static function graph was generated independently of plaintext.**
- Added `script/leaf_enrichment.py` to assess whether a known candidate plaintext's characters are overrepresented among direct calls to the one-byte XOR leaf functions. In the 197-function MANS_BEST_FRIEND region, the *hypothetical* control `dog` yields 7 direct references to `d`, `o`, and `g` combined versus 3.44 expected if call-leaf bytes were uniform. Approximate permutation p=0.052; very weak evidence. The known prefix + suffix alphabet `FortID{}` yields 121 direct refs versus 100.17 expected in the FLAG region; p=0.0245. Both observations are **post hoc among many attempted analyses**, so neither is a validated secret-byte leak or a usable decoder. Other flag known characters `D` and `{` have BELOW-average leaf-call rates. Do not overinterpret coincidental rankings like `F` (25 calls, highest byte in FLAG).
- Added `script/char_block_probe.py` to count direct leaf references aligned with plausible ~35–60 compiled-function blocks, in both address directions. No consistent `dog` or `FortID{` per-position signal appeared; the leaf-call skew is not localized near the expected beginning of the associated branches.
- The actual plain `dog` string has not been verified by the challenge creator; it is a conjecture based on the variable name and matching checksum. If false, experiments using it are not true known-plaintext attacks.

### Next author-side proof step
- Use the actual program generator to produce at least two *genuine builds* under a fixed RNG seed from same-length same-checksum distinct secrets. Perform differential analysis with `compare_generated_builds.py`, then analyze which tree node constants differ and whether those differences are consistently attributable to per-character plaintext. The currently distributed attachment contains one ELF only; a deliberately mutated ELF is not equivalent to an independently generated one.
- Inspected the operands (not just opcode names): all 4,983 `xor` instructions target exactly `byte ptr [rdi]`; all 12,840 `mov` instructions are only register copies `mov rdi, rbx` (9,120) or `mov rbx, rdi` (3,720), and all 13,893 calls target known checksum-generated functions. There are no other call targets in the generated function body. This closes the loophole that a `mov` could write a secret-derived value to memory. The entire generated runtime acts on one byte through XOR and NOT, with no input-dependent branch.
