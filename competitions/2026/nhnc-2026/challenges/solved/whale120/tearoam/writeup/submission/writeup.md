<!-- Submission Writeup — short organiser hand-in ticket (submission_writeup: on). -->

# TEARoam — whale120

**Flag:** `NHNC{Cant_afford_2_buy_OpenRo..nAh_TEAR0am_c3rt_so_I_se1f-signed_0ne}`

## 1. Solve script

`writeup/submission/solve/` (curated, minimal reproducing set, run in this order):

1. `solve.py` — recovers the TEARoam CA's RSA private key: known-high-bits Coppersmith
   (`m=87, t=88`, dimension 175, `flatter`-reduced) on `s = p >> 508`, itself decoded via
   BSGS + CRT over the 9 Lucas-sequence discrete-log leaks in the handout's `gen_ca_log.txt`
   (that decoding step is documented, not re-derived, in the Archive Writeup — `s` is given here
   as the already-recovered constant). Prints `p, q, d`.
2. `mint_cert.py` — signs a fresh RadSec server certificate (`server.crt`/`server.key`,
   multi-SAN) with the recovered CA key. **Note:** `server.crt`/`server.key` themselves are
   per-run artifacts (fresh RSA keypair each run) and are not checked in — regenerate with this
   script + the CA key from step 1.
3. `radsec_accept.py` — a rogue RadSec ("RADIUS over TLS") home server that answers every
   Access-Request with Access-Accept, TLS'd with the cert from step 2.
4. `trigger.py` — sends the public EAP-Identity RADIUS request that triggers the flag.

**Infra-dependent, not scriptable:** the live flag additionally requires (a) a publicly
reachable endpoint for `radsec_accept.py` (used a `bore` TCP tunnel, `bore.pub:<port> ->
localhost:2083` — no VPS needed) and (b) attacker-controlled DNS for an invented realm publishing
the exact NAPTR (`aaa+auth:radius.tls.tcp`) → SRV (`_radsec._tcp`) records radsecproxy's RFC 7585
dynamic discovery expects, pointed at that tunnel. These are operator infrastructure steps
(documented in full in the Archive Writeup), not part of the reproducible script set.

## 2. TL;DR (≤100 words)

The TEARoam RADIUS federation trusts a "home server" purely via RFC 7585 dynamic DNS discovery +
TLS chaining to one CA — no per-organization allowlist. The handout's CA-key-generation log leaks
the RSA prime's high bits through a Lucas-sequence discrete-log side channel (BSGS+CRT recovers
`s`); the remaining bits fall to a large (`flatter`-reduced, dim-175) Coppersmith lattice — only 4
bits of slack under the theoretical bound. With the stolen CA key, mint a cert for an invented
realm, publish DNS records pointing at a tunnelled laptop, and any proxied `Access-Accept` releases
the flag.

## 3. Model + time

Recovery/exploit-chain session: GPT-5.5 (Codex harness). Multiple prior T3-ceiling Codex attempts
(protocol/UDP policy probing, DNS/discovery-bypass search, and several Coppersmith parameter
sweeps that fell short of the required lattice size) narrowed the problem before the final,
correctly-tuned Coppersmith run + exploit chain landed the flag — same day as intake, roughly
40-45 minutes of session wall-clock for the winning chain once `s` was in hand.

## 4. Steering / prompts

The operator supplied the decoded leak value directly (`s = p // 2^508`, obtained by solving the 9
discrete logs in `gen_ca_log.txt` and CRTing them) plus the exact exploit-chain plan — Coppersmith
recovery → mint a RadSec server cert → run the rogue home server on a `bore`-tunnelled laptop →
publish attacker DNS (NAPTR/SRV) for an invented realm → trigger with a public EAP-Identity request
— and flagged explicitly that the final trigger step is infra-gated (needs a public endpoint +
controllable DNS, not reproducible inside the sandbox) so the session should record the Coppersmith
result and defer the live trigger rather than burn cycles on it.
