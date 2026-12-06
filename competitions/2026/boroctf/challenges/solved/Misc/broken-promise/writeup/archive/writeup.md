# Broken Promise · Misc · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{s0rry_w1sh_w3_c0uld_g0_t0_th3_m00n_t0g3th3r}`

## Challenge

> My friend David has been sobbing uncontrollably recently. He even changed his socials to "SandevastedMoonboy".

No handout files. Remote: none (OSINT/Misc — clue is embedded in the description).

## Recon

The description gives one pivot: the social-media handle **SandevastedMoonboy**. "Sandeva" is a portmanteau referencing *Cyberpunk: Edgerunners* — the character **David Martinez** and **Katsuhiro Hamasaki** (a.k.a. Sandevistan, the cyberware). "Moonboy" is an allusion to Lucy's goal (going to the moon). The handle also contains the word **sobbing** → it is encoding sadness (and a hidden message).

Searching for `SandevastedMoonboy` on Reddit surfaces a single account:

- **u/SandevastedMoonboy** — created May 26 2026, karma 2.
- One post in **r/Edgerunners**: *"Just finished Cyberpunk for the first time..."*

Note: `reddit.com` hard-blocks automated/headless fetch (403) and may be safety-restricted in some sandboxes. Use a **Redlib** mirror (e.g. `https://redlib.perennialte.ch/user/SandevastedMoonboy`) to read the page programmatically.

The post body looks like ordinary text, but contains **416 zero-width characters** inserted immediately after the word "Just". A Google Drive link also appears in the post but is a red herring.

## Vulnerability / key insight

This is a **zero-width character steganography** (ZWC stego) challenge — a technique where invisible Unicode code points are inserted into plaintext to encode binary data:

| Code point | Binary digit |
|---|---|
| `U+200B` (ZERO WIDTH SPACE) | `0` |
| `U+200C` (ZERO WIDTH NON-JOINER) | `1` |

$416$ hidden characters $= 52$ bytes $= 52 \times 8$ bits. Grouping into 8-bit (one byte) blocks and mapping each bit from the codepoint scheme above yields ASCII text — which decodes directly to the flag.

General lesson: whenever a CTF challenge points to social media text with no handout, look for hidden channels in the Unicode layer. Strip all printable characters and inspect what remains — invisible characters (ZWC, ZWJ, ZWNJ, BOM) often carry binary-encoded payloads. Tools like `zwsp-steg` or a simple Python filter (`unicodedata.category(c) == 'Cf'`) extract them.

## Exploitation

Step-by-step (fully manual; no binary/service):

1. **Find the account.** Search for `SandevastedMoonboy` on Reddit (or directly navigate to `/user/SandevastedMoonboy` via a Redlib mirror).

2. **Fetch the post body.** Retrieve the raw HTML/text of the r/Edgerunners post. The visible text starts with "Just finished Cyberpunk for the first time...".

3. **Extract zero-width characters.** Filter the post text for Unicode format characters (category `Cf`). The 416-character sequence begins right after "Just".

4. **Map to bits.** For each hidden character:
   - `U+200C` → `1`
   - `U+200B` → `0`

5. **Group into bytes.** Take each group of 8 bits, convert to an integer, then to the corresponding ASCII character.

6. **Read the flag.** The decoded string is:

```
boroCTF{s0rry_w1sh_w3_c0uld_g0_t0_th3_m00n_t0g3th3r}
```

A quick Python decoder for step 3–5:

```python
# decode_zwc.py — given the raw post text in `raw`
ZWC_MAP = {'‌': '1', '​': '0'}

bits = ''.join(ZWC_MAP[c] for c in raw if c in ZWC_MAP)
flag = ''.join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8))
print(flag)
# boroCTF{s0rry_w1sh_w3_c0uld_g0_t0_th3_m00n_t0g3th3r}
```

The solve was completed manually (fetch via browser / Redlib mirror + manual inspection), confirmed by the CTFd `auto` submission returning `correct`.

## Flag & lesson

```
boroCTF{s0rry_w1sh_w3_c0uld_g0_t0_th3_m00n_t0g3th3r}
```

The thematic camouflage (grief-posting about an anime finale) makes the post look organic. The lesson: in OSINT/Misc challenges involving social-media text, always run the raw text through a zero-width character extractor before assuming there is no hidden payload. Two-codepoint ZWC stego ($\{U+200B, U+200C\}$) is the most common variant, but watch for larger alphabets ($\geq 3$ codepoints for denser encodings). The Google Drive link was a deliberate distraction to soak up time — note the redirect and move on.
