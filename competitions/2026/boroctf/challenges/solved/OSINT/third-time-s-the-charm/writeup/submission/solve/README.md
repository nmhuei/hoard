# Solve — Third Time's the Charm (OSINT)

No automated solve script. This challenge is fully manual OSINT. The pivot chain:

1. Web search on the challenge framing (banned researcher + vulnerability disclosure) → persona: Nightmare-Eclipse.
2. Confirmed two bans: GitHub handle `Nightmare-Eclipse` (~May 23) and GitLab (~May 26).
3. Located off-platform blog: `deadeclipse666.blogspot.com`.
4. Blog post "Everything is up again" (Jun 9) links to `https://git.churchofmalware.org/Nightmare_Eclipse/` — the third hosting platform.
5. Verified handle casing from Gitea page title: `Nightmare_Eclipse` (capital N, capital E, underscore).
6. Underscore matches `boroCTF{user_name}` format → flag: `boroCTF{Nightmare_Eclipse}`.
