# Pwn Challenge 3

| Property | Value |
| :--- | :--- |
| Category | `Pwn` |
| Points | `100` |
| Tags | `difficulty:easy` |
| Remote used | `nc 172.31.102.101 10134` |
| Status | Solved |

## Description

The Model Registry Is Very Accommodating About How Long a Model Name Can Be.

## Summary

The service exposes a model registry with two prompts. The diagnostic prompt has a format-string bug useful for reconnaissance and memory leaks. The model-name prompt has a stack buffer overflow. Returning to the hidden vault function with a stack-alignment `ret` gadget gives a shell, then `/flag.txt` can be read.

## Flag

```text
flag{47960f5f-7718-4c82-8af9-ab7d66622fc7}
```

## Files

- `../solver/solve.py`: final exploit.
- `../script/probe_format.py`: confirms the format-string bug.
- `../script/leak_args.py`, `../script/find_addr_slot.py`, `../script/arb_read.py`: helper scripts used during analysis.
- `../writeup/README.md`: full writeup.
