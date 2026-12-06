# I Love Proxy — LemonTea (500 pts)

**Flag:** `NHNC{I_L0ve_Pr0xy_Pr0xy_pr0xy_It_is_s0_wounderful_067b8f14916749da97de3742d3b81ffc}`

## Challenge

> Proxy Proxy Proxy another proxy chall but it seems different
>
> `http://160.30.99.189:8100/`
> Note: This is not the part of the challenge please don't attack it

Handout: `chal.zip`. The `8100` URL is an **instancer** — POSTing a token to `/create` spawns a
private, time-limited copy of the actual stack (an edge proxy + a CGI worker) on a random port and
returns its URL; the instancer itself is out of scope (per the challenge's own warning).

## Recon

`chal.zip` ships the *complete* stack, source-free but fully runnable locally:

```
chal/
├── docker-compose.yml        # services: edge, courier, vault, ledger, render-cache
├── proxy/
│   ├── Dockerfile
│   └── edge-httpd            # x86-64 ELF, front proxy (HTTP :8080 + a UDP control port :5555)
└── worker/
    ├── Dockerfile
    ├── cgid                  # x86-64 ELF, tiny CGI dispatcher
    └── courier.cgi           # packed x86-64 ELF, the actual worker logic
```

`docker-compose.yml` bakes a `TESTFLAG`-style default (`NHNC{TEST}`) and copies a real flag file
into the `courier` container at `/flag.txt` — so the entire chain can be developed and verified
**locally** before ever touching the live instance (`compose up`, hit `127.0.0.1:8080`).

Static triage of `edge-httpd`:
- serves a cosmetic dashboard page ("Proxy Control Plane") over HTTP on `:8080`;
- hardcodes `/internal/flag` as an explicitly denied path (`strings` shows the literal path next
  to `Forbidden`);
- also exposes `/api/routes`, `/debug/routes`, `/v1/lease`, and strings referencing
  `X-Replay-Token`, `"signed lease required"`, `"lease scope denied"`, and `udp bind` /
  `UDP_PORT` — i.e. a **second, UDP-based control plane** (port `5555`) that can register routes
  into the HTTP proxy's routing table, gated (nominally) by a "lease".

Static triage of `courier.cgi`: the file is **packed** (a small decode stub in front of a real
payload). Unpacking it (base attempt's `unpack_courier_payload.py`, following a documented 22-byte
trampoline) recovers a plain ELF whose symbols include `analyze_headers` and
`host_body_chain_ok`, and the string `"flag export requires render worker approval"` — the exact
message you get back when you reach the worker directly but haven't satisfied its gate.

Early dead ends (recorded so nobody repeats them): naive routing to `/flag`, `/flag.txt`,
`/admin/flag` all return the *worker's* approval-denied message (so the route primitive alone is
not the bug); spoofing `Host`/`X-Forwarded-*`/`X-Render-Worker`/`Proxy` headers, method/query
variants, and a visual/LSB sweep over the handout files all came back empty.

## Vulnerability / key insight

This is a **two-layer differential**, and both layers have to be solved to get the flag.

**Layer 1 — the edge's route table is attacker-writable via a side channel the HTTP layer doesn't
know about.** `edge-httpd` blocks `/internal/flag` by literal string match on the HTTP side. But it
also listens on a UDP control port that accepts a *seed* packet (returns a session key) followed by
a *route* packet (registers `<path> -> <host>:<port>` into the live routing table) — with no
meaningful authorization on that channel despite the "signed lease" language in the HTTP API. The
general lesson: **a proxy's security boundary is only as strong as its *narrowest* enforcement
point** — a name-based deny list on one interface is worthless if a sibling control interface can
add new names/paths that were never on the list. Registering a *brand-new*, attacker-chosen path
(e.g. `/YcGmCHk-vy`) pointed straight at the internal worker (`courier:7000`) sidesteps the
`/internal/flag` string check entirely — the deny list never even sees the traffic, because from
the router's point of view this is just "yet another configured upstream".

