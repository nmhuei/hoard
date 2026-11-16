# Writeup: Pwn Challenge 4

| Property | Value |
| :--- | :--- |
| **Category** | `Pwn` |
| **Challenge ID** | `96` |
| **Points** | `100` |
| **Difficulty** | `easy` |
| **Instance used** | `nc 172.31.102.101 10150` |

## Challenge overview

The service is a small "VinAI API Token Counter" with two menu choices:

```text
1. Request tokens
2. Admin panel
```

The free tier claims to allow at most 100 tokens per request. The goal is to
reach the admin panel and recover the flag.

The key is not one isolated bug but a chain:

1. the token-count input can reach an unintended "Unlimited mode" path;
2. the resulting premium credential is generated from predictable wall-clock
   time;
3. the admin verifier recomputes that predictable value instead of validating
   a random persistent secret.

## Reconnaissance

Relevant black-box results:

| Input to "Request tokens" | Result |
| --- | --- |
| `1` .. `100` | processed normally |
| `101` | rejected as over the free-tier limit |
| `-1` | rejected |
| `0` | unlocks unlimited mode and prints a premium token |
| `2147483648` | becomes `Processing 0 tokens...` and unlocks unlimited mode |
| non-numeric text | behaved as zero in testing |

The `2147483648 -> 0` behavior is consistent with a 32-bit
conversion/wraparound issue. Because no challenge binary/source was provided,
the exact C parsing function cannot be proven from black-box behavior alone.

An example disclosure was:

```text
Processing 0 tokens...
Unlimited mode unlocked!
Premium token issued: VIP-B4038E55
```

### Why the leaked token alone is not enough

Replaying the exact token on the next connection failed:

```text
Invalid token. Access denied.
```

So the service is not treating the printed value as a normal stored session
credential. This suggests that the admin verifier derives its expected token
from changing state.

## Recovering the token formula

Collecting several issued values showed that the suffix changes in sync with
Unix time. One sample gave:

```text
token suffix = 0xB4038E55
Unix epoch   = 1789800634 = 0x6AAE30BA
```

XOR the two values:

```text
0xB4038E55 ^ 0x6AAE30BA = 0xDEADBEEF
```

Therefore the recovered behavior is:

```text
token_suffix = ((uint32_t)time(NULL)) ^ 0xDEADBEEF
token        = "VIP-" + uppercase_hex_8(token_suffix)
```

Equivalent Python:

```python
ts = int(time.time())
token = f"VIP-{((ts & 0xffffffff) ^ 0xDEADBEEF):08X}"
```

The fixed XOR constant explains both observations:

- a token can be predicted from public time;
- a previously printed token becomes invalid when the verifier's current
  second changes.

XOR is reversible, so applying a fixed XOR mask to a predictable timestamp
does not create authentication entropy.

## Exploitation

Generate candidate tokens around the current local timestamp. A small
positive/negative window is useful because the challenge container clock and
the client clock can differ slightly, and each TCP attempt consumes time.

During the solve, the accepted candidate was:

```text
VIP-B4038E2A
```

The admin panel returned:

```text
Token verified!
Your secret flag: flag{ce393649-a11d-4c99-8066-96d7985cb32b}
```

The final solver automates this:

```bash
cd ~/Workspace/CTF/CTF_Da_Nang_2026/Pwn/Pwn_Challenge_4
python3 solver/solve.py 172.31.102.101 10150 --window 8
```

## Security impact / design lesson

The counter bug is useful as a **token oracle**: it exposes a supposedly
premium credential and makes the token-generation scheme observable.

The decisive authentication weakness is the token construction itself. Unix
time has essentially no secrecy, and `0xDEADBEEF` is a fixed reversible mask.
After one timestamp/token pair is known, future admin tokens are predictable.

A secure implementation should use cryptographically random bearer tokens
stored server-side, or a keyed MAC over explicit claims/expiry data. The
free-tier count should also be parsed with strict range checks before any
narrowing integer conversion.

## Files

- [`../solver/solve.py`](../solver/solve.py): final reusable exploit.
- [`../script/probe.py`](../script/probe.py): original protocol probe.
- [`../script/analysis.md`](../script/analysis.md): detailed technical notes.
- [`../flag.txt`](../flag.txt): recovered flag.

## Flag

```text
flag{ce393649-a11d-4c99-8066-96d7985cb32b}
```
