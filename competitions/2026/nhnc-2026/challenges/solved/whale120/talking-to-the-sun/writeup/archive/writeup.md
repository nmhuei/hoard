# Talking to the Sun — whale120 (500 pts)

**Flag:** `NHNC{its_always_a_good_time_(_to_play_with_python_lower_)}`

## Challenge

> Easy one, all you need is to sing a song.
> Make sure you already local-solved the challenge then go to the instancer.

**Remote:** `https://nhnc-whale.whale-tw.com/` (per-team instancer; a fresh instance is spun up at a
`http://nhnc1.whale-tw.com:<port>/`-style URL after solving a SHA-256 proof-of-work).
**Handout:** `handout/dist.zip` — a small Flask app ("SinGen") plus static assets (`background.jpg`,
`logo.png`) and Jinja templates.

The app lets a registered user pick four words from fixed word-lists, which get assembled into a lyric
line ("`{Name} Said: At {time}, when it {motion} over my {place}, I sit by {seat}.`"). The app then signs
`{"account": ..., "message": ...}` with an ECDSA key and hands the user a `singen.<payload_b64>.<sig_b64>`
token. A `/verify` (and JSON `/api/verify`) endpoint checks the signature and, **only if the signed
`account` field equals the admin account `whale@whale-tw.com`**, returns the flag.

## Recon

- `dist.zip` unpacks to a standard Flask project: `app.py`, `requirements.txt`, `Dockerfile`,
  `docker-compose.yml`, `templates/{base,index,studio,verify}.html`, `static/{background.jpg,logo.png,
  style.css}`.
- **Decoy:** an earlier pass spent significant effort on the two bundled images (`background.jpg`,
  `logo.png`) — full LSB bit-plane sweeps (R/G/B/A, bit 0–3, row/column order, RGB/BGR interleaving, both
  endiannesses), raw PNG-chunk/scanline extraction, `binwalk`/`strings`/`stegseek --seed`, and
  upscaled/sharpened crop inspection of every visible sign/blackboard/logo element. **All of it came back
  negative** — the images are just normal decorative art with no embedded payload. This is a **stego dead
  end**; the actual vulnerability is entirely in `app.py`'s crypto/auth logic, not the assets.
- Reading `app.py` directly (the real recon) surfaces the interesting bits:
  - `CURVE = BRAINPOOLP512r1` (a 512-bit Brainpool curve) — ECDSA signing.
  - `verify_token()` grants the flag iff the *signed* `account` equals `"whale@whale-tw.com"` exactly.
  - `check_account()` validates and *lower-cases* the submitted email:
    ```python
    MAX_ACCOUNT_CHARS = 0x9999     # 39321 — length check happens BEFORE .lower()
    STORED_ACCOUNT_CHARS = 0x10000 # 65536 — truncation cutoff for the STORED value

    def check_account(value):
        account = (value or "").strip()
        if not account or len(account) >= MAX_ACCOUNT_CHARS:
            return False, ""
        if ACCOUNT_RE.fullmatch(account) is None:
            return False, ""
        return True, account.lower()          # <-- returned value is POST-lower

    def stored_account(account):
        return account[:STORED_ACCOUNT_CHARS] # truncates the (already-lowered) account
    ```
  - `nonce_for_account()` derives the ECDSA nonce `k` from the **stored, DB-persisted** account string:
    ```python
    NONCE_PREFIX_BYTES = 48   # 384 bits, deterministic
    NONCE_TAIL_BYTES   = 16   # 128 bits, os.urandom

    def nonce_for_account(account):
        prefix = hashlib.sha384(NONCE_SALT + account.encode("utf-8")).digest()   # fixed for a given account
        while True:
            raw = prefix + os.urandom(NONCE_TAIL_BYTES)     # only the low 128 bits are random
            value = int.from_bytes(raw, "big") % ORDER
            if value:
                return value
    ```
    `ORDER` (the curve order) is ~512 bits, so `k` is composed of a **384-bit deterministic prefix +
    128-bit random tail** — i.e. every signature produced for *the same stored account string* shares the
    same top 384 bits of `k` and only differs in the bottom 128 bits.

## Vulnerability / key insight

Two independent bugs chain together into a full private-key recovery + admin-token forgery.

