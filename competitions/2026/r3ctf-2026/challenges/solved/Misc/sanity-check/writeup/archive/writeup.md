# Sanity Check — Archive Writeup

- **Competition:** R3CTF 2026 (ret2shell, challenge id 28)
- **Category:** Misc (inferred — R3CTF does not disclose categories)
- **Flag:** `r3ctf{welcome_to_r3ctf_2026_hope_you_enjoy_our_game!}`
- **Solved by:** operator account `gunsmith` (flag released on the R3CTF Discord)

## Challenge

A standard opening sanity check. The description points to the R3CTF Discord
(`https://discord.gg/hsRa7X9hph`) and states: *"Relevant flags will also be released
on Discord, so please join the server and follow the rules accordingly."* No handout,
no remote service — the flag is published as an announcement in the Discord server.

### Solution

The flag is posted in the Discord `announcement` channel. The operator account had
already submitted it on ret2shell. Codex verified the accepted historical submission:

- `/api/game/1/challenge/28/submit` reported `solved: true`.
- `/api/game/1/team/179/solve` identified accepted solve id `73`.
- `/api/game/1/challenge/28/submit?id=73` returned content
  `r3ctf{welcome_to_r3ctf_2026_hope_you_enjoy_our_game!}` with result `Correct!`.
- A nonce replay verifier re-read that accepted submission and emitted the same flag
  with a fresh nonce before recording it.

### Verification of the negative space (why nothing else yields it)

Before replaying the accepted submission, an automated recon pass confirmed the flag is
not present in normal challenge metadata:

- ret2shell read-only endpoints (`/api/game`, `/api/bulletin`, challenge 28
  detail/`/file`/`/hint`, public team history) — no `R3CTF{...}` present.
- Public Discord invite metadata for both invites resolves to guild *R3CTF 2026*,
  channel *announcement*; the widget is disabled, so message content is not exposed
  without joining.
- Generic user/history/submission platform routes — no flag exposed.
- The one useful platform artifact was the accepted historical submission id, because
  the same authenticated account had already solved the challenge.

Conclusion: legitimately a "join the Discord and read the announcement" freebie.

### Notes

Flag recorded lowercase exactly as accepted (`r3ctf{...}`), despite the series' usual
`R3CTF{...}` presentation — the platform accepted this casing.