**Layer 2 — even with direct access to `courier.cgi`, the worker enforces its own gate,
`host_body_chain_ok`, before it will run anything.** Reversing the unpacked payload shows this is a
deterministic hash/PRNG pipeline (a splitmix64-style `mix64`, an FNV-1a `tag32`, and derived
`marker_cookie` / `jmp_key` / `heap_layout_slot` / `heap_layout_slide` / `copy_extra` / `tape_stream`
helpers) that:
1. derives a `seed` from two internal constants (`h0c=0x11`, `h10=29`) that are always the same;
2. derives a `host_cookie` from `Content-Length` and that `seed`, which must appear **exactly** as
   a 12-hex-digit suffix of an otherwise-oversized `Host:` header (`"A"*0x558 + host_cookie:port`)
   — a giant filler string is required just to reach the offset the internal code reads;
3. derives an internal `CGI_STACK_STAGE` value that is a **function of the request's own hash**
   (`tag32(courier_head)` — an FNV-1a over the raw header block, including the `CGI_STACK_STAGE`
   line itself — feeds into `marker_cookie`/`jmp_key`, which feed into the value the gate expects
   in that header): the correct header value depends on the hash of the request that contains it,
   so guessing it is infeasible;
4. after the header/env checks pass, `host_body_chain_ok` `memcpy`s attacker-controlled POST-body
   bytes into an internal "heap tape" at an offset that itself depends on the body length/seed
   (`heap_layout_slide` + `copy_extra`), and re-validates several fixed fields at hardcoded
   sub-offsets of that copy (`0x107`, `0x10f`, `0x113`, `0x115..0x126`, `0x13e..0x156`) — including a
   16-byte tape-encoded copy of the shell command to run, XOR/hash-scrambled against the same
   `tape_stream` keystream, so the *command itself* (`cat /flag.txt`) has to be encoded through the
   same pipeline that the binary uses to decode it.

The general lesson for layer 2: a **self-referential check** (a value that must equal a hash of a
message containing that same value) can't be satisfied by guessing — two general techniques apply:
(a) **iterate towards it**: feed a candidate header value in, recompute what the gate derives from
that request, feed the result back in as the next candidate, and repeat a handful of rounds — the
winning live script uses exactly this "recompute-and-resubmit" loop (4 rounds), confirmed to
produce an accepted request both locally (`worker_http_gate_probe.py`, against the real unpacked
`courier` binary) and live; or (b) **model it symbolically** and let an SMT solver find the exact
fixed point directly in one shot — `build_http_full_gate_request.py` encodes the 16-hex-nibble
header as 4-bit Z3 `BitVec`s and constrains each nibble to equal the corresponding nibble of the
FNV/mix64 chain applied to the surrounding fixed prefix/suffix bytes, which Z3 solves directly
without any iteration.

## Exploitation

1. **Spawn a private instance.** POST the NHNC token to the instancer's `/create` (cookie-preserving),
   scrape the returned instance URL.
2. **Register an edge route.** Send a UDP *seed* packet to the instance's control port, read back a
   session key (`gkey`), then send a UDP *route* packet registering an arbitrary path (e.g.
   `/YcGmCHk-vy`) to `courier:7000` — the internal worker, unreachable directly from outside.
3. **Reconstruct the `courier.cgi` gate offline.** From the unpacked payload's disassembly, re-implement
   `mix64`, `tag32`, `marker_cookie`, `jmp_key`, `heap_layout_slot/slide`, `copy_extra`, and
   `tape_stream` in Python (`craft_full_gate_body.py`). Build:
   - a `Content-Length: 0x240` (576-byte) POST body with the fixed `host_body_chain_ok` sentinel
     fields (`0x49`/`0x58` = `0x58`, `0xd0` = `0xf8`, `0xd8`/`0xe0` = the `"GILA_TER"`/`"1_METSYS"`
     magic) plus, at the request's derived heap-copy offset, the stage/cache markers and the
     16-byte `tape_stream`-scrambled `cat /flag.txt` command;
   - a `Host:` header padded to the required offset with the derived `host_cookie`;
   - a `CGI_STACK_STAGE` header brought to an accepted value — either via 4 rounds of
     "recompute-and-resubmit" (`remote_http_full_gate.py`, the approach that captured the live
     flag) or in one shot via the Z3 model of the same FNV/mix64 chain
     (`build_http_full_gate_request.py`).
