# Are you Twisted Insane?  ·  3 points  ·  Forensics

## Challenge
RingZer0 practice challenge — **Forensics**, worth **3** points · author **Cedrick Feat Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/59) (login required).

> Maybe the music is too loud? Download the file MD5 sum: 5f848a2b5b8d1c9fa130866c8bd15307

## Handout
```
handout/
└── 5f848a2b5b8d1c9fa130866c8bd15307.zip
```

## Analysis
- Attempt `attempt-codex-01` extracted a PCAP containing SIP/RTP VoIP traffic. Main audio is RTP payload type 0 (PCMU/G.711) on UDP `8000 <-> 12760`; decoded WAVs and spectrograms are in `solve/attempt-codex-01/work/decoded/` and `solve/attempt-codex-01/audio_analysis/`.
- SIP digest credentials are present for username `133700`, realm `montreal.voip.ms`. Reproduction scripts: `solve/attempt-codex-01/extract_sip_auth.py`, `crack_sip_digest.py`, and `make_john_sip_hashes.py`.

## Dead ends
- DTMF detection only found isolated likely false positives (`7`/`A`), not a flag.
- Whisper tiny/base/small on cropped audio produced inconsistent phrases around "password", "it's hard/it's worth it", and "merci/compris"; no stable `FLAG-...` or exact answer.
- SIP digest password cracking missed against challenge-derived candidates, numeric 4-6 digit masks, `/usr/share/dict/words`, SecLists `10k-most-common.txt`, and `xato-net-10-million-passwords-dup.txt`.
