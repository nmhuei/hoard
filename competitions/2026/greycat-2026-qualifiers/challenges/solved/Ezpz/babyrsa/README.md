# babyRSA  ·  Ezpz

## Challenge

> Offline crypto challenge — no connection info provided.

## Handout

```
handout/
└── challenge.py
```

## Analysis

- Modulus `N = p^2 * q` (not standard RSA — p is squared).
- `e = 65537`. Parameters N, e, c, p_msb all embedded as comments in `challenge.py`.
- Leaks `p_msb = (p >> 320) << 320` — high 704 bits of the 1024-bit prime p are known; low 320 bits unknown.
- Attack surface: partial-key exposure on p combined with the non-standard modulus structure.

## Dead ends
