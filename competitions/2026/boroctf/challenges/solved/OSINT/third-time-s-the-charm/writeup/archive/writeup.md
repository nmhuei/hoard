# Third Time's the Charm · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Nightmare_Eclipse}`

## Challenge

No handout files — pure OSINT. The prompt: "My friend recently found vulnerabilities that got him banned off two platforms. What's my friend's handle?" Flag format: `boroCTF{user_name}`. The title "Third Time's the Charm" is the central hint: the answer is the handle on the *third* platform the researcher moved to after the first two bans.

## Recon

No files to triage. The only inputs are:

- The challenge prompt (two-platform ban + vulnerability finder).
- The flag format — `boroCTF{user_name}` with an **underscore** separating the two words. This single underscore is a strong casing/delimiter clue: `MSNightmare` (no underscore) is structurally ruled out before submission; the correct answer must contain one.
- The challenge title — "Third Time's the Charm" — which frames the narrative arc: two failures, then a stable third.

## Vulnerability / key insight

This is an **OSINT persona-tracking challenge** built around a fabricated (CTF-injected) security researcher persona. The general technique:

1. **Extract the persona's key fingerprint** from the challenge description ("found vulnerabilities → got banned off two platforms").
2. **Seed a web search** with the most distinctive detail you can infer — here, a hacker who publicly disclosed Windows Defender zero-days and was consequently banned from code-hosting platforms in spring 2026.
3. **Follow the narrative breadcrumb** the challenge title gives you: the *third* platform, not the banned two.
4. **Match the flag format** structurally (underscore present/absent, capitalisation) before submitting — this eliminates decoy handles seen along the way.

The key insight: "Third Time's the Charm" literally means the *third* code-hosting platform. GitHub was #1 (banned), GitLab was #2 (banned); the charm is wherever the researcher landed next. The handle on that third platform is the flag inner value.

## Exploitation (pivot chain)

### Step 1 — Identify the persona

Web search on the challenge framing surfaces the fictional persona **Nightmare-Eclipse**: a researcher credited with disclosing multiple Windows Defender zero-days (BlueHammer, RedSun, UnDefend, RoguePlanet, GreatXML, GreenPlasma) under an anti-Microsoft vendetta narrative, with news items dating April–June 2026.

### Step 2 — Confirm the two bans

- **GitHub** — original handle `Nightmare-Eclipse` (hyphen), account terminated ~23 May 2026.
- **GitLab** — account suspended ~26 May 2026.

These are platforms #1 and #2.

### Step 3 — Find the blog

The researcher's personal blog at `deadeclipse666.blogspot.com` (display name "Dead eclipse", page title "Nightmare Eclipse") serves as the off-platform continuity anchor that survives both bans.

Two key posts dated 9 June 2026:

- "It's patch Tuesday !!!" — "even if they banned my GitLab and Github accounts, they cannot unwrite my code."
- "Everything is up again" — "A huge thanks to churchofmalware for helping us to host our code !!!" → links to `https://git.churchofmalware.org/Nightmare_Eclipse/`

### Step 4 — Verify the third platform

```
curl https://git.churchofmalware.org/Nightmare_Eclipse
```

Returns HTTP 200. The page `<title>` is `Nightmare_Eclipse - Church of Malware Git`; the username span reads `Nightmare_Eclipse`. The profile hosts the complete exploit repo set (BlueHammer, RedSun, UnDefend, RoguePlanet, GreatXML, GreenPlasma, MiniPlasma, YellowKey) — consistent with the persona's blog and news coverage. Identity confirmed.

### Step 5 — Structural check against flag format

| Handle | Platform | Underscore? | Correct? |
|---|---|---|---|
| `Nightmare-Eclipse` | GitHub (banned, #1) | No (hyphen) | No |
| `nightmare-eclips…` | GitLab (banned, #2) | No (hyphen) | No |
| `MSNightmare` | GitHub re-account | No | No |
| `NightmareEclipse` | git.projectnightcrawler.dev (mirror) | No | No |
| **`Nightmare_Eclipse`** | **git.churchofmalware.org (#3)** | **Yes** | **Yes** |

The underscore in `boroCTF{user_name}` matches exactly `Nightmare_Eclipse`.

No solve script is needed — this is pure manual OSINT.

## Flag & lesson

```
boroCTF{Nightmare_Eclipse}
```

**Why it worked:** the challenge title encodes the answer structure ("third time" = third platform). Once you locate the persona's off-platform continuity anchor (the blog), you get a direct pointer to the third host. Structural matching against the flag format's underscore eliminates all decoy handles cleanly.

**General lesson for OSINT persona challenges:** (1) titles are not flavour — they encode the pivot depth; (2) always check personal blogs / off-platform anchors that survive account terminations; (3) the flag format's punctuation/casing is a free filter — eliminate structurally incompatible candidates before submission.
