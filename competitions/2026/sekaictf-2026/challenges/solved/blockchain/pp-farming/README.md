# PP Farming  ·  blockchain · 100 pts

## Challenge

I found a new way to PP farm, surely nothing could go wrong!

> [!NOTE]
> First solver gets a $100 bounty :)

## Handout

- `blockchain_pp-farming.tar.gz`

## Analysis

- Reentrancy: `withdrawPP()` does the external `call{value: score}` **before** zeroing `scores[msg.sender]`. Re-enter from the attacker's `receive()` to drain the 10-ETH seed; `isSolved()` = balance==0.
- Exploit (`solve/attempt-claude-01/Exploit.sol`) verified locally via `forge test` (ATM → 0, attacker recovers 11 ETH). Must call `attack()` **post-deploy**, not in the ctor (runtime `receive()` not yet installed).
- Awaiting operator-launched instance (RPC + player key + ATM addr) to capture the live flag.
