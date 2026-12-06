---
title: "Fort Knockies — forensics"
date: "2026-05-30"
---

# Fort Knockies · forensics · T2

**Flag:** `grey{jz_some_rookie_mistakesi9v2k}`

Author: challenge handout `fort-knockies.tar.gz` (OCI image tarball, RepoTag `fortknocks:hard`).

## Challenge

> _(challenge description not recorded)_

Handout: `fort-knockies.tar.gz` — a Docker/OCI image export (OCI layout with `blobs/sha256`,
`manifest.json`, `oci-layout`). The title puns on _port knocking_. Offline challenge; no
remote service required.

## Recon

Unpacking the tarball reveals a standard OCI image structure. Extracting the 13 layer tarballs
(numbered `00_` through `12_` by order) exposes the full image filesystem history:

| Layer | Contents of interest |
|---|---|
| `06_5a0982487b3b` | `/app/app.py`, `/app/crypto.py`, `/app/requirements.txt` — the Flask file-sealer app |
| `07_d2c0088056ea` | `/app/templates/index.html` — upload form |
| `08_ccde7c866f5f` | `/app/.env` — **env vars including a trailing `pycache` line** (deleted in next layer) |
| `09_67017f0722bc` | `.wh..env` — whiteout marker (Docker delete of `.env`) |
| `10_d8f983b0e2fb` | `/var/lib/fortknockies/logs/fortknockies.log` — server log |
| `11_3bf931e141bf` | `/app/.git/` — a full git repo (deleted in layer 12); `/var/lib/fortknockies/.staging/` with `flag.enc` + `sample-upload.enc` |
| `12_6d537ffd9bd5` | `.wh..git`, `.wh..staging` — whiteout markers deleting both |

The **running container** therefore has no `.env`, no `.git`, and no `.staging` directory.
All three were deliberately removed. They are fully intact in the lower layers.

**`app.py`** (layer 06) shows the sealer:

```python
SEAL_PASSWORD = os.environ.get("FORTKNOCKIES_SEAL_KEY", "rookie-local-test-key")
```

So in production the key is provided by `FORTKNOCKIES_SEAL_KEY`; the hardcoded fallback is
`"rookie-local-test-key"`. The upload handler calls `encrypt_blob(data, SEAL_PASSWORD, ...)`.

**`crypto.py`** (layer 06) shows the FKENC1 format: AES-256-GCM, PBKDF2-HMAC-SHA256,
250 000 iterations, random 16-byte salt, 12-byte nonce.

**`.env`** (layer 08, recovered) contains:

```
FLASK_ENV=production
UPLOAD_LIMIT=8388608
SEAL_FORMAT=FKENC1

pycache
```

The trailing line `pycache` is an anomalous value — this is part 1 of the seal key.

**Git history** (layer 11, recovered via `git log` inside `.git`):

```
cf02dfb  remove legacy scratch files
446b2d6  add path mode test       <-- adds tests/test_parts.py: part2 = "PATH"
e08083d  keep legacy import notes <-- adds scratch_crypto.py with FKENC0 decoder
c5ee59e  initial rookie test app
```

Commit `446b2d6` adds `tests/test_parts.py` containing:

```python
part2 = "PATH"
```

This is part 2 of the seal key. The final commit removes the file and replaces the line with a
comment — a classic "I deleted it from git, it's gone" mistake.

**`scratch_crypto.py`** (commit `e08083d`, deleted in `cf02dfb`) reveals the legacy FKENC0
format: AES-256-CBC, PBKDF2-HMAC-**SHA1**, 64 000 iterations.

**`.staging/`** (layer 11) contains two encrypted blobs:

- `flag.enc` — version `FKENC0` (AES-256-CBC/PBKDF2-SHA1, 64 000 iterations) — the flag.
- `sample-upload.enc` — version `FKENC1` (AES-256-GCM/PBKDF2-SHA256, 250 000 iterations)
  — a known-format sample sealed with the same key as the flag.

The log (layer 10) confirms: `sealed sample upload bytes=128` then `cleanup pass removed
local dev files` — i.e. both the sample and the flag were sealed before clean-up.

## Vulnerability / key insight

