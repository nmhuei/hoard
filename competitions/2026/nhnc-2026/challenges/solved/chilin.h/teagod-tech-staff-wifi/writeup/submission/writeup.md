# TEAGod Tech Staff WiFi — chilin.h

**Flag:** `NHNC{Huh...HoW_did_U_10g_iN?_https://zeroday.hitcon.org/vulnerability/ZD-2025-00549}`

## 1. Solve script

`writeup/submission/solve/solve.sh` (curated — takes an issued Actalis P12 + its password and runs the
EAP-TLS auth via `eapol_test`; `writeup/submission/solve/NOTE.md` documents the free-certificate
acquisition prerequisite, since the P12 itself is account-specific and not distributed).

## 2. TL;DR (≤100 words)

The FreeRADIUS handout enables EAP-TLS with `ca_file` pointed at the real, publicly-trusted **Actalis
Authentication Root CA** and no CN/policy pinning — so *any* certificate chaining to that root with a
`clientAuth` EKU is accepted as a valid "staff" credential. We registered a free Actalis `S/MIME MV
Certificate` (email-validated only, no cost) via a disposable `mail.tm` mailbox, downloaded the issued
P12, and authenticated over EAP-TLS with `fragment_size` tuned down (the "packet too large" hint) — the
server replied `Access-Accept` with the flag in `Reply-Message`.

## 3. Model + time

Solved by Codex (`gpt-5.5`), attempt `solve/attempt-codex-02`, following an earlier `gpt-5`
recon/dead-end pass (`attempt-codex-01`) that ruled out bundled-cert reuse, default credentials, and
protocol-level bypasses. Combined wall-clock across both attempts: roughly 2–3 hours (handout
extraction ~03:00 through flag capture ~06:17 same day).

## 4. Steering / prompts

None beyond the standing per-attempt loop instruction to "try a new, untried lane each iteration and
record it in `findings.md`" — the session self-directed from RADIUS/EAP config audit, through several
disproven local/protocol bypasses, to mapping Actalis's official free-certificate storefront and
completing that issuance flow autonomously.
