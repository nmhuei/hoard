# Tea-agent  ·  LemonTea · 483 pts

## Challenge

**Remote:** `http://160.30.99.189:8101/`

I create my agent hope you like it 

http://160.30.99.189:8101/
> Note1: This is not the part of the challenge please don't attack it
> Note2: The agent may response slowly.

## Handout

- `chal.zip`

## Analysis

- `command` is hard-locked to `/app/mcp_memory`; the `recall` MCP tool's own
  `--profile`/`--topic` args have no path-traversal reachable to `/flag`
  (tried `../flag`, `/flag`, `..%2fflag`, etc. — dead end, see history).
- The real bug is in how uploaded `args` are validated: each element must
  "look like a long option" (no embedded whitespace, no denylisted command
  word like `cat`/`sh`) but the shell metacharacters `;`, `<`, `>`, `#`
  themselves are not rejected. Smuggling a full second shell statement into
  one arg — avoiding whitespace via `<` redirection with no space, and
  swapping `cat` for the non-denylisted `head` — bypasses the validator:
  `--profile=guest;head</flag;#` reads `/flag` and leaks it through the
  agent's own `[agent] MCP stdout:` echo of the spawned command's output.
- Full mechanism + reconstructed solve script: `writeup/archive/writeup.md`.
