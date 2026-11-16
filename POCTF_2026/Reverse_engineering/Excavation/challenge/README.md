# Excavation

| Property | Value |
| :--- | :--- |
| **Category** | `Reverse engineering` |
| **Points** | `122` |
| **Solves** | 255 |

## 📝 Description

┌─────────────────────────────────────────────────────────────────┐
 │  SEANCE // SIGNAL-EATER ── RECOVERED ARCHIVE ── ARC-3 REEL-04    │
 └─────────────────────────────────────────────────────────────────┘
RE-100/WAVE-01 :: EXCAVATION
CHANNEL OPEN
Excavation
I tell you, the game hacking category was a lot of fun to develop over summer. Unfortunately, not all ideas make the cut. Take this game, for example. Here are some remnants of the fictional dark-fantasy RPG "Sepulchure of the Undying". I had high hopes, but I suffered a hardware failure and
poof
it's all gone. All I could save were a few save files from testing. Oh, well. When life gives you lemons, reverse engineer the file format and find a flag.
Remember: The flag for this challenge is a little different. You're looking for a 16 character token.
A 16-bit occult horror game. Save format lost. Reverse it from what's left.
::
Four save files recovered from an unlabelled hard drive.
::
Three come from surviving playthroughs — different characters, different runs.
::
The fourth was written for your team specifically. It carries a 16-character token.
::
The tooling to read these is not archived. Read them anyway.
->
Submit the token below.
Reference saves
Three canonical playthroughs. Same format; different states.
     If you can read what these three have in common, you can read
     the fourth.
◈
sample1.sav
a novice's opening moments — tiny inventory
6ed4defc4ca96b9f28086375ca2f0d690a6af708c51e78746a67dc49ce9ac1a2
◈
sample2.sav
mid-run, still equipped
d2660f5a5d0577daa30c0e57264434b8be0267dcd496bd6afbe9fc00f6c8582c
◈
sample3.sav
deep-run, heavy inventory
1bd1418716899948646b314d48c01dd16ab5d4720501ef582a7392a61378e1b0
Your team's save
team.sav
(generated for your team; the token differs across teams)
81800ea1c1530faf93e6de438a21200c0e0dd2a2c27184123f9945c146e4c1a6
Submit token
Submit either the recovered 16-character token OR the full
POCTF{...}
wrapping. Either is accepted.
TRANSMIT


## 📦 Files & Resources

| File / Resource | Source | Status | Local Path / URL |
| :--- | :--- | :--- | :--- |
| `sample1.sav` | `platform_attachment` | ✅ Downloaded | [sample1.sav](sample1.sav) |
| `sample2.sav` | `platform_attachment` | ✅ Downloaded | [sample2.sav](sample2.sav) |
| `sample3.sav` | `platform_attachment` | ✅ Downloaded | [sample3.sav](sample3.sav) |
| `team.sav` | `platform_attachment` | ✅ Downloaded | [team.sav](team.sav) |

## 🚩 Flag & Solution

- [x] Solved

```
FLAG{...}
```

### Writeup / Notes

*(Write your solution steps and notes here)*
