# The Disassembled Mind

| Property | Value |
| :--- | :--- |
| **Category** | `Reverse engineering` |
| **Points** | `100` |
| **Solves** | 65 |

## 📝 Description

┌─────────────────────────────────────────────────────────────────┐
 │  NEUROLYSIS LAB  ── cortical slide 002 ── SUBJECT: PYTHON 3.11+ │
 └─────────────────────────────────────────────────────────────────┘
RE/WAVE-02 :: DISASSEMBLED-MIND
SPECIMEN READY
The Disassembled Mind
SEANCE.EXE wasn't the only thing I "found" in that dusty old closet. There were other samples that proved less... capable. Like this specimen, which seems to have been captured mid-thought. The interpreter went cold in situ, but the cortex is intact — a single small function, five inline byte constants, and a check that verifies exactly one string against exactly one flag.
Two of the constants belong to no memory the specimen ever accessed. The other three combine, byte-wise, into your answer.
The compiled module runs on the exact interpreter that produced it; if the magic doesn't match, it won't wake. You are not expected to make it run. You are expected to section it, read what happened, and reconstruct what it saw.
Reader kit attached below. Submit the recovered flag or its nonce.
SUBJECT: compiled Python module  |  FORMAT: .pyc (3.11+)  |  TISSUE: cold, but responsive
::
Specimen was captured mid-thought; the interpreter went cold in situ.
::
Cortex sections attached: single function, five inline byte constants.
::
Two of the constants belong to no memory the specimen ever accessed.
::
The other three combine, byte-wise, into the answer.
->
Section, disassemble, recover.
Reader Kit
The .pyc will run under any Python 3.11 or newer. Verify a
     candidate with
python3.11 program.pyc "POCTF{…}"
— it prints
Correct.
or
Wrong.
program.pyc
(per-team; each team's constants differ)
6e290ec03cac66679ae832f8291a1db358b0cd5edf22797152257fe6c1e500f4
README.txt
(intro + skeleton disassembly script)
Submit Flag
Chain-XOR the three real byte constants. Submit the resulting
POCTF{...}
or just the nonce.
TRANSMIT


## 📦 Files & Resources

| File / Resource | Source | Status | Local Path / URL |
| :--- | :--- | :--- | :--- |
| `program.pyc` | `platform_attachment` | ✅ Downloaded | [program.pyc](program.pyc) |
| `README.txt` | `platform_attachment` | ✅ Downloaded | [README.txt](README.txt) |

## 🚩 Flag & Solution

- [ ] Solved

```
FLAG{...}
```

### Writeup / Notes

*(Write your solution steps and notes here)*
