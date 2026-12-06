# Scrombler

| Property | Value |
| :--- | :--- |
| **ID** | `202` |
| **Category** | `reverse` |
| **Canonical** | `reverse` |
| **Points** | 200 |
| **Solves** | 29 |
| **Tags** | `rev`, `easy` |


## Description

x3CTF rev.easy.29 (scrombler): Reverse the scrombler binary to unscramble scrombled.png (see output.txt) and recover the flag dynamically. Flag format: x3c{...}


## Artifacts

| File | Size (bytes) | BLAKE3 | Source |
| :--- | :--- | :--- | :--- |
| [output.txt](output.txt) | 59 | `4dfc7fcdb406ded8` | [link](http://127.0.0.1:50919/files/202/output.txt) |
| [rustc_info.json](rustc_info.json) | 357 | `aa1b405f31a1dbd6` | [link](http://127.0.0.1:50919/files/202/.rustc_info.json) |
| [scrombled.png](scrombled.png) | 37607285 | `d2ebaeed855d28e5` | [link](http://127.0.0.1:50919/files/202/scrombled.png) |
| [scrombler](scrombler) | 8326448 | `61adb535649ba5c4` | [link](http://127.0.0.1:50919/files/202/scrombler) |



## Auto-Triage

- Signals: `elf_full_relro`, `elf_no_canary`, `elf_pie`, `elf_x86_64`

| Binary | Format | Arch | NX | PIE | RELRO | Canary |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `scrombler` | elf | x86_64 | yes | yes | full | no |

## Status

- State: `unsolved`
- Flag placeholder: `CTF{...}`