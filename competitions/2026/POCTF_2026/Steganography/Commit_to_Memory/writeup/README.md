# Commit to Memory

The challenge description says `grep` and `strings` return nothing, and calls attention to a Git bundle with routine commit messages. I treated the commit metadata as the remaining place for hidden information.

I cloned the bundle and listed commit timestamps in chronological order. The difference between each consecutive pair produced printable ASCII values. Concatenating those deltas reconstructed the flag directly. The reproducible solver performs this extraction in a temporary repository under `~/Downloads`:

```sh
python3 solver/solve.py
```

The solver confirms exactly one flag-shaped string, which is saved locally in `flag.txt`. No flag was submitted.
