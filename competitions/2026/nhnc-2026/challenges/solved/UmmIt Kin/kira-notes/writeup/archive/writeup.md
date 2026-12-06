# Kira-Notes — UmmIt Kin (500 pts)

**Flag:** `NHNC{n0w_y0u_kn0w_h0w_t0_f0r3ns1c_0x00000Easyyyyyyyyy}`

## Challenge

> Please don't use AI to solve this question.
> Learn instead of letting the agent do it :(
> What is the category? Once you play it, you will know.

(The prompt itself is a wink at the "category" being forensics/OSINT — you only find that out by
actually working the browser-history trail.) No connection string is given; the only handout is a
single browser artifact.

## Recon

The handout was a Firefox profile fragment: `places.sqlite` (+ `-wal`/`-shm` journal files) — the
browser's *History and Bookmarks* database. This is a classic browser-forensics artifact: every
visited URL, its title, visit count, and (via `moz_annotations`/bookmarks) any saved notes live in
this one SQLite file.

Triage approach (`inspect_places.py`): open read-only (`file:...?mode=ro`), enumerate every table's
schema, then grep every text-bearing column across every table for anything flag-shaped or
suspicious (`NHNC{`, `flag`, `kira`, `note`, …). The interesting table is `moz_places`
(`url, title, visit_count, description, preview_image_url`) — dumping every row with any non-null
url/title/description surfaced the full browsing trail as three leads:

1. `https://github.com/UmmItKin/Kira-Notes` — a GitHub repo (the challenge's namesake).
2. `https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw` — a **Proton Drive public share link**.
   Proton share URLs encode the share ID before `#` and a decryption-key fragment after `#`; the
   fragment never leaves the browser (it's not sent to Proton's servers), which is exactly why it
   shows up intact in local history but wouldn't appear in any server-side log — a nice detail for
   why this had to be found via the *browser* artifact specifically.
3. `http://151.158.224.74:31337/` — a live "Retro Hacker Archive" service (a red herring/flavor
   layer: a static Astro site with a fake guestbook, a `kira-notes.countdown368@slmails.com`
   contact, and broken/decoy download links like `/dl/eyeswap.bin`, `notebook-crack.tgz`,
   `kira-sniff.tar.gz` — all 404 or otherwise dead ends; it exists to plant the "Kira" persona and
   the `countdown368` handle, not to hold the actual material).

## Vulnerability / key insight

There's no "vulnerability" in the exploit-primitive sense — this is a **forensics/OSINT chain**:
each artifact is a stepping stone that only reveals the next one once actually inspected, and the
final secret is protected by a password that has to be *discovered*, not brute-forced blind.

The general techniques worth internalizing:

- **`places.sqlite` is a first-class forensic artifact.** Don't just `strings` it — open it as SQL
  and walk `moz_places`/`moz_bookmarks`/`moz_annotations`; history retains full URLs including
  URL fragments (`#...`), which is where secrets that "never touch the server" (like a Proton
  Drive decryption key) end up living.
- **A share-link fragment is a capability, not decoration.** Proton Drive (like many
  zero-knowledge sharing schemes) puts the actual decryption material client-side after `#`
  precisely so their own servers never see it — meaning the *only* way to get it back is from
  something that saw the real browser navigation (history, not server logs).
- **Nested container forensics:** the Proton share held a disk image (`of.img`) — not a flat
  file — inside which was a further-embedded ZIP. This is the standard "onion" pattern in
  forensics challenges: raw bytes → disk image → filesystem/carved artifacts → encrypted archive
  → flag. Byte-signature carving (`PK\x03\x04` … `PK\x05\x06` for a ZIP; `\x89PNG\r\n\x1a\n` …
  `IEND` for a PNG) works even when a proper filesystem-analysis toolchain (`sleuthkit`'s
  `fls`/`fsstat`) isn't available, because ZIP/PNG are self-delimiting container formats you can
  just grep for in a flat byte blob.
- **The password is a story, not a random guess.** An embedded PNG inside the disk image
  (`wtf.png`) contained the string `0x0Kira1337`; a second, visually-cropped PNG in the Proton
  share showed a truncated version of the same string (`OxOKira` — note the *letter* O, a red
  herring for the *digit* 0). Cross-referencing the two clues resolves the ambiguity: the real
  password is the lowercase, digit-0 form `0x0kira1337`.

## Exploitation

Step by step:

1. **Mine `places.sqlite`** for URLs/titles across all tables → recovered the GitHub repo, the
   Proton Drive share, and the challenge service URL (see `inspect_places.py` in the original
   attempt).
2. **Visit the Proton Drive share** `https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw` (Proton's
   public-share viewer). It listed two PNG images (a cropped "backup" screenshot and a
   "not hidden" decoy) plus a 500 MB disk image, `of.img`. All three were downloaded via the
   share's `drive-api.proton.me` endpoints (share ID `00MNVW0SHG`, decryption context from the
   URL fragment).
3. **Carve the disk image.** `of.img` is a raw 524,288,000-byte blob. Byte-scanning for PNG/ZIP
   signatures surfaced an embedded PNG (`wtf.png`) whose visible text read `0x0Kira1337`, and — at
   file offset `0x10980400` — a ZIP local-file-header (`PK\x03\x04`) whose entry name was
   `flag.txt`, terminated by an end-of-central-directory record (`PK\x05\x06`).
4. **Decrypt the ZIP.** The carved ZIP is AES-encrypted (7-Zip/AES256 ZipCrypto extension). Trying
   the visible-but-cropped clue (`OxOKira...`) and case variants first failed
   (`ERROR: Wrong password`); the fuller clue from the embedded PNG, lowercased, succeeded:
   password **`0x0kira1337`**.
5. **Extract `flag.txt` from the decrypted ZIP** → the flag.

Final reproducing script (curated into `writeup/submission/solve/solve.py`; run inside the
project's `ctftools` sandbox so `7z`/p7zip is available):

```python
#!/usr/bin/env python3
"""
Kira-Notes (NHNC 2026, UmmIt Kin) -- carve + decrypt the AES ZIP embedded in of.img.

Usage:
    python3 solve.py [path/to/of.img]

If no path is given, looks for `of.img` next to this script.

`of.img` is a 500MB disk image; it is NOT bundled with this writeup (too large,
and re-downloadable). Fetch it from the Proton Drive share found via
places.sqlite browser history:
    https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw
Download the file listed there named `of.img` (or similar disk-image entry)
and place it alongside this script (or pass its path as argv[1]).

Requires the `7z` (p7zip) CLI on PATH -- available in the project's
`ctftools` sandbox image (`sandbox/box <dir> python3 solve.py`).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PASSWORD = "0x0kira1337"


def main():
    img_path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SCRIPT_DIR / "of.img"
    if not img_path.is_file():
        print(f"disk image not found: {img_path}", file=sys.stderr)
        print("fetch it from the Proton Drive share (see module docstring)", file=sys.stderr)
        return 2

    data = img_path.read_bytes()
    start = data.find(b"PK\x03\x04")
    while start != -1:
        name_pos = data.find(b"flag.txt", start, start + 256)
        eocd = data.find(b"PK\x05\x06", start)
        if name_pos != -1 and eocd != -1:
            size = eocd + 22 + int.from_bytes(data[eocd + 20:eocd + 22], "little") - start
            with tempfile.TemporaryDirectory() as td:
                zpath = Path(td) / "final.zip"
                zpath.write_bytes(data[start:start + size])
                proc = subprocess.run(
                    ["7z", "x", "-so", f"-p{PASSWORD}", str(zpath), "flag.txt"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                output = proc.stdout.decode("utf-8", "replace").strip()
                if output.startswith("NHNC{") and output.endswith("}"):
                    print(output)
                    return 0
        start = data.find(b"PK\x03\x04", start + 1)
    print("flag not recovered", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

Reproducibility notes (since `of.img` is not committed to the repo — 500 MB and re-downloadable):

- Proton Drive share: `https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw` — download the disk
  image entry (`of.img`) from the share listing.
- ZIP password: `0x0kira1337` (lowercase, digit-`0`, no separators).
- Run via `sandbox/box <dir-containing-of.img-and-solve.py> python3 solve.py` (or pass the image
  path as `argv[1]`) — `7z`/p7zip is provided by the sandbox `ctftools` image, not the host.
- Re-verified in isolation for this writeup: script + a freshly-fetched `of.img` (no other repo
  state) reproduces the exact flag string above.

## Flag + lesson

`NHNC{n0w_y0u_kn0w_h0w_t0_f0r3ns1c_0x00000Easyyyyyyyyy}`

It worked because the "flag" was never hidden behind a computational puzzle — it was hidden behind
an **OSINT/artifact-chasing chain**: browser history → share link → nested disk image → carved
encrypted archive → password recovered from a second embedded clue. The reusable lesson: when
handed a browser profile artifact, always mine `places.sqlite` (or `History`/`Cookies` equivalents
for other browsers) for URLs *and* fragments before looking anywhere else — URL fragments are the
one place client-side secrets survive that never reach a server log, and container-format byte
signatures (`PK\x03\x04`/`PK\x05\x06`, PNG magic/`IEND`) let you carve nested artifacts even without
a full filesystem-forensics toolchain on hand.
