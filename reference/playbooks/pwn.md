# pwn — playbook (tool invocations + method)

> `source sandbox/env.sh` first. Binaries are amd64 Linux → run/debug ONLY in the sandbox. Self-verify
> via MCP `verify_flag`. Connect to the challenge's own `nc host:port` with MCP `connect_service`. Flag: `SEKAI{...}`.

## Toolchain (amd64 sandbox image `ctftools`)
- Triage: MCP `checksec(dir, bin)` (RELRO/Canary/NX/PIE), `file`, MCP `disasm`.
- Debug: **`qdb ./bin`** inside `sandbox/box <dir>` — Rosetta blocks ptrace, so plain gdb can't read
  registers; qdb drives qemu's gdbstub + gef. `cyclic`/`cyclic -l` for offsets.
- Exploit: pwntools (`process()` local first, then `remote()`), ROPgadget / ropper / one_gadget,
  `seccomp-tools` (seccomp jails), `pwninit` + `glibc-all-in-one` (libc matching).
- Heavy: AFL++ (+CmpLog) for input discovery; angrop for ROP chains.
- MCP `run_pwntools_template(dir, script)` runs a pwntools script in-sandbox.

## Method
1. `checksec` + `file` → mitigations. Decompile (radare2-mcp / pyghidra-mcp) or read source.
2. Bug class: stack overflow / fmt-string / heap (UAF, tcache, fastbin) / OOB / logic. Confirm with `cyclic`.
3. **Match glibc**: if handout ships `libc.so.6`/`ld`, exploit against those (`pwn.ELF`, `patchelf`,
   RUNPATH); else assume the image glibc. one_gadget / `__free_hook` / `__malloc_hook` / GOT overwrite.
4. leak → compute base → control RIP/RIP-chain → win. Local repro, then remote via `connect_service`.

Kernel pwn: qemu in the image (extract-vmlinux, vmlinux-to-elf), ret2usr / modprobe_path / cred overwrite.
