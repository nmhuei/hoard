# The Disassembled Mind — analysis

## Findings

- The challenge explicitly says not to execute the bytecode; its magic number belongs to another Python minor version.
- The `.pyc` header is 16 bytes. Loading the marshalled module body exposes the `check()` code object without running it.
- `check()` contains five equal-length byte constants. Brute-forcing the ten possible 3-of-5 XOR combinations yields exactly one flag-shaped plaintext, from constants 0, 2, and 3 (zero-based among byte constants). The other two constants are decoys.

## Verification

`python3 solver/solve.py` parsed the code object, found one flag-producing triple, and reproduced the flag stored in `flag.txt`. The `.pyc` itself was not executed.
