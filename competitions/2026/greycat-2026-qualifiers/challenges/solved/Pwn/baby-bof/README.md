# baby-bof  ·  Pwn

## Challenge
> We identified a stack buffer overflow in the index.cgi program. Can you exploit it?
> The flag is in `/flag.txt` on the server.

Connection: `nc challs.nusgreyhats.org 32367`

## Handout
```
handout/
├── Dockerfile
├── README.md
├── docker-compose.yml
├── flag.txt
├── index.cpp
└── lighttpd.conf
```

## Analysis
- HTTP/CGI service: lighttpd `:8080` → host `:32367`; exploit via HTTP requests with `Authorization: Basic <b64>` header.
- Bug: `decode_base64(basic_auth, decoded)` writes base64 output into `char decoded[0x100]` with no bounds check → classic stack overflow driven by the `Authorization` header.
- Build flags: `g++ -std=c++17 -static -fstack-protector-strong -no-pie` → static, no-PIE, stack canary, NX.
- `decoded` @ `rbp-0x110`, canary @ `rbp-0x8`; all pointers/args (incl. `flag` arg @ `rbp-0x140`) sit *below* `decoded`, so overflow reaches canary → saved RBP → return address.
- CGI = fresh `fork+exec` per request ⇒ canary re-randomized each request (no byte-by-byte brute), no info-leak path. `main` wraps in `try/catch (std::invalid_argument)` — C++ exception unwinding is the canary-bypass angle.

## Dead ends
- Byte-by-byte canary brute: not viable — fresh process per request.
- Direct info-leak: no path to client over HTTP/CGI.
