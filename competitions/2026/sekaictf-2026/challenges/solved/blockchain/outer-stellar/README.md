# Outer Stellar  ·  blockchain · 408 pts

## Challenge

honest player is bridging their funds ... 

> [!NOTE]
> First solver gets a $100 bounty :)

## Handout

- `blockchain_outer-stellar.tar.gz`

## Analysis

- `complete_from_sui` / `complete_from_stellar` attestations do not bind `fee_recipient`. The solve inflates Stellar `ReleaseBuffer` with pre-trustline replays, then steals fees from honest pending Stellar completions and failed Sui completions until the player Stellar balance reaches the 250 flag threshold.
