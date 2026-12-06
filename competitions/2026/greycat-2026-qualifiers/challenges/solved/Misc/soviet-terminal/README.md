# An old soviet terminal  ·  Misc

## Challenge
> Our analysts discovered a forgotten server still operational on an obscure subnet — an old decommissioned Soviet-era intelligence network that never got shut down. It runs an archaic scripting environment with a "compartmentalization protocol" that restricts information flow. Somewhere in its memory there's a TOPSECRET transmission. The server isn't very reliable, but extract it.

Hint: `send([serviceName], [data])`  e.g. `send(analysisService, ("analyze", self()));`

Connection: `nc challs.nusgreyhats.org 36167`

## Handout
```
handout/
├── receiver.trp
└── terminal.trp
```

## Analysis
- `terminal.trp`: skeleton retriever code; `receiver.trp`: server source with services — both Troupe IFC actor-language source files.

## Dead ends
- `printString` is blocked inside retriever ("Not sufficient authority in getStdout") — return public string instead.
- Offline Troupe compile: `troupe:latest` hits Rosetta "bss_size overflow"; base image `3dd2950bec3d` runs troupec OK (compile-only checks).
- Direct branch on tainted boolean not feasible — must route through logService's declassify to exfiltrate.