**Bug 1 — length-check/lower() ordering lets many distinct registrations collide onto one stored
account.** `check_account()` measures the length limit (`MAX_ACCOUNT_CHARS`, ~39k codepoints) on the
*pre-lower* string, but returns (and the caller stores/hashes) the *post-lower* string. The padding
character used here, `İ` (U+0130, LATIN CAPITAL LETTER I WITH DOT ABOVE), is the classic Python/Unicode
casing gotcha: `"İ".lower()` does **not** map 1:1 — it expands to **two** codepoints, `"i" +
COMBINING DOT ABOVE (U+0307)`. So a string built from ~36,000 `İ` characters (well under the ~39k
pre-lower length cap) roughly **doubles** to ~72,000 codepoints after `.lower()` — comfortably over the
`STORED_ACCOUNT_CHARS` (65,536) truncation cutoff used by `stored_account()`.

By registering many accounts of the form `f"a@x.{'İ'*36000}{i:08x}"` (only the trailing 8-hex-digit suffix
differs per registration):
- The **uniqueness check** (`account_fingerprint = sha256(full_lowered_account)`) sees a different full
  string each time, so every registration succeeds as a distinct user.
- The **stored value** (`stored_account(account) = account[:65536]`), used later for signing, truncates
  *inside* the expanded padding region — **before** it ever reaches the differing suffix. Every one of
  these "different" users therefore has the **exact same** `users.account` value in the DB.

This is the ".lower() python" pun in the flag: a naive `str.lower()` expanding a single Turkish/Unicode
"İ" into two characters is enough to desynchronize a length check from the string it actually validated.

**Bug 2 — a fixed nonce prefix per account turns ECDSA into a solvable Hidden Number Problem.** Because
`nonce_for_account()` derives `k`'s top 384 bits deterministically from the (now-colliding) stored account
string, and only its low 128 bits are random, every signature obtained from any of these "different" users
is really a signature under the **same account string**, with nonces `k_i = P + t_i` where `P` (a fixed,
unknown 384-bit-aligned value) is shared and `t_i < 2^128` is small and random. This is *not* classic
nonce-reuse (same `k` twice) — it's a **strongly biased/correlated nonce**: `k_i - k_j` is small (≲2^129)
compared to the ~512-bit curve order.

Standard ECDSA algebra gives, for each signature `(r_i, s_i)` over hash `z_i`:

$$ k_i \equiv z_i s_i^{-1} + r_i s_i^{-1} \cdot d \pmod n $$

Subtracting sample 0 from sample $i$ cancels the shared prefix $P$:

$$ (t_i - t_0) \equiv (a_i - a_0) + (b_i - b_0)\, d \pmod n, \qquad a_i = z_i s_i^{-1},\; b_i = r_i s_i^{-1} $$

Since $t_i - t_0$ is small, this is exactly an instance of the **Hidden Number Problem** (Boneh–Venkatesan):
find the unknown $d$ such that $(b_i-b_0)d + (a_i-a_0) \bmod n$ is small for every sample. This is solved
with a standard HNP lattice: build a basis with each sample's coefficient scaled into a lattice row, reduce
with **LLL**, and find the closest vector to a target with **Babai's nearest-plane algorithm**. The last
coordinate of the closest vector recovers $d$ (up to a sign ambiguity, since $\pm d$ both satisfy the
relation up to how $r$ is defined) — this is the same family of attack used against real-world biased/
partial nonce leaks (Minerva, TPM-Fail-style attacks), just deliberately engineered here via the account-
truncation bug instead of a side channel.

Once the signing scalar `d` is known, the ECDSA private key is fully recovered. Because ECDSA verification
only checks that `(r, s)` is *a* valid signature for the given message under the public key — it does not
care which nonce produced it — an attacker holding `d` can forge a **fresh, arbitrarily-chosen nonce**
signature over `{"account": "whale@whale-tw.com", "message": <anything>}` and pass `verify_parts()`.

## Exploitation

1. **Recon confirms the crypto surface.** `GET /api/info` exposes curve name, group order,
   `nonce_tail_bits` (128), `stored_account_chars` (65536) and `max_account_chars` (39321) — enough to
   size the attack before writing exploit code.
2. **Collect colliding-account signatures.** Register ~24 accounts of the form
   `a@x.{İ×36000}{i:08x}`, log in, and call `POST /api/generate` for each — each call signs a message
   under that account and returns a `singen.<payload>.<sig>` token. Parse `(r, s)` and the (identical,
   post-truncation) `account`/`message` out of every token.
