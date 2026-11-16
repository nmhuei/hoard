# Checksum — Reverse Engineering (partial; flag not yet recovered)

**Challenge**: Checksum (rev), author tljubej, 174 points.

**Description**: *Surely you can't recover anything based on a one-byte checksum...*

## Discovery trail

1. Extracted `checksum_v3.tar.gz` to `script/checksum`; `file` identifies a 64-bit Rust ELF, unstripped and PIE.
2. Queried `help` and the three documented variables; their printed checksums are `0b`, `21`, and `6c` respectively.
3. Disassembled `checksum::main` at `0x40ed0`. A hidden dispatch target at `0x412d0` compares the string `FLAG` and calls `0x6aa00`.
4. Queried `FLAG` through stdin: the executable prints `Checksum: 39`.
5. Recovered the full static function network using `nm` and Capstone: 5,030 generated functions, each applying `xor`/`not` to a mutable byte and optionally invoking other generated functions.
6. Wrote `solver/solve.py` to independently compute the static output of each root function and compare it with the executable. All four checks pass.
7. Investigated extracting plaintext from function names, source-order output streams and the deepest 50-level call chains; none has yielded a reliable full flag.

## Reproduction

```bash
python3 solver/solve.py --static
```

Expected verified results:

```text
AZURE_API_KEY: 0x0b
DB_PASSWORD: 0x21
MANS_BEST_FRIEND: 0x6c
FLAG: 0x39
[*] Static functions: 5030
[+] Static computation matches the original binary for all variables
[!] FLAG checksum recovered; the full CTF flag is not yet recovered.
```

## Current status

- [x] Hidden `FLAG` input discovered.
- [x] `FLAG` checksum validated through execution and static graph evaluation.
- [ ] **Original `FortID{...}` value recovered or successfully submitted.**

The known result `0x39` is the checksum only and **must not be submitted as an asserted complete flag**. Additional plaintext leakage or challenge-specific construction details are required to recover the original string unambiguously.
