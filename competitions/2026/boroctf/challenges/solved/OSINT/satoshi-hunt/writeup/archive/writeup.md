# Satoshi Hunt · OSINT · 100 pts

> **Archive Writeup** — the detailed, educational record (Markdown only; no `.tex`/`.pdf`, ADR-0003).
> Audience: future-operator / teammates / portfolio. Long enough that a teammate could reproduce the solve.
> Generated after the operator confirmed the flag was accepted.

**Flag:** `boroCTF{Mount_Fuji}`

## Challenge

> Satoshi Nakamuda always goes on adventures... Where has he gone now...
>
> Flag format: `boroCTF{location}`

No handout files. Remote: none. Pure social-media persona hunt.

## Recon

No files to triage — the challenge is entirely description-based. The persona name **Satoshi Nakamuda** is the only seed. The flag format `boroCTF{location}` narrows the goal to a single place name.

**Platform sweep (all negative except X):**

| Platform | Handle searched | Result |
|---|---|---|
| X / Twitter | @SatoshiNakamuda | **Found** — active account |
| Instagram | satoshinakamuda | Not found |
| TikTok | @satoshinakamuda | Not found |
| YouTube | Satoshi Nakamuda | Not found |
| Threads | satoshinakamuda | Not found |
| Flickr | satoshinakamuda | Not found |

**X account details:**
- Display name: "Satoshi"
- Handle: @SatoshiNakamuda
- Joined: September 2024
- Posts: 3 (text only — Media tab shows 0 images)
- Avatar: photograph of **Chitetsu Watanabe** (a known public figure) — a deliberate distractor; the avatar identity is irrelevant to the flag.

**All 3 posts (read via authenticated browser session):**

| Date | Post text |
|---|---|
| Sep 21 2024 | "The highest point in Japan is breathtaking!" |
| (undated) | "Please leave me. Let me live my final days." |
| May 30 2026 | "Factum est. Nunc me in pace relinquite." (Latin: "It is done. Now leave me in peace.") |

Post #1 (Sep 21 2024) is the unambiguous location clue.

## Vulnerability / key insight

**Technique: social-media persona OSINT (username enumeration + post analysis)**

This is the standard OSINT persona-hunt pattern:

1. **Username enumeration** — take a name seed from the challenge description and search it across likely platforms. Tools like [Sherlock](https://github.com/sherlock-project/sherlock) or [WhatsMyName](https://whatsmyname.app/) automate this; manual search on high-signal platforms (X, Instagram, LinkedIn, GitHub) usually suffices for CTF personas.

2. **Distractor awareness** — CTF persona accounts frequently use a real person's photo as the avatar to add noise. The avatar identity is rarely the flag; the post *content* is. Read every post before pivoting to image analysis.

3. **Implicit geolocation clues** — the clue here is phrased as a geographic superlative rather than a direct place name: "The highest point in Japan." Resolving superlatives (`highest`, `tallest`, `deepest`, `largest`) to a specific named location is a core OSINT micro-skill. The highest point in Japan is **Mount Fuji** ($3{,}776\,\text{m}$), unambiguously.

4. **Flag format matching** — `boroCTF{location}` combined with CTFd's typical token sanitisation signals that spaces are replaced by underscores: `Mount Fuji` → `Mount_Fuji`. When a first attempt with a space is rejected, try underscores next (before camel-case or hyphens).

## Exploitation (step by step)

No code required. The solve is a sequence of manual OSINT steps.

**Step 1 — Username enumeration.**
Search `SatoshiNakamuda` on X: `https://x.com/SatoshiNakamuda`. Account exists with 3 posts.

**Step 2 — Read all posts.**
X can restrict unauthenticated post views. Use the operator's authenticated browser session and navigate to the Tweets tab. Read all 3 posts. Post dated Sep 21 2024 contains the key phrase:

> "The highest point in Japan is breathtaking!"

**Step 3 — Resolve the geographic reference.**
"The highest point in Japan" = **Mount Fuji** ($3{,}776\,\text{m}$ elevation, Shizuoka/Yamanashi prefectures).

**Step 4 — Format the flag.**
`boroCTF{Mount Fuji}` → rejected (space in token).
`boroCTF{Mount_Fuji}` → **accepted**.

No solve script — the entire solve was manual browser navigation.

## Flag & lesson

`boroCTF{Mount_Fuji}`

The challenge teaches two things at once: (1) a one-platform-positive persona hunt where all other platforms return negative — do not stop at the first miss, sweep systematically; (2) the avatar-as-distractor pattern, where a real person's photo is placed on a fictional handle to pull attention away from post content. The actionable takeaway: **on any persona OSINT, ignore the avatar until you have read every post.** Secondary lesson: **always try underscores when a space-containing location is rejected** — CTFd and most flag checkers sanitise spaces to `_` in `{...}` tokens.
