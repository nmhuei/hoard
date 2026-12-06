# Anatomically Incorrect — Crypto — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{IFOoNEdHtEFlAgS}`

## 1. Solve script

`solve/solve.py` — parses electron configurations into atomic numbers, then maps each to a fictional symbol from the circular periodic table in `table.png`.

## 2. TL;DR — vuln + how to solve (≤100 words)

Two-stage substitution: (1) each space-delimited block in the ciphertext is a real electron configuration — sum the electron counts to get an atomic number ($Z$), yielding `[34, 18, 23, 40, 101, 16, 4, 111, 115, 54]`; (2) `table.png` is a fictional circular periodic table — elements arranged in concentric counter-clockwise rings, each cell labelled with a made-up 2-letter symbol. Look up each $Z$ in that table: `I F Oo N Ed Ht E Fl Ag S` → `IFOoNEdHtEFlAgS` ("I FOUND THE FLAGS").

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, estimated 20–30 min (image inspection + geometry reasoning).

## 4. Steering / particular prompts

Identified the ciphertext as electron configurations (chemistry notation). Recognised the "anatomically incorrect" title as a hint that `table.png` is non-standard. Established the circular table's geometry (concentric rings, counter-clockwise from top, ring radii ~190/285/430/620/770/910 px) using anchor labels (T=3 at top of ring 1, Pr=9 at right). Visual crops of each target cell confirmed the fictional symbols. Real-element symbol mapping (Se, Ar, V, Zr…) was correctly identified as a red herring.
