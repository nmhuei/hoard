# Nullbox

| Property | Value |
| :--- | :--- |
| **ID** | `203` |
| **Category** | `misc` |
| **Canonical** | `misc` |
| **Points** | 300 |
| **Solves** | 12 |
| **Tags** | `misc`, `medium`, `shellcode` |


## Connection

```text
nc 127.0.0.1 44575
```

- `nc`: `nc 127.0.0.1 44575`

## Description

x3CTF misc.medium.35 (nullbox): Send up to 39 bytes of printable ASCII + null bytes to execute /readflag on nc 127.0.0.1 44575. Flag format: x3c{...}


## Artifacts

| File | Size (bytes) | BLAKE3 | Source |
| :--- | :--- | :--- | :--- |
| [Dockerfile](Dockerfile) | 560 | `adfec4568e9d2f84` | [link](http://127.0.0.1:50919/files/203/Dockerfile) |
| [Makefile](Makefile) | 136 | `af611b9de001d341` | [link](http://127.0.0.1:50919/files/203/Makefile) |
| [chal.asm](chal.asm) | 2512 | `8eadc02cc99f72e8` | [link](http://127.0.0.1:50919/files/203/chal.asm) |
| [compose.yaml](compose.yaml) | 113 | `efc5a24f180b9840` | [link](http://127.0.0.1:50919/files/203/compose.yaml) |
| [readflag.c](readflag.c) | 73 | `9c1cf861b9c1d5e7` | [link](http://127.0.0.1:50919/files/203/readflag.c) |



## Auto-Triage

- Signals: `docker_container`, `runtime_libc_mismatch`
- Warnings:
  - runtime libc mismatch: container=musl host=glibc 2.43

## Status

- State: `unsolved`
- Flag placeholder: `CTF{...}`