# rev — playbook (tool invocations + method)

> `source sandbox/env.sh` first. Run untrusted binaries ONLY in the sandbox. Self-verify via MCP
> `verify_flag`. Flag: `SEKAI{...}`.

## Toolchain
- **Decompile (headless, autonomous)**: `pyghidra-mcp` (20 tools — headless Ghidra decompiler over MCP)
  is the primary; `radare2-mcp` for fast disasm/analysis; r2ghidra inside r2. Static `ghidra_decompile`
  via `tools/ghidra` (analyzeHeadless) for a one-shot C dump.
- Triage: `file`, `strings -n8`, Detect-It-Easy-style (packer/language: .NET/Go/Rust?). `upx -d` to unpack.
- **Solve-for-input**: `angr` (symbolic execution, host `.venv` — native arm64) or unicorn emulation; z3
  for constraint extraction. Miasm/Triton for obfuscation. LLM4Decompile (`ollama run llm4decompile`) for
  a decompile hypothesis on a tough function (untrusted-hypothesis only — verify against ground truth).
- Anti-debug: patch or emulate rather than run; defeat ptrace/timing checks statically.

## Method
1. Identify language/packer; unpack. 2. Decompile with pyghidra-mcp; recover the check/transform.
3. If "find the input that passes the check" → angr (`find=`/`avoid=`) or reimplement the transform in
   Python and invert. 4. Compute the flag, verify it reproduces.

.NET/Go/Rust: ilspycmd (.NET), `go` symbol recovery, Rust demangling. Game-rev (IL2CPP/Godot) → game playbook.
