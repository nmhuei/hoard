# And Eff See (do you see?)  ·  Misc · 216 pts

## Challenge

i was thinking of a cool challenge idea for finals but i got the wrong type of card :( and i locked it by accident!!!! help me please...

and i kinda want snacks :P



Note: this challenge requires a physical NFC card which can be loaned on request. Open a ticket and ping @suneshinefactory for the card!

If you require any NFC reading tools, do indicate in the ticket as well. Do note that you are strictly only allowed to READ the dump.

## Handout

_(none)_

## Analysis

- Title decode: "And Eff See" = **NFC**; "do you see?" = pun on **C** / "do you *see* the data" — the data
  is visible in a raw dump even though the card looks **locked** to a phone/NDEF reader.
- **Hard blocker:** no card image / dump exists in the workspace. The challenge needs the operator to loan
  the physical card (ticket + ping @suneshinefactory), read a FULL raw dump (Proxmark3 / ACR122U / phone),
  and drop it in `handout/`. We are "strictly only allowed to READ the dump" → pure dump-forensics once we
  have it; no live card writes.
- Likely card: **MIFARE Classic 1K/4K** (flag in sector-trailer key/access bytes, hidden from NDEF reads) or
  **NTAG21x/Ultralight** ("locked by accident" = lock bytes or AUTH0+PWD set; flag in NDEF / OTP / counter /
  PWD-PACK config bytes). Full extraction plan in `solve/attempt-claude-01/findings.md`.
