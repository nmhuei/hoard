# Player 2  ·  Crypto · 300 pts

## Challenge

**NOTE: THIS IS A CRYPTO CHALLENGE, THERE IS NOTHING TO DO WITH YOUTUBE OR VIDEO FORENSICS**

https://www.youtube.com/watch?v=dthKN5GNPOU

Flag Format: boroCTF{flag}
*Note* - No _ between words

Remote: None (offline).

## Handout

None (no handout files — remote/description-only).

## Analysis

**Stuck at comp close:** Identified the only deterministic channel as the gamepad button-press stream in the PS3 controller overlay and extracted it reliably (~49 face-only / 69–90 incl. dpad+Start, alphabet {T,O,X,Sq,Lpad,Rpad,L1,R1}). The cipher mapping from presses → flag was never found: exhausted the standard battery (base-4/base-7/3-bit ASCII across all permutations/offsets/reversals, A1Z26, Morse, RLE, grid, timing/gap channels, Start-delimited splits) — none yield `boroCTF{...}` or readable text. Two attempts agree the extraction is solid but the intended decode likely needs a human reading the video at normal speed for an on-screen legend/reference that frame-sampling missed.
