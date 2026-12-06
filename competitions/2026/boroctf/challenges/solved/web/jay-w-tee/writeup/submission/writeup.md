# Jay. W. Tee — web — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{n0_s1gn4tur3_n0_pr0bl3m^^}`

## 1. Solve script

`solve/solve.sh` — base64url-encodes a forged JWT header (`alg:none`) + payload (`role:admin`) with an empty signature, then curls `/admin` with the forged cookie and greps the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The site issues HS256 JWTs with `role:guest`. The server accepts `alg:none` from the token header, skipping signature verification entirely. Forging a token with `{"alg":"none"}` in the header and `{"role":"admin"}` in the payload (empty signature, trailing `.`) and sending it as the `token` cookie grants admin access. `/admin` returns the flag. No secret key needed — the server trusts the attacker-supplied algorithm field.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~10 min (recon + exploit + two self-verifications).

## 4. Steering / particular prompts

The challenge name "Jay. W. Tee" immediately signals JWT. Checked login behaviour (any creds accepted), decoded the issued token, confirmed `/admin` requires `role:admin`, then tested `alg:none` bypass with an empty signature — confirmed the server does not whitelist the algorithm server-side.
