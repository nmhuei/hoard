# Johnny Boy · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{L@_R11pP3r;}`

## Challenge

A sysadmin quit after the company's third data breach. Their encrypted log archives are needed, and
we're told they "used pretty similar passwords each time." Four WinZip-AES-256 encrypted zips are
provided (offline challenge, no network service):

- `handout/a_USE.zip`
- `handout/b_JOHN.zip`
- `handout/c_THE.zip`
- `handout/d_RIPPER.zip`

## Recon

**Filename hint:** reading the filenames in order spells out `USE JOHN THE RIPPER` — a direct
instruction to use the classic password-cracking tool. Each zip contains a single `.log` file.

**Container format analysis (`unzip -v` / hexdump):** all four zips use **WinZip AE-3 AES-256**
encryption (compression method `0x63 = 99`, extra-field header `0x9901`, strength byte `3`). The
AES-256 WinZip format stores per-file:

- a 16-byte random salt
- a 2-byte **password verifier** (PV) derived from the KDF
- the AES-CTR ciphertext
- a 10-byte truncated HMAC-SHA1 authentication tag

**Sandbox tooling gap:** John the Ripper 1.8.0 (system package, no jumbo build) cannot crack
`$zip2$` AES hashes. `hashcat` mode 13600 (`WinZip`) requires OpenCL; under Rosetta2
(Apple Silicon), `pocl` loads in `clinfo` but the hashcat kernel build hangs. Both standard tools
were dead ends.

## Vulnerability / key insight

Two orthogonal weaknesses combine:

1. **The filename hint:** `USE JOHN THE RIPPER` leaks the intended approach. This is a classic CTF
   meta-puzzle layer — the answer to "what tool to use" is baked into the challenge's own asset
   names. Always read filenames, directory names, variable names, and strings before diving into
   the crypto.

2. **Password reuse with trivial mutation:** the challenge description says the sysadmin "used
   pretty similar passwords each time." This means cracking the first zip (easiest password) gives
   a seed for guessing the rest via **word-mangling rules** — a standard John the Ripper
   technique (`--rules=best64` / `--rules=jumbo` etc.) that applies character substitutions,
   appends, prepends, and toggles to every candidate from a wordlist.

**General technique — WinZip AES KDF:** the key derivation is
$\text{dk} = \text{PBKDF2-HMAC-SHA1}(\text{pw}, \text{salt}, 1000, 2 \cdot k + 2)$
where $k$ is the AES key length (32 for AES-256). The derived key bytes are:
- $\text{dk}[0:k]$ — AES encryption key
- $\text{dk}[k:2k]$ — HMAC-SHA1 authentication key
- $\text{dk}[2k:2k+2]$ — 2-byte password verifier (PV)

The PV provides a fast false-positive filter: wrong passwords pass the PV check with probability
$1/2^{16} \approx 1.5 \times 10^{-5}$. The **HMAC tag** ($10$ bytes) is the authoritative check
— verify it after any PV match to eliminate false positives.

## Exploitation

### Step 1 — Extract WinZip AES fields

