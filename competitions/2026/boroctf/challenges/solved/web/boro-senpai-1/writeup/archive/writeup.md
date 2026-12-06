# boro-senpai 1 · web · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{3l_psY_c0ngR00!}`

## Challenge

> Muhahaha! The Organization thinks they can silence me, but I, Hououin Kyouma, have uncovered
> a lead. My assistant — the self-proclaimed neuroscience prodigy — harbors a secret so
> embarrassing it could shake the very fabric of her dignity. An old @channel handle. Find it,
> and her profile is yours. El. Psy. Kongroo.

Remote: `https://w03xj6cjsucj.boroctf.com`

No handout files. Pure web recon.

## Recon

The app is a fictional imageboard called **@channel** (a riff on 4chan/2chan) themed around the
anime *Steins;Gate*. The logged-in user is `hououin_kyouma` (Rintaro Okabe's alter ego). The
challenge flavour directs us to find an "old @channel handle" belonging to his assistant — Kurisu
Makise ("the self-proclaimed neuroscience prodigy").

Browsing the board's `/sg/ — Steins;Gate & Science General` thread listing (`GET /`) reveals
five active threads. In two of them a poster using the handle **`KuriGohanandKamehameha`** makes
highly-technical, in-character responses about temporal mechanics and physics — posting style and
knowledge domain clearly identify her as Kurisu. The handle is a parody of Goku's moves from
*Dragon Ball Z*, an embarrassing fandom reference that fits the flavour text exactly.

## Vulnerability / key insight

This is a classic **IDOR / unauthenticated profile enumeration** pattern: the app exposes user
profile pages at a predictable URL `/profile/<username>` with no access control. Once the target
username is known, any viewer — authenticated or not — can fetch the full profile.

The general technique:

1. **Enumerate usernames from public content.** Message boards, comment sections, social
   platforms, and forums routinely leak handles in posts, replies, or @-mentions. Even if the
   profile route requires knowing the exact handle, you can derive it from observable posts.
2. **Try the obvious URL pattern.** `/profile/<user>`, `/user/<user>`, `/u/<user>`, `/~<user>`
   are idiomatic and frequently unguarded.
3. **The flag lives in the profile, not in the posts.** The board posts contain no flag; the
   payload is a private "personal note" field on Kurisu's profile card — visible only to anyone
   who knows to look at that URL.

The challenge models a real-world scenario: a forgotten or embarrassing username on one platform
can link to a profile on the same platform that exposes private information the user considered
safe because they thought the username was obscure.

## Exploitation

### Step 1 — Read the board

`GET https://w03xj6cjsucj.boroctf.com/` — browse the `/sg/` thread listing. Scan posts for
named (non-Anonymous) posters. The handle **`KuriGohanandKamehameha`** appears in threads 3 and
5, giving substantive physics answers entirely consistent with Kurisu's characterisation.

Thread 3 reply excerpt:
> *"The question assumes a branching multiverse model. Under a fixed timeline (Novikov
> self-consistency), the energy was always there..."*

In thread 3, `hououin_kyouma` directly replies `>KuriGohanandKamehameha — Hmm. This person has
knowledge beyond the ordinary. I shall be observing them.` — in-universe confirmation.

### Step 2 — Fetch the profile

```sh
curl -s -m 15 "https://w03xj6cjsucj.boroctf.com/profile/KuriGohanandKamehameha" \
  | grep -oE 'boroCTF\{[^}]*\}'
```

The response is the profile card for `KuriGohanandKamehameha`. Under the **Bio** field:

> *"I'm not a tsundere. I'm a scientist. This is my personal board handle and I will not be
> elaborating further. [ Personal note: boroCTF{3l_psY_c0ngR00!} ]"*

And the dedicated **Flag** field on the same card displays it plainly.

### Full solve script

```sh
#!/bin/sh
# boro-senpai-1 — recover Kurisu's @channel handle from board posts, fetch her profile.
# Handle found by reading /sg/ posts: "KuriGohanandKamehameha" (Kurisu's embarrassing handle).
BASE="https://w03xj6cjsucj.boroctf.com"
curl -s -m 15 "$BASE/profile/KuriGohanandKamehameha" | grep -oE 'boroCTF\{[^}]*\}' | sort -u
```

Output:

```
boroCTF{3l_psY_c0ngR00!}
```

## Flag & lesson

```
boroCTF{3l_psY_c0ngR00!}
```

The flag is a riff on Okabe's sign-off phrase "El Psy Kongroo" (itself a deliberate
misspelling of the Greek *El Psy Congree* — a meaningless cool-sounding motto), rendered in
leet-adjacent form: `3l_psY_c0ngR00!`.

**Lesson:** unauthenticated profile endpoints at `/profile/<username>` are a persistent IDOR
class. When the username is "secret by obscurity", any public post from that account immediately
leaks it. Security through obscurity fails when the same identity is used in observable contexts.
For OSINT/web recon challenges: enumerate names from public-facing content first, *then* try the
obvious profile URL — the flag is often in a "private" field on that profile, not in the posts
themselves.
