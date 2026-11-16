# Pwn Challenge 4 - Analysis

## Challenge

- Category: Pwn
- Challenge ID: 96
- Description: `The Free Tier Is Guarded by a Counter That Is Also Very Small and Very Sincere.`
- LAN instance used during analysis: `nc 172.31.102.101 10150`

The service exposes two actions:

1. request API tokens;
2. enter an admin panel using a premium token.

The important point is that there are **two independent weaknesses**: the
free-tier counter accepts values that reach the "unlimited" path, and the
premium token itself is predictable from wall-clock time.

## 1. Counter behavior

Black-box probing produced these relevant results:

| Input | Observed result |
| --- | --- |
| `1` .. `100` | processed normally |
| `101` | rejected as over free-tier limit |
| `-1` | rejected |
| `0` | `Unlimited mode unlocked!` and a `VIP-XXXXXXXX` token is issued |
| `2147483648` | displayed as `Processing 0 tokens...`, then unlocks unlimited mode |
| non-numeric text | also behaves as zero in the tested service |

The `2147483648 -> 0` observation is consistent with a 32-bit
conversion/wraparound bug. Without the challenge binary we cannot prove the
exact C conversion routine, so the writeup relies on observable behavior
rather than claiming a specific function such as `atoi` or `strtol`.

Role of this bug: it gives us a convenient way to make the service disclose a
premium token. It is not sufficient by itself, because the disclosed token is
not persistent.

## 2. The issued token immediately becomes invalid

Example:

```text
Processing 0 tokens...
Unlimited mode unlocked!
Premium token issued: VIP-B40391CE
```

Submitting that exact token on the next connection returned:

```text
Invalid token. Access denied.
```

That strongly suggests the admin verifier does not compare against stored
session state. Instead, it recomputes the expected token from changing global
state.

## 3. Time correlation

Repeatedly requesting a token showed that its 32-bit suffix changes with the
Unix clock. One captured sample was:

```text
Premium token issued: VIP-B4038E55
local epoch: 1789800634 = 0x6AAE30BA
```

XORing the suffix with the timestamp reveals a constant:

```text
0xB4038E55 XOR 0x6AAE30BA = 0xDEADBEEF
```

Therefore the token construction is:

```text
VIP-%08X( (uint32_t)time(NULL) XOR 0xDEADBEEF )
```

This also explains why replaying an issued token fails after the second
changes: the admin code recomputes a new expected value.

## 4. Forging the current admin token

For the current timestamp `t`, compute:

```python
token = f"VIP-{((t & 0xffffffff) ^ 0xDEADBEEF):08X}"
```

Because the client and challenge container can differ by a few seconds and a
connection takes time, test a small window around the client's current epoch.

During exploitation, the accepted candidate was:

```text
VIP-B4038E2A
```

and the service returned:

```text
Token verified!
Your secret flag: flag{ce393649-a11d-4c99-8066-96d7985cb32b}
```

## Why the exploit works

The counter bug is an **entry point/oracle**: it exposes a supposedly premium
credential. The more important authentication flaw is that this credential
has almost no entropy. Unix time is public and the XOR mask is recoverable
from one known timestamp/token pair.

XOR does not make predictable input secret. Once the mask is known, every
future token can be generated.

A secure design would generate premium tokens from cryptographically random
bytes and store/validate them server-side, or use a keyed MAC over explicit
claims and expiration data. The token verifier should not use raw wall-clock
time plus a fixed reversible constant as authentication.

## Reproduction

Run:

```bash
python3 solver/solve.py 172.31.102.101 10150
```

The solver generates the current time-based token and tests a small +/- time
window until the admin panel returns the flag.

The original reconnaissance script is retained as `script/probe.py`.