`mkhash.py` parses each zip's local file header, locates the `0x9901` extra field, reads the
strength byte, and prints salt + PV + ciphertext + auth tag in the `$zip2$` wire format (for
reference, though john/hashcat couldn't run these).

### Step 2 — Python cracker with HMAC verification

`crack_hmac.py` implements the WinZip AES KDF directly in Python with `multiprocessing.Pool`
(14 cores). For each password candidate it:

1. Derives the key block with `hashlib.pbkdf2_hmac('sha1', pw, salt, 1000, 2*kl+2)`.
2. Extracts the 2-byte PV and checks it — skip if mismatch (fast reject).
3. On a PV hit, derives the HMAC key and computes `hmac.new(mac_key, enc, sha1).digest()[:10]`.
4. Confirms against the stored 10-byte auth tag — this is the true acceptance criterion.

Wordlist: `rockyou.txt`. For zips `a_USE` and `b_JOHN` the passwords appeared directly in the
wordlist. For `c_THE` and `d_RIPPER`, chip-themed mutations of earlier passwords were tried (a
hand-crafted `mangled.txt` with variations like `chip`, `chips`, `fishandchips`, `sunchips`,
`chip!`, `Chip!`, etc.).

### Recovered password chain

| Zip | Password | Content |
|-----|----------|---------|
| `a_USE.zip` | `chips` | `USE.log` — filler |
| `b_JOHN.zip` | `fishandchips` | `JOHN.log` — story text |
| `c_THE.zip` | `sunchips` | `THE.log` — story text |
| `d_RIPPER.zip` | `chip!` | `RIPPER.log` — **contains the flag** |

### Step 3 — Recover the flag

`RIPPER.log` contains a sysadmin message ending with:

```
[2026] SYSADMIN MESSAGE "boroCTF{L@_R11pP3r;}
```

The trailing `"` is the log file's quotation mark, not part of the flag.

### solve script

```python
# solve/attempt-claude-01/crack_hmac.py
import struct, sys, hashlib, hmac, glob, os
from multiprocessing import Pool, cpu_count, Array

SALT_LEN = {1:8, 2:12, 3:16}
KEY_LEN  = {1:16, 2:24, 3:32}

def parse(path):
    data = open(path,'rb').read()
    csize = struct.unpack('<I', data[18:22])[0]
    fnlen = struct.unpack('<H', data[26:28])[0]
    eflen = struct.unpack('<H', data[28:30])[0]
    off = 30
    fname = data[off:off+fnlen].decode(); off+=fnlen
    extra = data[off:off+eflen]; off+=eflen
    i=0; strength=None
    while i < len(extra):
        hid = struct.unpack('<H', extra[i:i+2])[0]
        hsz = struct.unpack('<H', extra[i+2:i+4])[0]
        body = extra[i+4:i+4+hsz]
        if hid==0x9901:
            strength = body[4]
        i += 4+hsz
    sl = SALT_LEN[strength]
    salt = data[off:off+sl]
    pv = data[off+sl:off+sl+2]
    enc_len = csize - sl - 2 - 10
    enc = data[off+sl+2:off+sl+2+enc_len]
    auth = data[off+sl+2+enc_len:off+sl+2+enc_len+10]
    return os.path.basename(path), strength, salt, pv, enc, auth

TARGETS = []
def init(t, f):
    global TARGETS, FOUND
    TARGETS=t; FOUND=f

def check_chunk(chunk):
    out=[]
    for pw in chunk:
        for idx,(label,strength,salt,pv,enc,auth) in enumerate(TARGETS):
            if FOUND[idx]: continue
            kl=KEY_LEN[strength]
            dk=hashlib.pbkdf2_hmac('sha1',pw,salt,1000,2*kl+2)
            if dk[2*kl:2*kl+2]!=pv: continue
            aes_key=dk[:kl]; mac_key=dk[kl:2*kl]
            mac=hmac.new(mac_key,enc,hashlib.sha1).digest()[:10]
            if mac==auth:
                out.append((label,pw))
    return out

if __name__=='__main__':
    paths=sorted(glob.glob(sys.argv[1])); wl=sys.argv[2]
    targets=[parse(p) for p in paths]
    found=Array('b',[0]*len(targets))
    with open(wl,'rb') as f:
        words=[l.rstrip(b'\r\n') for l in f]
    chunks=[words[i:i+2000] for i in range(0,len(words),2000)]
    results={}
    with Pool(cpu_count(),initializer=init,initargs=(targets,found)) as pool:
        for res in pool.imap_unordered(check_chunk,chunks):
            for label,pw in res:
                if label not in results:
                    results[label]=pw
                    print("FOUND",label,repr(pw),flush=True)
                    idx=[t[0] for t in targets].index(label); found[idx]=1
            if all(found):
                pool.terminate(); break
    for t in targets:
        if t[0] not in results: print("NOT FOUND",t[0],flush=True)
```

Run: `python crack_hmac.py 'handout/*.zip' /path/to/rockyou.txt`

For `d_RIPPER.zip` (password `chip!` not in rockyou), a chip-themed mutation list was used as the
wordlist argument instead.

## Flag & lesson

`boroCTF{L@_R11pP3r;}`

**Why it worked:** the challenge layers two classic CTF patterns — a filename-encoded meta-hint
(`USE JOHN THE RIPPER`) and password-reuse with short mutation distance. When standard tools are
unavailable or broken (john no-jumbo, hashcat no-OpenCL), implementing the crypto primitive
directly in Python is both feasible and instructive. The WinZip AES KDF is standard PBKDF2 with
a 2-byte fast-reject verifier; always follow a verifier hit with the full HMAC check to eliminate
false positives before trusting a candidate.

**Lesson for the archive:** when `john`/`hashcat` fail on WinZip AES-256, drop to a Python
PBKDF2+HMAC-SHA1 cracker — the KDF is 6 lines of `hashlib`; parallelize with
`multiprocessing.Pool` over `rockyou` chunks; the 10-byte HMAC tag is the ground truth, not the
2-byte PV verifier.
