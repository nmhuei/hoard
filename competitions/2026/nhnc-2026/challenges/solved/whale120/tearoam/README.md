# TEARoam  ·  whale120 · 500 pts

## Challenge

TeaGod Technology has recently launched a brand-new enterprise wireless roaming service: TEARoam.

By joining the TEARoam federation, users can log in to the network at different locations using their original organization accounts, without needing to apply for new accounts or remember the password for each venue. For enterprises, schools, and large-scale events, this is a highly convenient solution.

However, convenience usually comes at a cost.
TEARoam’s official plan is extremely expensive, and only authorized organizations are allowed to formally join the federation.

Can you bypass their authorization mechanism and join the system without paying?

udp://tearoam.teagod.tech:1812

Flag format: `NHNC{...}`

Chal by whale120 & chilin.h

## Handout

- `tearoam.tar.gz`

## Analysis

- FreeRADIUS edge requires Message-Authenticator, rejects non-EAP Access-Requests, proxies non-NULL realms to radsecproxy, and only injects `CTF_FLAG` when `control:Proxy-To-Realm` exists and the final reply packet is `Access-Accept`.
- radsecproxy dynamic discovery is configured as `naptr:aaa+auth:radius.tls.tcp`; docs/source behavior indicate NAPTR then SRV discovery, not plain A-record fallback.

- **Solved:** `gen_ca.py`/`gen_ca_log.txt` leak `s = p >> 508` (high ~516 bits of the CA's 1024-bit RSA prime) via a Lucas-sequence discrete-log oracle at 9 small public primes (BSGS + CRT recovers `s` exactly); known-high-bits Coppersmith (`m=87,t=88`, dim 175, `flatter`-reduced -- only 4 bits of slack under the `n^0.25` bound) then recovers `p,q,d`. Mint a RadSec server cert with the stolen CA key, run a rogue home server on a `bore`-tunnelled laptop, publish attacker DNS (NAPTR `aaa+auth:radius.tls.tcp` -> SRV) for an invented realm -- RFC 7585 dynamic discovery trusts any cert chaining to the CA, no per-org allowlist. Full chain + verified recovered key: `writeup/archive/writeup.md`.

## Dead ends

- `attempt-codex-05`: UDP policy probes with realm edge cases, Proxy-State, Service-Type, FreeRADIUS VSA, malformed EAP, EAP State switching, and PAP/EAP mixing did not produce an Access-Accept or flag-bearing Reply-Message.
- `attempt-codex-05`: alternate high-bit RSA factor attempts via fpylll self-test basis, CVP/continued fractions, local bivariate Sage lattice, Sage `small_roots`, and PARI `zncoppersmith` did not recover the CA factor within bounded runs.
- `attempt-codex-06`: passive CT/DNS and radsecproxy source audit found no NAPTR/SRV/name-check bypass; `naptr:` dynamic lookup is internal, realm chars are restricted, and obvious `teagod.tech` realms expose no usable federation records.
- `attempt-codex-06`: fresh fpylll/sympy Coppersmith variants, high-bit interval DFS, quotient-pruned p-prefix search, q-interval Coppersmith, and centered q-interval Coppersmith did not recover the CA factor within bounded runs.
- `attempt-codex-07`: leaked `radsec-client.crt/key` cannot be reused as a RadSec home-server credential; OpenSSL/radsecproxy-equivalent verification rejects it as `unsupported certificate purpose` for serverAuth.
- `attempt-codex-07`: native Sage exact-root Coppersmith, GMP high-prefix DFS to 125M states, direct low-bit Hensel interval lifting, and RSA artifact GCD checks did not recover the CA factor or reveal a shared-prime shortcut.
- `attempt-codex-07` resume: fixed defund bivariate lattices (`m<=3,d<=4`), paired-prefix GMP DFS to 54M states, p-side `flatter` Coppersmith through selected `m=18/19` bases, live TCP RadSec exposure checks, and shifted fpylll lattices did not recover a factor or alternate live bypass.
- `attempt-codex-07` second resume: public wildcard/local-IP DNS services tested (`nip.io`, `sslip.io`, `localhost.direct`, `lvh.me`, `localtest.me`, sample `dynu.net`) did not synthesize the NAPTR/SRV records required by radsecproxy dynamic discovery.
- `attempt-codex-07` third resume: official FreeRADIUS/radsecproxy Message-Authenticator guidance and live probes showed the NULL-realm Access-Challenge already carries `Message-Authenticator` first; no BlastRADIUS-style or radsecproxy 1.11.2 Message-Authenticator bypass was found for the Access-Request path.
- `attempt-codex-07` fourth resume: p-side fpylll BKZ Coppersmith (`m=14,t=14,block=20`) timed out before completing the first useful basis; no factor/root.
