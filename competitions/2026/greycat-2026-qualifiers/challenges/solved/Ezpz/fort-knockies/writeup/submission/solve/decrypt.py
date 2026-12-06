#!/usr/bin/env python3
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
