# Escape CET  ·  Pwn

## Challenge

_ret2shell challenge id `27` · game 1 · added 2026-07-04._
_Category inferred (R3CTF does not disclose categories); discipline set at solve time._

### Escape CET

Crazyman was sitting in the CET-4 exam room, staring at a passage that made less sense the longer he read it.

The listening section had ended. The invigilator said nothing. The clock stopped moving.

Then the answer sheet folded itself into a narrow stone tablet, and the classroom lights stretched into a ruined ford beneath a moonless sky. Three relics waited where the river forgot its name:

A ring that cuts one truth into stone,
A slab that remembers every mark,
A bridge that answers only when crossed.

Somewhere in this place, a secret is hidden. Crazyman is told that only those who understand the strange rules of CET may return.

The tablet glimmers with an address.
The bridge hums under a silent examiner.
The Silent Dream Examiner watches every step across the bridge.
Some lines on the sheet have been erased by a careful filter; the missing words may matter more than the ones left behind.
And deep below the stones, something is still being simulated.

Find the secret. Then leave the exam.

**Remote:** `POST /api/game/1/challenge/27/instance` → `GET /api/game/1/instance` (Basic auth — see comp README API map).

## Handout

`attachment.zip` → `pwn` (32KB x86-64 ELF) + `libc.so.6` + `ld-linux-x86-64.so.2`. Standard pwn harness. Discipline: Intel CET (shadow-stack/IBT) bypass + likely seccomp, possibly under emulation ('still being simulated').

## Analysis

## Dead ends
