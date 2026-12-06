# newbie-crypto — hsuan0223x (500 pts)

**Flag:** `NHNC{c7r_k3y57r34m5_5h0uld_n3v3r_r37urn}`

## Challenge

> Please don't use AI to solve this challenge. :(

No other prompt text was given beyond the flavour line above; the challenge is a pure offline
crypto handout (no remote service / `nc` connection — everything needed is in the zip).

**Handout:** `chal.zip`, containing:

```
dist/
├── chall.py     # the (redacted) source that generated the output
├── public.txt   # CSV of the "known" guest names/seats (name,seat)
└── output.txt   # the actual ciphertexts to attack
```

## Recon

`chall.py` is short and fully readable (the flag itself is redacted to `"NHNC{REDACTED}"` in the
copy we're given, but every other constant/algorithm is real):

```python
KEY = get_random_bytes(16)
NONCE = b"ticket42"
FLAG = "NHNC{REDACTED}"

ATTENDEES = [
    ("hsuan0223x", "H-0223"),
    ("NHNC", "T-0704"),
    ("this_chal_not_need_read_read_read_read_read_read_read_read_read_read_read", "N-0705"),
    ("AI_WILL_SLOP", "C-114514"),
]

def make_guest_ticket(name, seat):
    return json.dumps({
        "event": "modern-crypto-101", "role": "guest",
        "name": name, "seat": seat, "note": "enjoy the workshop",
    }, separators=(",", ":")).encode()

def make_admin_ticket():
    return json.dumps({
        "event": "modern-crypto-101", "role": "admin", "name": "organizer",
        "seat": "ROOT", "note": "priority access granted", "flag": FLAG,
    }, separators=(",", ":")).encode()

def encrypt(ticket):
    cipher = AES.new(KEY, AES.MODE_CTR, nonce=NONCE)
    return cipher.encrypt(ticket).hex()

def main():
    for index, (name, seat) in enumerate(ATTENDEES):
        print(f"guest_cipher_{index} = {encrypt(make_guest_ticket(name, seat))}")
    print(f"admin_cipher = {encrypt(make_admin_ticket())}")
```

`output.txt` gives us the hex ciphertexts for the four guest tickets plus one `admin_cipher`
that contains the flag. `public.txt` gives the plaintext `(name, seat)` pairs for all four guest
tickets — every byte of every guest ticket's plaintext is fully known and reproducible, because
the JSON structure (`event`, `role`, `note`, field order, separators) is fixed and public via the
source.

The one deliberately suspicious detail: `ATTENDEES[2]` has a name deliberately padded to be very
long (`this_chal_not_need_read_read_read_...`), clearly engineered by the author to make one guest
ticket's ciphertext at least as long as the admin ticket's — a strong hint about *why* the
plaintext is chosen that way.

## Vulnerability / key insight

This is a textbook **AES-CTR nonce-reuse** bug. In CTR mode:

$$C_i = P_i \oplus \mathrm{KS}_i, \qquad \mathrm{KS} = E_K(\mathrm{nonce} \,\|\, \mathrm{counter})$$

The keystream $\mathrm{KS}$ depends **only** on the key and the nonce/counter sequence — not on
the plaintext. `chall.py` calls `AES.new(KEY, AES.MODE_CTR, nonce=NONCE)` fresh for *every*
ticket, but `KEY` and `NONCE` (`b"ticket42"`) are both constant across every call in `main()`.
That means every single ciphertext in `output.txt` (all four guest tickets *and* the admin
ticket) was produced by XOR-ing its plaintext against **the exact same keystream**, from byte 0.

The classic consequence of nonce/keystream reuse: if $C_1 = P_1 \oplus \mathrm{KS}$ and
$C_2 = P_2 \oplus \mathrm{KS}$, then

$$C_1 \oplus C_2 = P_1 \oplus P_2$$

— the key cancels out entirely. More usefully here: if you know **any** plaintext $P_1$ for a
given position, you can recover the keystream at that position directly:

$$\mathrm{KS} = C_1 \oplus P_1$$

and once you have $\mathrm{KS}$ for a given byte offset, you can decrypt **any other ciphertext**
that used the same keystream at that offset:

$$P_2 = C_2 \oplus \mathrm{KS}$$

Because we know the full plaintext of all four guest tickets (structure fixed by the source,
data given in `public.txt`), we can recover the keystream for every byte offset that at least one
guest ticket covers. The author engineered `ATTENDEES[2]`'s long name specifically so that one
guest ticket's plaintext is long enough to cover the *entire* length of the admin ticket — meaning
the keystream is fully known for every byte the admin ciphertext needs, letting us recover the
complete admin ticket (and the flag inside it) with no brute force and no cracking of the AES key
at all.

**General lesson:** CTR (and any stream cipher / OTP-style construction — CTR, OFB, RC4, XOR-pad)
is only secure if the (key, nonce) pair is **never reused** across two different plaintexts. A
fixed/hardcoded nonce, or a nonce derived deterministically without a per-message counter, is a
critical bug: an attacker who knows (or can predict/construct) *any* one plaintext under that
keystream can decrypt every other ciphertext sharing it.

## Exploitation

1. Extract `chal.zip` → read `chall.py` to recover the exact JSON encoding rule
   (`json.dumps(ticket, separators=(",", ":"))`) and the four guest `(name, seat)` tuples
   (equivalently available from `public.txt`).
2. Reconstruct each guest ticket's plaintext bytes exactly as the source would produce them.
3. For each guest index `i`, XOR the known plaintext against `guest_cipher_i` from `output.txt`
   to recover the keystream bytes at every offset that ticket covers.
4. Merge the recovered keystream from all four guest tickets (the long ticket #2 alone already
   covers the full length needed); where multiple tickets agree on a byte, sanity-check
   consistency.
5. XOR the merged keystream against `admin_cipher` to recover the admin ticket's plaintext JSON,
   which contains the `flag` field directly.

```python
#!/usr/bin/env python3
# solve/attempt-codex-01/solve_ctr_reuse.py — the script that captured the flag
import ast
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "solve" / "attempt-codex-01" / "extracted" / "dist"
OUT = DIST / "output.txt"
CHALL = DIST / "chall.py"


def encode_ticket(ticket):
    return json.dumps(ticket, separators=(",", ":")).encode()


def make_guest_ticket(name, seat):
    return encode_ticket(
        {
            "event": "modern-crypto-101",
            "role": "guest",
            "name": name,
            "seat": seat,
            "note": "enjoy the workshop",
        }
    )


def recover_attendees():
    src = CHALL.read_text()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "ATTENDEES":
                    return ast.literal_eval(node.value)
    raise RuntimeError("ATTENDEES not found")


def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def main():
    values = {}
    for line in OUT.read_text().splitlines():
        m = re.match(r"(guest_cipher_\d+|admin_cipher) = ([0-9a-f]+)$", line)
        if m:
            values[m.group(1)] = bytes.fromhex(m.group(2))

    streams = []
    for i, (name, seat) in enumerate(recover_attendees()):
        pt = make_guest_ticket(name, seat)
        ct = values[f"guest_cipher_{i}"]
        streams.append(xor_bytes(ct, pt))

    max_len = max(map(len, streams))
    stream = bytearray(b"?" * max_len)
    for pos in range(max_len):
        known = {s[pos] for s in streams if pos < len(s)}
        if len(known) == 1:
            stream[pos] = known.pop()

    admin = xor_bytes(values["admin_cipher"], stream)
    print(admin.decode())
    m = re.search(rb"NHNC\{[^}]+\}", admin)
    if m:
        print("FLAG=" + m.group(0).decode())
    else:
        raise SystemExit("flag pattern not found")


if __name__ == "__main__":
    main()
```

Running it prints the fully-decrypted admin ticket:

```json
{"event":"modern-crypto-101","role":"admin","name":"organizer","seat":"ROOT","note":"priority access granted","flag":"NHNC{c7r_k3y57r34m5_5h0uld_n3v3r_r37urn}"}
```

Re-run from `handout/` + `writeup/submission/solve/` alone (no attempt-folder paths) confirmed
the same output independently — the exploit is fully reproducible from the handout with no need
for the redacted key.

## Flag + lesson

`NHNC{c7r_k3y57r34m5_5h0uld_n3v3r_r37urn}`

It worked because CTR mode's security guarantee rests entirely on the (key, nonce) pair being
unique per message — reuse it and the cipher degenerates into a many-time pad, where any known
plaintext instantly leaks the shared keystream for every other message under it. The flag itself
says it plainly: **CTR keystreams should never return.** Whenever you see a hardcoded/constant
`nonce=` (or IV) passed into a stream-mode cipher across multiple `encrypt()` calls with the same
key, that's an immediate nonce-reuse candidate worth attacking with known/chosen-plaintext XOR
recovery before looking at anything more exotic.
