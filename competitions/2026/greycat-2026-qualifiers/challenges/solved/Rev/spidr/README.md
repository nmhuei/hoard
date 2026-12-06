# spidr  ·  Rev

## Challenge

## Handout
```
handout/
├── chal
└── spidr.png
```

## Analysis
- Offline handout: `chal` (ELF x86-64 PIE, not stripped, ~500 KB) + `spidr.png` (1838x522 RGB).
- `main`: `scanf("%llu", &x)`; if `tjlfs(x) == 0x67696d65666c6167` ("galfemig") → prints `grey{%llu, x}`.
- `tjlfs`: flattened state-machine VM; 100 `_Z5xxxxxPy` symbols are decoys; inlines imul/add/xor/sub by 64-bit consts; follow state→NEXT from `0xcecaf50d` to terminal.
- Not stripped → symbols available; static RE is tractable.
- `spidr.png` role TBD at time of solve.

## Dead ends
- Initial candidate flag `grey{7451607340738699574}` (first attempt, tool-output channel dropped payloads mid-session) was wrong; correct flag recovered in second attempt via sandbox round-trip.
