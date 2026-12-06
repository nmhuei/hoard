# misc — playbook (the catch-all)

> `source sandbox/env.sh` first. Run untrusted code ONLY in the sandbox. Self-verify via MCP
> `verify_flag`. Flag: `SEKAI{...}`. (At SekaiCTF, forensics-style challenges file under Misc — but the
> forensics specialist owns that discipline; see `reference/playbooks/forensics.md`.)

## Common shapes + tools
- **pyjail / sandbox escape**: read the filter (banned chars/builtins/AST/audit hooks). Gadgets:
  `__builtins__`/`__import__` recovery, `().__class__.__mro__` / `__subclasses__()` chains, format-string
  `{0.__class__}`, `getattr`, exec-via-encoding (unicode/bytes), `breakpoint()`, generator/`code` objects.
  `pyjailbreaker` for known bypasses. Test against a local copy of the jail (`sandbox/box`).
- **esoteric / encoding**: identify with `file`, `ciphey`/`ares` (Rust, `--locked`), base-N, brainfuck,
  whitespace, esolang interpreters. Decode in layers. PayloadsAllTheThings + CyberChef "Magic" logic.
- **QR / barcode**: `zxing-cpp`, `pyzbar` (needs `zbar` dylib from env.sh). Audio: `PySSTV`, `minimodem`,
  `multimon-ng` (image), `rtl_433`.
- **programming / algorithmic**: server wants fast/repeated correct answers → script the loop with
  pwntools `remote()`. Heavy combinatorics → OR-Tools CP-SAT (scales on cores) / z3.
- **OSINT**: `maigret` (username pivot), image/metadata/geo, web search; cite where the answer was found.

Be resourceful; verify locally before hitting remote.
