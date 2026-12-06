# ▶ Sanity Check · Misc · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `SEKAI{Hajimete_no_Koi_ga_Owaru_Toki}`

## Challenge
The standard SekaiCTF sanity/freebie. The challenge text welcomes players, states the flag format
(`SEKAI{[\x20-\x7e]+}`), links the rules + Discord, and says plainly:

> The flag for Sanity Check is in `#announcement` channel topic.

No handout, no service to exploit.

## Solution
Join the SekaiCTF Discord (`https://discord.gg/6gk7jhCgGX`) and read the **topic** of the
`#announcement` channel — the flag is posted there verbatim:

```
SEKAI{Hajimete_no_Koi_ga_Owaru_Toki}
```

Submit it. (The romaji reads "Hajimete no Koi ga Owaru Toki" — *"when first love ends"*, a Project SEKAI motif.)

## Notes
- This is intake/orientation, not a security challenge — the point is to confirm you can find the
  flag format and the submission flow works.
- Verified against the platform: the rCTF API returns `badAlreadySolvedChallenge` for this flag on our
  team account, i.e. it is recognised as already accepted (= correct).