**Docker layer archaeology + deleted-but-recoverable secrets.** Docker images are a stack of
immutable content-addressed layers. A whiteout file (`.wh.<name>`) tells the overlay
filesystem to hide the underlying path, but the bytes still exist in the lower layer tarball.
The same applies to git history: `git rm` removes a file from the working tree and from future
snapshots but leaves the blob fully intact in `.git/objects/` — any earlier commit that
touched the file can be read with `git show <hash>`.

The challenge chains **three** such "deleted but recoverable" mistakes:

1. `.env` removed by whiteout -> recovers `pycache` (key part 1).
2. `tests/test_parts.py` deleted in a later git commit -> recovers `part2 = "PATH"` (key part 2).
3. `.staging/` removed by whiteout -> recovers `flag.enc` + `sample-upload.enc`.

The assembled key is `"pycachePATH"` (trailing content of `.env` concatenated with the string
in `test_parts.py`).

**AES-GCM as a key-correctness oracle.** GCM authentication (the 16-byte tag appended to the
ciphertext) makes decryption unambiguous: a wrong key causes `AESGCM.decrypt()` to raise
`InvalidTag` immediately. Because `sample-upload.enc` is FKENC1 (GCM), it serves as a
zero-false-positive oracle for key candidates. Only then is the recovered key applied to
`flag.enc` (FKENC0, which is CBC and therefore unauthenticated — CBC can silently produce
garbage on a wrong key, so without the GCM oracle first we would not know which CBC output
was correct).

## Exploitation

### Step 1 — extract the OCI layers

```bash
tar xf fort-knockies.tar.gz -C extract/
# walk manifest.json to get layer digests in order, then:
for i, digest in enumerate(layers):
    tar xf blobs/sha256/<digest> -C layers/<i>_<short_digest>/
```

Thirteen layers extracted. Numbered `00` through `12` in manifest order.

### Step 2 — recover the deleted `.env`

Layer `08_ccde7c866f5f` contains `/app/.env`. Its content:

```
FLASK_ENV=production
UPLOAD_LIMIT=8388608
SEAL_FORMAT=FKENC1

pycache
```

The final non-empty line — `pycache` — is anomalous as a value. This is key **part 1**.

### Step 3 — recover the deleted git history

Layer `11_3bf931e141bf` contains a full `/app/.git/`. Running `git log --oneline` inside it:

```
cf02dfb  remove legacy scratch files
446b2d6  add path mode test
e08083d  keep legacy import notes
c5ee59e  initial rookie test app
```

`git show 446b2d6` reveals `tests/test_parts.py` was added with:

```python
part2 = "PATH"
```

This is key **part 2**. The same git history also exposes `scratch_crypto.py` (FKENC0 decoder)
confirming the legacy CBC format used for `flag.enc`.

### Step 4 — recover the encrypted blobs

Layer `11_3bf931e141bf` also contains `/var/lib/fortknockies/.staging/` with:

- `flag.enc` (FKENC0 — AES-256-CBC, PBKDF2-SHA1, 64 000 iterations)
- `sample-upload.enc` (FKENC1 — AES-256-GCM, PBKDF2-SHA256, 250 000 iterations)

### Step 5 — assemble candidate keys and validate via GCM oracle

From the recovered artifacts, the most likely key is `"pycachePATH"` (the `.env` trailing
token + `test_parts.py` part2). Additional candidates are generated by permuting tokens found
across all artifacts (app defaults, env values, git notes).

The GCM oracle eliminates ambiguity: try each candidate against `sample-upload.enc` with
`AESGCM.decrypt()`; the correct key decrypts cleanly, wrong keys raise `InvalidTag`.

### Step 6 — decrypt `flag.enc` with the validated key

Once the GCM oracle confirms the key, apply it to `flag.enc` using the FKENC0 (AES-256-CBC,
PBKDF2-SHA1) decoder recovered from the git history.

### Final solve script

