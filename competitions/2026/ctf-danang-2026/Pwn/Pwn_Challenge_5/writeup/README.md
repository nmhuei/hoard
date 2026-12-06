# Pwn Challenge 5 Writeup

## Vulnerability

`clear <slot>` frees the slot's heap buffer but leaves the slot metadata intact. Because the service still allows `print` and `write` on that stale slot, we get both:

- UAF leak through `print`.
- UAF write into a freed tcache chunk through `write`.

A direct double free is detected by glibc, but the freed tcache chunk contains a `key` field. By overwriting that key via UAF before the second `clear`, the double-free check is bypassed.

## Exploit

The exploit uses tcache dup/poisoning:

1. Allocate several 32-byte buffers.
2. Free two chunks and leak a freed `next` pointer to recover the heap layout.
3. Double-free slot 5 after corrupting its tcache key.
4. Poison slot 5's tcache `next` pointer with `0x404040`, the global slot table address.
5. Allocate twice so one returned buffer overlaps slot 0 metadata.
6. Overwrite slot 0 metadata from:

```c
{ hook = default_emit, buf = heap_buffer, size = 32 }
```

to:

```c
{ hook = 0x401451, buf = valid_heap_buffer, size = 32 }
```

7. Trigger `print 0`; it calls the win function entry point `0x401451`, executes `getenv("FLAG")`, and prints the real flag. (Note: jumping to `0x401470` skips `getenv` and outputs the local decoy placeholder `flag{tcache_local_placeholder}`).

## Flag

```text
flag{1945ec55-fe2d-4798-ad11-9c8ed3275911}
```

## Run

```bash
python3 solver/solve.py
```
