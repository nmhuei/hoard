# oneline6ryp7o  ·  crypto · 500 pts

## Challenge

how hard can six seven be

```
assert __import__('re').match('SEKAI{[67]{67}}$',flag:=input()) and not int.from_bytes(flag.encode())%~(6+~7)**67
```

## Handout

_(none)_

## Analysis

- `~(6+~7)**67` parses as `~((6 + ~7) ** 67)`, giving modulus `2^67 - 1` because `6 + ~7 == -2`.
- With big-endian `int.from_bytes`, each byte contributes a power of `2^8`; modulo `2^67 - 1`, the 67 body bytes cover every exponent modulo 67 exactly once.
- Starting from the all-`6` body, flipping a body byte from `6` to `7` adds one distinct power of two. The target bitmask `(-base) mod (2^67 - 1)` directly determines which body positions are `7`.
- `solve/attempt-gpt-01/solve.py` self-verifies the flag `SEKAI{6777676667666666677676776776777766777777777776777767777776677666666}` with the original assertion.

## Dead ends

- Brute forcing the `2^67` possible bodies is unnecessary; the modulus turns the body into a direct 67-bit subset-sum/bitmask problem.
