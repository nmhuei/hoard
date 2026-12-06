# PowerSumRNG

| Property | Value |
| :--- | :--- |
| **ID** | `302` |
| **Category** | `crypto` |
| **Canonical** | `crypto` |
| **Points** | 250 |
| **Solves** | 17 |
| **Tags** | `crypto`, `medium` |


## Connection

```text
nc 127.0.0.1 46277
```

- `nc`: `nc 127.0.0.1 46277`

## Description

x3CTF crypto.medium.17 (handout): Connect to nc 127.0.0.1 46277 and predict the RNG output to recover the flag. Flag format: x3c{...}


## Artifacts

| File | Size (bytes) | BLAKE3 | Source |
| :--- | :--- | :--- | :--- |
| [Dockerfile](Dockerfile) | 545 | `9e75b43080debe15` | [link](http://127.0.0.1:56479/files/302/Dockerfile) |
| [chall.py](chall.py) | 805 | `e59b726e657432da` | [link](http://127.0.0.1:56479/files/302/chall.py) |



## Auto-Triage

- Signals: `crypto_rsa`, `docker_container`, `runtime_libc_mismatch`
- Warnings:
  - runtime libc mismatch: container=glibc 2.36 host=glibc 2.43

## Status

- State: `unsolved`
- Flag placeholder: `CTF{...}`