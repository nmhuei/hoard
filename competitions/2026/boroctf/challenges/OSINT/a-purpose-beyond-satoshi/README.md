# A Purpose Beyond Satoshi

- **Category:** OSINT · **Points:** 200 · **CTFd id:** 73

## Challenge

I know there is video proof that this "thing" exists. I know there are souls that are still trapped. People call me crazy. I am not crazy. I know the second tape stills exists somewhere.
Please find it, and provide the name of the poor soul who was victim to this "thing".

Flag format: boroCTF{firstname_lastname}

**Remote:** None (offline) — research OSINT. Linked to the @SatoshiNakamuda persona (see Satoshi Hunt / Satoshi's Secret).

## Handout

None (offline).

## Analysis

ARG continuation of the @SatoshiNakamuda persona chain.

Trail:
- **@SatoshiNakamuda** (X) → quote-tweeted by **@soulfullybinded** (display "pleasereleasemysoul" = the trapped soul) with a **Brainfuck** image. Decoded (template-match OCR + interpret, verified):
  > "Im glad we made an agreement, Satoshi. Keep the secret and you'll keep your soul. Just bring me the head of good ol' Sid and you're done."
  (@soulfullybinded follows only "TikTok US" — flavour hint "it starts with one TikTok".)
- "video proof this thing exists" + "second tape" = two YouTube **"Crazy Discovery"** tapes of three cousins exploring woods full of tires ("there's heads in it", "there might be bodies in there", a path deeper in):
  - **Tape 1** "Crazy Discovery!!?!?" (RbXiwEMdFKc) — channel **Antonio Matos** @itscyclops3, narrator = "Cyclops".
  - **Tape 2** "Crazy discovery" (1wPiqBVK8g0) — channel **Thex11gamer** @thex11gamer65 (banner alias "V3X RAMBO"), narrator = "x gaming". Desc links to @itscyclops3.
- Tape-1 transcript names the cousins: narrator **Cyclops = Antonio Matos**; **"Danny" = the Thex11gamer channel** ("that's Danny, he has his YouTube channel the X[L] gamer, that's my cousin"); + a third cousin.
- `boroCTF{Antonio_Matos}` → **submitted, INCORRECT** (Antonio is the narrator/survivor, not the victim).

Open: victim's **surname** not spoken in either tape (only first names). Likely victim = Danny (Thex11gamer / "V3X RAMBO") or the third cousin; the BF names a "Sid". Need a full firstname_lastname from a connected account (TikTok hint).
