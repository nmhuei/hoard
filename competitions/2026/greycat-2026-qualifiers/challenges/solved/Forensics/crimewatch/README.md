# Crimewatch  ·  Forensics

## Challenge
> silent mode

## Handout
```
handout/
└── crimewatch/
    ├── a
    ├── b
    └── flag.py
```

## Analysis
- Offline challenge — handout `crimewatch.tar.gz` (~1.3 GB) extracted into `handout/crimewatch/`. No remote service.
- `a`: QEMU QCOW2 v3, ~6.4 GB virtual / 1.39 GB actual — primary evidence disk, git-ignored; re-obtain by re-extracting original handout.
- `b`: QEMU QCOW2 v3, 18 MB virtual — secondary disk, tracked.
- `flag.py`: AES-GCM flag decryptor/answer checker. Key = `SHA256("supplier|plate|buyer|coordinates")` — four answers come from investigating the disks.
- Four unknowns: supplier **TeleChat** handle (vape stock), **car plate** from deleted image/cache, most-recent **buyer** handle, pickup **coordinates**.
- "silent mode" = thematic framing for a seized phone. Forensics investigation (not a crypto break). Mount the QCOW2 disks (`qemu-nbd` / `qemu-img convert`) and work the TeleChat app data + deleted-media artifacts.
- Solved externally by teammate before local session concluded.

## Dead ends
- Rechecked fscrypt/kernel/raw paths, AOSP hw-wrapped KDF variants, raw-vs-mounted evidence, SQLCipher-style map cache, and free-space magic hits — no plaintext reached; content-layer/root cause remained open (codex session stopped at "3rd content layer" wall). Solved externally by teammate before local session concluded.
