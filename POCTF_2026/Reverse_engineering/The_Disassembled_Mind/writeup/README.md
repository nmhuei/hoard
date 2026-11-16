# The Disassembled Mind

The reader kit says the bytecode was made for a different interpreter and directs us to inspect its constants rather than execute it. I skipped the 16-byte `.pyc` header and unmarshalled the module code object for static inspection.

Inside `check()` were five equal-length byte constants. Since the prompt says exactly three are used and two are decoys, I tested each 3-of-5 combination with byte-wise XOR. Only constants 0, 2, and 3 produced a format-valid `POCTF{...}` string. The solver repeats this search and requires exactly one result:

```sh
python3 solver/solve.py
```

The result is saved in `flag.txt`. The incompatible `.pyc` was never executed.
