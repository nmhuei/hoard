# CrcToken

| Property | Value |
| :--- | :--- |
| **ID** | `301` |
| **Category** | `crypto` |
| **Canonical** | `crypto` |
| **Points** | 150 |
| **Solves** | 19 |
| **Tags** | `crypto`, `easy`, `web` |


## Connection

```text
http://127.0.0.1:41703
```

- `http`: `http://127.0.0.1:41703/`

## Description

x3CTF crypto.easy.19 (token): Exploit the token mechanism at http://127.0.0.1:41703 to recover the admin note flag. Flag format: x3c{...}


## Artifacts

| File | Size (bytes) | BLAKE3 | Source |
| :--- | :--- | :--- | :--- |
| [Dockerfile](Dockerfile) | 1054 | `f3955ea3575ef95c` | [link](http://127.0.0.1:56479/files/301/Dockerfile) |
| [app.py](app.py) | 3288 | `117f44f3164e79fc` | [link](http://127.0.0.1:56479/files/301/app.py) |
| [app_token.py](app_token.py) | 957 | `df7c1a95811ce039` | [link](http://127.0.0.1:56479/files/301/app_token.py) |
| [db.py](db.py) | 2156 | `aeaee972204e40fa` | [link](http://127.0.0.1:56479/files/301/db.py) |
| [docker-compose.yml](docker-compose.yml) | 162 | `fd6513812cccea6f` | [link](http://127.0.0.1:56479/files/301/docker-compose.yml) |


## External Links

- [http://127.0.0.1:41703/](http://127.0.0.1:41703/) (`generic_url`)


## Auto-Triage

- Signals: `docker_container`, `runtime_libc_mismatch`, `web_flask`
- Warnings:
  - runtime libc mismatch: container=glibc 2.39 host=glibc 2.43

## Status

- State: `unsolved`
- Flag placeholder: `CTF{...}`