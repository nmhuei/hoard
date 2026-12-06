# caexor  ·  Crypto

## Challenge
> Caesar Ciphers are old school. How about Caesar Ciphers with Xor and Friends?

Connection: `nc challs.nusgreyhats.org 37267`

## Handout
```
handout/
└── chal.py
```

## Analysis
- Custom `word` class over a 29-symbol alphabet `a..z { | }` (values 0–28). Ops: `+` = add with carry mod 29 (big-endian positional, base 29); `*` = repeated addition / shift-and-add multiply; `^` = position-wise `(a ^ b) % 29`.
- `caexor(s)`: Merkle–Damgård-ish compression. Init `h="greyctfisawesome"`; consts `c="cryptoisverycool"`, `f="{|}helloworld{|}"`. For each 2-char chunk of `s`: `h += c; h *= f; h ^= word('a'*14 + chunk)`. Returns 16-symbol `h`.
- Goal: find preimage `s` with `caexor(s) == TARGET("gimmeflagthankuu")`, where `s` is even length, `len(s) >= 24`, must not start with `'a'`, and contains none of `{ | }`. Flag only if `len(s) <= LEN` (LEN=15 locally → impossible locally; different on remote).

## Dead ends
- `LEN=15` locally makes it appear impossible; real LEN on remote is ≥24 (global minimum for the hash structure).
