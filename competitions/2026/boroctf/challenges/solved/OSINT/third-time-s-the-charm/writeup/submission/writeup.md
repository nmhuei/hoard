# Third Time's the Charm — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Nightmare_Eclipse}`

## 1. Solve script

No script — fully manual OSINT. See `solve/README.md` for the pivot chain summary.

## 2. TL;DR — vuln + how to solve (≤100 words)

The persona "Nightmare-Eclipse" (Windows Defender zero-day discloser) was banned from GitHub (#1) and GitLab (#2). Their blog `deadeclipse666.blogspot.com` survived both bans and linked to a self-hosted Gitea at `git.churchofmalware.org` — platform #3, the one that "stuck". The handle on that third host is `Nightmare_Eclipse` (underscore). "Third Time's the Charm" = the third code-hosting platform. The flag format's underscore disambiguated from the hyphenated GitHub/GitLab handles and the no-underscore GitHub re-account.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Two attempts — attempt-01 landed a wrong guess (`MSNightmare`); attempt-02 corrected to `Nightmare_Eclipse` via the blog's "churchofmalware" post. Total: ~20 min.

## 4. Steering / particular prompts (chain of thought)

Attempt-01 anchored on a new GitHub account (MSNightmare) as the "third time" — rejected on casing (no underscore) and on the fact that GitHub had already banned him (not a new platform). Attempt-02 re-read "third time's the charm" as a *platform* count rather than an account count, found the blog's "Everything is up again" post pointing to churchofmalware, verified the handle casing from the Gitea profile page, and matched the underscore in the flag format.