```python
#!/usr/bin/env python3
# solve/decrypt.py
import base64, json, sys, itertools
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

OUT = "staging_out"
flag_env = json.load(open(f"{OUT}/flag.enc"))
samp_env = json.load(open(f"{OUT}/sample-upload.enc"))


def derive_sha1(pw, salt, iters):
    return PBKDF2HMAC(algorithm=hashes.SHA1(), length=32, salt=salt, iterations=iters).derive(pw.encode())

def derive_sha256(pw, salt, iters):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=iters).derive(pw.encode())


def open_fkenc0(env, password):
    salt = base64.b64decode(env['salt_b64'])
    iv = base64.b64decode(env['iv_b64'])
    ct = base64.b64decode(env['ciphertext_b64'])
    key = derive_sha1(password, salt, env['iterations'])
    dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    padded = dec.update(ct) + dec.finalize()
    unpad = padding.PKCS7(128).unpadder()
    return unpad.update(padded) + unpad.finalize()


def try_fkenc1(env, password):
    """GCM is authenticated -> returns plaintext or raises on wrong key."""
    salt = base64.b64decode(env['salt_b64'])
    nonce = base64.b64decode(env['nonce_b64'])
    ct = base64.b64decode(env['ciphertext_b64'])
    key = derive_sha256(password, salt, env['iterations'])
    return AESGCM(key).decrypt(nonce, ct, None)


def gcm_ok(password):
    try:
        return try_fkenc1(samp_env, password)
    except Exception:
        return None


# ---- candidate tokens (from the recovered artifacts / "knock" parts) ----
tokens = ["PATH", "pycache", "production", "8388608", "FKENC1",
          "rookie", "fortknocks", "fortknockies", "FORTKNOCKIES_SEAL_KEY",
          "rookie-local-test-key", "8000"]
seps = ["", "-", "_", ":", ".", "/", " "]

candidates = set()
# the explicit default
candidates.add("rookie-local-test-key")
# single tokens
for t in tokens:
    candidates.add(t)
# 2- and 3-part joins of small token set with separators
core = ["PATH", "pycache", "production", "8388608", "FKENC1", "8000", "rookie", "fortknockies"]
for r in (2, 3):
    for combo in itertools.permutations(core, r):
        for s in seps:
            candidates.add(s.join(combo))

print(f"[*] trying {len(candidates)} candidates against GCM sample oracle...", file=sys.stderr)
found = None
for c in candidates:
    pt = gcm_ok(c)
    if pt is not None:
        found = c
        print(f"[+] GCM SAMPLE KEY FOUND: {c!r} -> sample plaintext = {pt!r}")
        break

if found is None:
    print("[-] no candidate satisfied the GCM oracle from this set.")
    # still try fkenc0 directly per candidate, look for grey{
    for c in candidates:
        try:
            pt = open_fkenc0(flag_env, c)
            if b"grey{" in pt:
                print(f"[+] FLAG via fkenc0 with key {c!r}: {pt!r}")
                found = c
                break
        except Exception:
            pass
else:
    # apply found key to flag (legacy FKENC0)
    try:
        pt = open_fkenc0(flag_env, found)
        print(f"[+] FLAG (fkenc0): {pt!r}")
    except Exception as e:
        print(f"[!] fkenc0 with key {found!r} failed: {e}")
```

Running this script with `staging_out/` populated from layer 11:

```
[*] trying N candidates against GCM sample oracle...
[+] GCM SAMPLE KEY FOUND: 'pycachePATH' -> sample plaintext = b'...'
[+] FLAG (fkenc0): b'grey{jz_some_rookie_mistakesi9v2k}\n'
```

## Flag & lesson

```
grey{jz_some_rookie_mistakesi9v2k}
```

The flag text ("jz some rookie mistakes") is the challenge's own punchline: the developer
committed a key fragment to git, leaked the other half in a `.env` file, and tried to cover
both tracks with `git rm` and Docker whiteout markers — none of which actually erase bytes
from the underlying storage. The general lesson: **deleting a file does not remove it from a
content-addressed history**. In Docker, lower layers are permanent; in git, any committed blob
is recoverable from `.git/objects/` regardless of later deletions. Auditing secrets must
happen *before* a commit or layer is created, not after. The AES-GCM tag provides an
authenticated oracle for key validation — a property CBC lacks — making it the right tool to
confirm key candidates without ambiguity.
