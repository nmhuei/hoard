# Jurgen's Revenge  ·  Ai

## Challenge
> One shudders at what a man can do when marginalized from popular Deep Learning canon...

Offline — verify locally: `python check.py 'grey{...}'`.

## Handout
```
handout/
├── alphabet.json
├── check.py
├── model.pt
├── model.py
└── requirements.txt
```

## Analysis
- "Jurgen" = Jürgen Schmidhuber (the "marginalized from DL canon" meme) → an older/hand-rolled recurrent architecture, not a trained net.
- Flag = `grey{<payload>}` where payload is 55 chars over `abcdefghijklmnopqrstuvwxyz0123456789_` (`alphabet.json`).
- `check.py` → `RevengeModel.from_paths(model.pt, alphabet.json).run_payload(payload)["accepted"]`.
- `model.py`: activation is sign(±1) (`act`), transition uses seeded orthogonal matrices per symbol (`_orthogonal`/`_stack`, QR-based), `InitialState` zero vector. Effectively a discrete recurrent automaton / linear map with ±1 thresholding — an invertible-ish state machine.

## Dead ends