4. **Local proof first.** `worker_http_gate_probe.py` fires the crafted request straight at a
   locally-run `courier` container (bypassing the UDP route step entirely) and gets back
   `NHNC{HTTP_GATE_NONCE_03}` from the container's own `/flag.txt` — confirming the *worker* gate
   logic in isolation before touching the live edge + route primitive together.
5. **Live capture.** With the route registered (step 2) and the crafted request built (step 3),
   open a raw TCP connection to the spawned instance and send the request over the newly-registered
   path. `courier.cgi` decodes the tape, runs `cat /flag.txt`, and `cgid` returns the output as the
   CGI response body — the real flag.

The end-to-end driver used for the live capture:

```python
# solve/attempt-codex-03/remote_http_full_gate.py (abridged — see repo for the full script)
def build_request(iterations=4):
    h0c, h10 = 0x11, 29
    content_length = 0x240
    seed = craft.mix64((h0c << 44) ^ (h10 << 19) ^ 0x484570243E202F2C)
    host_cookie = ((content_length << 7) ^ seed ^ 0x5353495F504F5354) & 0xFFFFFFFFFFFF
    host = ("A" * 0x558) + f"{host_cookie:012x}:7000"
    stage = "0" * 16
    for _ in range(iterations):                      # recompute-and-resubmit CGI_STACK_STAGE
        head = make_head(head_lines(host, content_length, stage))
        body, env, summary = craft.build(b"cat /flag.txt", content_length,
                                          path_info=b"/YcGmCHk-vy", courier_head=head)
        stage = env["CGI_STACK_STAGE"]
    return head + body

def main():
    base = post_create(instancer, token)              # spawn a private instance
    request = build_request()
    host, port = register_route(base)                  # UDP seed+route -> new path -> courier:7000
    resp = raw_http(host, port, request)                # fire the crafted request
    # resp contains: NHNC{I_L0ve_Pr0xy_Pr0xy_pr0xy_It_is_s0_wounderful_067b8f14916749da97de3742d3b81ffc}
```

`craft_full_gate_body.py` (the reusable gate reconstruction, imported by every script above) holds
the actual `mix64`/`tag32`/`marker_cookie`/`heap_layout_slide`/`tape_stream` re-implementation and
the `build()` function that lays every field into the POST body at the right offsets.

**Reproducibility note:** the UDP route-registration primitive (`register_route()`'s
`send_seed`/`send_route`, i.e. step 2 above) was implemented in an earlier attempt
(`attempt-codex-01`, which reversed the edge's UDP control plane — seed packet, then a route
packet keyed by the seed reply's session key) and confirmed live (`/x -> courier:7000` reached the
worker; `127.0.0.1:...` targets returned `upstream unavailable`). That attempt's script was not
preserved in the archived tree by the time this writeup was assembled, so the exact UDP wire format
is not reproduced verbatim here — the courier-gate reconstruction itself (`craft_full_gate_body.py`,
`build_http_full_gate_request.py`, `worker_http_gate_probe.py`), which is the actual novel/hard part
of the challenge, is fully self-contained and independently verified against a local `courier`
container.

## Flag + lesson

`NHNC{I_L0ve_Pr0xy_Pr0xy_pr0xy_It_is_s0_wounderful_067b8f14916749da97de3742d3b81ffc}`

It worked because the challenge stacked two independent trust failures: an HTTP-layer deny list
that a sibling UDP control channel could route around entirely, behind a worker whose *own* gate
was a self-referential hash chain rather than a real capability check. The transferable lessons:
(1) audit **every** ingress into a proxy's routing/policy state, not just the one your deny-list
patches — a name-based block on one interface is meaningless if another interface can mint new,
unblocked names for the same backend; (2) a check whose expected value is a hash of a message
containing that value is not unsolvable — iterate towards it (recompute-and-resubmit, as the
winning script does), or hand the whole chain to an SMT solver and let it find the exact fixed
point for you.
