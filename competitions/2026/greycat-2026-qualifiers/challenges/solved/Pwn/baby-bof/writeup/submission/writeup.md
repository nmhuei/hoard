# baby-bof  (Pwn — 804)

**Flag:** `grey{5tuck_th3_l4nd1ng_w1th_3xc3pt10n4l_p3rf0rm4nc3_3b6ab6b4}`

## 1. Solve script
`solve/solve.py` — a self-contained Python exploit (`python solve.py <host> <port>`) that
builds the overflow + ROP payload, sends it in the `Authorization` header, and prints the
flag from the response body.

## 2. TL;DR — vulnerability & solution
`decode_base64()` writes unbounded decoded Basic-Auth data into a `0x100` stack buffer.
An invalid-base64 suffix triggers a C++ exception *after* the overflow, bypassing
`validate_auth`'s fresh-per-request stack canary via exception unwinding. The exploit fakes
an exception landing frame, pivots into a ROP chain, writes `/flag.txt` into `.bss`, then
calls the static non-PIE binary's `open`/`read`/`write` wrappers to print the flag.

## 3. Model & time
Solved with **gpt-5.5 thinking**, in roughly **20–25 minutes**.

## 4. Steering / prompts (chain-of-thought)
Identify the unbounded base64 decode into the fixed stack buffer; note the binary is static,
non-PIE, NX, with a stack canary that is re-randomized on every CGI `fork`+`exec` (so it
can't be brute-forced or leaked). Use an invalid-base64 suffix to throw a C++ exception only
*after* the overflow is written, so the exception unwinder — which is canary-blind and
consumes the saved return-address slot — drives control instead of the canary-checked normal
return. Fake an exception landing frame, then ROP `open`/`read`/`write` against the fixed
addresses of the static binary to read `/flag.txt`.
