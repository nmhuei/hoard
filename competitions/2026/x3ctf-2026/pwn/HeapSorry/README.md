# HeapSorry

| Property | Value |
| :--- | :--- |
| **ID** | `204` |
| **Category** | `pwn` |
| **Canonical** | `pwn` |
| **Points** | 350 |
| **Solves** | 5 |
| **Tags** | `pwn`, `medium`, `heap` |


## Connection

```text
nc 127.0.0.1 59205
```

- `nc`: `nc 127.0.0.1 59205`

## Description

x3CTF pwn.medium.5 (heapsorry): Connect to nc 127.0.0.1 59205 and recover /challenge/flag.txt. Flag format: x3c{...}


## Artifacts

| File | Size (bytes) | BLAKE3 | Source |
| :--- | :--- | :--- | :--- |
| [Dockerfile](Dockerfile) | 336 | `1d39943b80cfce2d` | [link](http://127.0.0.1:50919/files/204/Dockerfile) |
| [docker-compose.yml](docker-compose.yml) | 155 | `5fe37df293b25b59` | [link](http://127.0.0.1:50919/files/204/docker-compose.yml) |
| [main](main) | 16584 | `3ac387ae176c0149` | [link](http://127.0.0.1:50919/files/204/main) |
| [start.sh](start.sh) | 212 | `ad4e31577f788de6` | [link](http://127.0.0.1:50919/files/204/start.sh) |



## Auto-Triage

- Signals: `docker_container`, `elf_full_relro`, `elf_no_canary`, `elf_pie`, `elf_x86_64`, `runtime_libc_mismatch`
- Warnings:
  - runtime libc mismatch: container=glibc 2.35 host=glibc 2.43

| Binary | Format | Arch | NX | PIE | RELRO | Canary |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `main` | elf | x86_64 | yes | yes | full | no |

## Status

- State: `unsolved`
- Flag placeholder: `CTF{...}`