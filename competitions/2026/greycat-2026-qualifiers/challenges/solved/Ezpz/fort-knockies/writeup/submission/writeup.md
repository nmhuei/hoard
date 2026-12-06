# Fort Knockies — Ezpz — 100 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.
> Generated only after the operator confirms the flag was accepted. At end of competition all
> Submission Writeups are collected into one category-arranged ZIP (`toolkit/package-submissions.sh`).
> A **curated** `solve/` (only the scripts/artifacts that actually capture the flag) is ported
> here at flag-confirm time — *not* a mirror of the messy working `solve/` (D3).

**Flag:** `grey{jz_some_rookie_mistakesi9v2k}`

## 1. Solve script
See `solve/decrypt.py` (curated). It reads the two recovered blobs in `solve/staging_out/`
(`flag.enc`, `sample-upload.enc`), brute-forces seal-key candidates against the authenticated
GCM sample as an oracle, then decrypts the legacy CBC `flag.enc` with the confirmed key.

## 2. TL;DR — vuln + how to solve (≤100 words)
The handout is an OCI image tarball. "Deleted" secrets survive in lower layers: extract the 13
layers and recover the whiteout-deleted `.env` (trailing line `pycache` = key part 1), the
git-deleted `tests/test_parts.py` (`part2 = "PATH"` = key part 2), and the whiteout-deleted
`.staging/` (`flag.enc` FKENC0 AES-CBC/PBKDF2-SHA1, `sample-upload.enc` FKENC1 AES-GCM). Assemble
`pycachePATH`; the GCM tag confirms the key unambiguously against the sample, then the same key
decrypts the CBC flag. Docker layers and git objects are immutable — deletion never erases bytes.

## 3. Model used + how long it took
Model: Claude Opus (T2). Time: not recorded (single solve pass on 2026-05-30).

## 4. Steering / particular prompts (chain of thought)
Recognise the handout as a Docker/OCI export (`blobs/sha256`, `manifest.json`, `oci-layout`) and
note the title puns on *port knocking* / "rookie mistakes". Steering that mattered: walk
`manifest.json` to extract layers in order, then diff per-layer filesystems for whiteout
(`.wh.<name>`) markers and a committed-then-deleted `.git`. Recover all three "deleted but
present" artifacts (`.env`, git `test_parts.py`, `.staging/`), concatenate the two key fragments,
and use the authenticated GCM sample as a zero-false-positive oracle before applying the key to
the unauthenticated CBC `flag.enc`.
