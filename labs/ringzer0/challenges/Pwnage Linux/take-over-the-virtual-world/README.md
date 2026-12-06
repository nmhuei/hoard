# Take over the Virtual World  ·  8 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **8** points · author **NSEC 2015**. [Challenge page](https://ringzer0ctf.com/challenges/191) (login required).

> Use challenge 2 Pretty simple abuse of the engine and get a shell on the remote server. This virtualization engine is bit broken... (This is a totally different server from Virtual World reverse engineering, make sure to use the port 10191) http://challenges.ringzer0ctf.com:10191/

Connect / go to:
- http://challenges.ringzer0ctf.com:10191/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: downloaded and reversed the `VirtualWorld` VM. Useful primitive: set r0 to a signed offset, `MOVE r0,SP` (`20 f0 fe`), then `PUSH` gives arbitrary write relative to VM stack; local proof overwrites `puts@GOT` with `printf@plt` and obtains format-string leaks.
- Opcode map from local binary: `10 PRINT`, `11 PUSH`, `12 POP`, `13 ADD`, `14 SUB`, `15 XCHG`, `16 CLEAR`, `17 DEBUG`, `18 JUMP` not implemented, `19 PUT`, `20 MOVE`; r0-r3 are `f0..f3`, SP is `fe`, IP is `ff`.
- `attempt-codex-01`: local two-stage exploit is now proven in `build_vm_exploit_payloads.py`: leak slot 23 (`__libc_start_main-0x30` locally), compute `system`, overwrite `puts@GOT`, then `PRINT` a stack command string. Local command execution via `id;uname -a` works in the sandbox.

## Dead ends
- Remote HTTP wrapper at `:10191` returned the same 1627-byte page for every POST tested, including `opcode` with raw bytes, literal `%xx`, double-encoded `%25xx`, and alternate field names. No `Sandbox output`/VM output appeared, so the local exploit primitive could not be exercised remotely in this attempt.
- Real Chrome form submission behaves the same as scripted POSTs. Targeted route/source probe found no alternate endpoint. Exact binary exploit payload makes the remote return HTTP 500, while NUL-free VM programs return static HTML; likely remaining blocker is the PHP wrapper's input/execution path or NUL handling, not the VM exploit itself.
