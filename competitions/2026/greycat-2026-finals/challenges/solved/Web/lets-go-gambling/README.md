# Lets Go Gambling!  ·  Web · 1000 pts

## Challenge

**Remote:** `nc challs.nusgreyhats.org 33267 and 33367`

I love opening lootboxes! (btw web3 has web in it idc what you say)

## Handout

- `dist-lets_go_gambling.zip`

## Analysis

- `open()` emits unlimited pending requests while `boxes[msg.sender] != 0`; the box is only consumed later in asynchronous `fulfill()`.
- During `fulfill()`, the contract reads `stock[rarity]` before the player callback, warming exactly that storage slot. The player can compare `stock(3)` against a cold control slot in `gamble()` and revert unless slot 3 was warm.
- Reverting non-legendary callbacks preserves the paid boxes; legendary callbacks pass, consume one box, and increment `legendary`. Ten paid boxes are enough for ten accepted legendary fulfillments.
