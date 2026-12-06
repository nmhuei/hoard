# Rose

| Property | Value |
| :--- | :--- |
| **ID** | `205` |
| **Category** | `pwn` |
| **Canonical** | `pwn` |
| **Points** | 450 |
| **Solves** | 9 |
| **Tags** | `pwn`, `hard` |


## Connection

```text
nc 127.0.0.1 33713
```

- `nc`: `nc 127.0.0.1 33713`

## Description

x3CTF pwn.hard.9 (rose): Connect to nc 127.0.0.1 33713 and recover flag.txt (bundled libc.so.6 and ld-linux-x86-64.so.2 provided). Flag format: x3c{...}


## Artifacts

| File | Size (bytes) | BLAKE3 | Source |
| :--- | :--- | :--- | :--- |
| [Dockerfile](Dockerfile) | 596 | `b9f9bffa438b4261` | [link](http://127.0.0.1:50919/files/205/Dockerfile) |
| [docker-compose.yml](docker-compose.yml) | 97 | `273a3930f0f51e94` | [link](http://127.0.0.1:50919/files/205/docker-compose.yml) |
| [ld-linux-x86-64.so.2](ld-linux-x86-64.so.2) | 215000 | `d66601aa921a1ed3` | [link](http://127.0.0.1:50919/files/205/ld-linux-x86-64.so.2) |
| [libc.so.6](libc.so.6) | 1926232 | `0e0c431afddfc45a` | [link](http://127.0.0.1:50919/files/205/libc.so.6) |
| [main.c](main.c) | 7976 | `610fbab098e48726` | [link](http://127.0.0.1:50919/files/205/main.c) |
| [rose](rose) | 17128 | `d27dcd931fb633a8` | [link](http://127.0.0.1:50919/files/205/rose) |



## Auto-Triage

- Signals: `docker_container`, `elf_full_relro`, `elf_pie`, `elf_x86_64`, `libc_bundled`, `runtime_libc_mismatch`
- Warnings:
  - runtime libc mismatch: container=glibc 2.36 host=glibc 2.43

| Binary | Format | Arch | NX | PIE | RELRO | Canary |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `rose` | elf | x86_64 | yes | yes | full | yes |
| `libc.so.6` | elf | x86_64 | yes | yes | partial | yes |
| `ld-linux-x86-64.so.2` | elf | x86_64 | yes | unknown | partial | no |

## Status

- State: `unsolved`
- Flag placeholder: `CTF{...}`