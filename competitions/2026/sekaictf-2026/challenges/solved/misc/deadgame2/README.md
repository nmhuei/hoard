# deadgame2  ·  misc · 408 pts

## Challenge

As you can see, *StarCraft II* is a brand-new [*~~totally original~~*] competitive RTS game independently developed by NetEase Blizzard.

The game takes place in a fantasy world known as the "Koprulu Sector," where the zealots chosen by Aiur's Artanis are granted the "Solar War-Axe" to call down orbital sunfire.

As the Firstborn of the gods, you receive an old videotape from the hands of "Zeratul" — but this era cannot ■■■■ it. You must dig out the truth hidden within, resolve the [*data corruption*], probe the prophecy behind the map, and recover the new flag fragments.

GLHF!

> [!NOTE]
> This is a special challenge provided by 探姬 from **XCTF**. As such, it has a distinct flag format: `SeKaiCTF{...}`.
> MD5 of the flag is `0b95495176f49f2dab8a2d9c26a41ecc`. Use it to verify your flag before submitting.

## Handout

- `misc_deadgame2.tar.gz`

## Analysis

- The replay is an MPQ archive beginning at offset `0x400`; the useful streams are `replay.message.events` and `replay.tracker.events`.
- The visible chat has exact fragments `SeKaiCTF{lol`, `_fl2g_`, three `_` messages, `GG`, and `}`. The raw `)` after `SeKaiCTF{lol` is an event-header byte, not part of the chat blob.
- The tracker stream is versioned data. Tracking unit tag/type/owner through birth/init/type/death events reveals late owner-2 Probe death positions at loops `73086`, `73290`, and `73563`.
- Those Probe death positions render the hidden words `EN`, `TARO`, and `HERO`, giving the verified flag `SeKaiCTF{lol_fl2g_EN_TARO_HERO_GG}`.

## Dead ends

- The obvious raw ASCII `SeKaiCTF{lol)` is fake/misleading; the `)` is not part of the chat message.
- The corrupted `replay.details`, `replay.details.backup`, and user-data header did not need to be repaired for the flag.
- Probe birth positions and non-final combat position groups produced normal gameplay patterns and did not verify against the flag MD5.
