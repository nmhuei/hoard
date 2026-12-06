# APTV3R4_STRIKES_AGAIN  ·  Forensics

## Challenge
> Help! One of our club's computers was breached. Somehow the APT got hold of the keyfile needed to decrypt our secret flag, but they still couldn't find the encrypted file. Funny thing is, our flag vault keeps it open in the background. Can you help the APT finish the job?

Remote service: `nc challs.nusgreyhats.org 35667`

## Handout
```
handout/
└── artifact.pcap
```

## Analysis
- Two-part challenge: (1) recover the keyfile from `artifact.pcap` — the APT exfiltrated it during the breach; follow streams / extract transferred objects. (2) The encrypted flag file isn't in the capture, but "the flag vault keeps it open in the background" → open file descriptor in a running process on the remote service; recover via `/proc/<pid>/fd/N`, then decrypt with the recovered key.
- `artifact.pcap` is a ~22 MB breach network capture.
- Storyline ties to the "Wait a minute" / APTV3R4 series.

## Dead ends
- 67-char vault token (from pcap JS) fails as openssl passphrase across all cipher/KDF/digest combos — it's only the HTTP access credential, not the decryption key.
- `/proc/self/fd` path traversal on `download=` param is blocked (basename-only sanitization); `upload` endpoint is a no-op.
- DNS/ICMP/UDP-data channels are browsing noise only.