3. **Recover the private scalar `d`.** For each signature compute `a_i = z_i·s_i⁻¹ mod n`,
   `b_i = r_i·s_i⁻¹ mod n`; build the HNP lattice from the pairwise differences, LLL-reduce
   (`fpylll`), Babai-round to the closest vector, and read off `d` from the last coordinate (trying the
   handful of sign/scale candidates it produces).
4. **Forge an admin token.** Pick any nonce `k` (the script derives one deterministically from `d` +
   message for reproducibility — any valid `k` works), compute
   `r = (k·G).x() mod n`, `s = k⁻¹·(z + r·d) mod n` for
   `account = "whale@whale-tw.com"`, pack it as `singen.<b64 payload>.<b64 r||s>`.
5. **Redeem it.** `POST /api/verify {"token": <forged>}` — the service accepts the signature (it verifies
   under the recovered key) and, since `account == ADMIN_ACCOUNT`, returns the flag.
6. **Local proof before spending the live instance:** the exploit was first run end-to-end against a local
   copy of `app.py` (with a placeholder `FLAG`) to confirm the whole chain — collection, recovery, forgery,
   redemption — before solving the PoW and hitting the real instancer-spun instance.
7. **Nonce-verified reproduction:** a second script re-signed a fresh admin token embedding a locally-chosen
   nonce string (e.g. `"nonce gate codex-verify-<random>"`) and confirmed `/api/verify` echoed that exact
   nonce back in `message` alongside the same flag — proof the result was live, not a stale/cached response.

```python
# writeup/submission/solve/crypto_nonce_recover.py — collects signatures from colliding accounts,
# recovers the ECDSA private scalar via LLL + Babai (HNP), forges + redeems an admin token.
# (full script lives at that path; key excerpt below)

def make_account(i: int) -> str:
    # check_account() bounds length BEFORE .lower(); "İ".lower() expands to 2 codepoints
    # ("i" + combining dot above), so ~36000 padding chars pass the pre-lower length check but
    # roughly double past stored_account()'s 65536-codepoint truncation cutoff. Every registration
    # gets a distinct account_fingerprint (uniqueness) but an IDENTICAL stored/signed account.
    return f"a@x.{PAD * PAD_COUNT}{i:08x}"

def recover_private(rows, order, scale_bits):
    # k_i = z_i*s_i^-1 + r_i*s_i^-1 * d  (mod n); nonce k_i shares a fixed 384-bit prefix across
    # all colliding-account signatures, differing only in a random 128-bit tail -> classic HNP.
    # Build an LLL lattice from pairwise differences, Babai-round to the closest vector, and read
    # the recovered scalar d off the last coordinate.
    ...

def sign_with_scalar(d, account, message):
    # Forge a fresh, self-chosen-nonce signature for account="whale@whale-tw.com" using the
    # recovered private scalar d. ECDSA verification never checks WHICH nonce produced (r, s).
    ...
```

```python
# writeup/submission/solve/verify_remote_nonce.py — reproduces the redemption against a live
# instance with a fresh, locally-generated nonce baked into the signed message, and confirms the
# service echoes that exact nonce back alongside the flag (proof of a live, non-cached result).
```

## Flag + lesson

`NHNC{its_always_a_good_time_(_to_play_with_python_lower_)}`

**Why it worked:** two small, independently-plausible mistakes composed into a full key recovery.
Checking a length limit on one form of a string (pre-`.lower()`) while storing/using a *different* form
(post-`.lower()`) let attacker-controlled Unicode casing quirks (`İ` → `i̇`) silently smuggle distinct
identities into one shared, truncated storage value. That shared value then fed a nonce-derivation scheme
that only "adds randomness" in its low 128 bits — turning what looked like independent ECDSA signatures
into a textbook Hidden Number Problem, solvable with a handful of samples and an LLL lattice. **Lesson:**
never validate a length/format constraint on one representation of user input and then persist/consume a
*different* representation (case-folded, normalized, decoded) of that same input — Unicode case-folding
in particular is not length-preserving and not injective. Separately: any ECDSA nonce scheme where an
attacker can force multiple signatures to share nonce bits (deterministic prefix, poor RNG, protocol
replay) collapses to a lattice-solvable HNP instance, regardless of curve size.
