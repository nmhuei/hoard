# TierList

| Property | Value |
| :--- | :--- |
| **ID** | `101` |
| **Category** | `web` |
| **Canonical** | `web` |
| **Points** | 150 |
| **Solves** | 15 |
| **Tags** | `web`, `easy` |


## Connection

```text
nc 127.0.0.1 34901
```

- `nc`: `nc 127.0.0.1 34901`
- `http`: `http://127.0.0.1:36409/`

## Description

Web app: http://127.0.0.1:36409/
Admin bot (send URL via TCP): nc 127.0.0.1 34901
The admin bot sets the flag cookie (`x3c{...}`) on http://127.0.0.1:36409/ and visits your URL.


## Artifacts

| File | Size (bytes) | BLAKE3 | Source |
| :--- | :--- | :--- | :--- |
| [tier-list.tar.gz](tier-list.tar.gz) | 4141 | `663f43d1d5fbf201` | [link](http://127.0.0.1:46599/files/tier-list.tar.gz) |


## External Links

- [http://127.0.0.1:36409/](http://127.0.0.1:36409/) (`generic_url`)


## Auto-Triage

- Signals: `docker_container`, `runtime_libc_mismatch`
- Warnings:
  - runtime libc mismatch: container=musl host=glibc 2.43

## Status

- State: `unsolved`
- Flag placeholder: `CTF{...}`