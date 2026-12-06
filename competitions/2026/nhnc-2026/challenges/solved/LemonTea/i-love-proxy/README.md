# I Love Proxy  ·  LemonTea · 500 pts

## Challenge

**Remote:** `http://160.30.99.189:8100/`

Proxy Proxy Proxy another proxy chall but it seems different

http://160.30.99.189:8100/
> Note: This is not the part of the challenge please don't attack it

## Handout

- `chal.zip`

## Analysis

- **GPT HANDOFF SCOPE (OFFLINE — you CANNOT reach the live service, but you CAN run the whole stack locally):** the handout `chal.zip` ships the COMPLETE stack (`docker-compose` + `edge-httpd` front proxy + `cgid`/`courier.cgi` CGI worker + Dockerfiles, which bake a TESTFLAG at `/internal/flag`). **`docker compose up` locally, develop + VERIFY the exploit against your own instance, then hand back the EXACT HTTP request(s)** to replay against the live `http://160.30.99.189:8100/`. TASK: find the request-parsing DIFFERENTIAL between `edge-httpd` and `courier.cgi` that lets an EXTERNAL request reach the internal-only `/internal/flag` (edge-httpd blocks `/internal/*`; the CGI resolves paths/headers differently). RE both binaries to find WHERE they disagree, then explore: encoded/double-encoded slashes, `..;/`, `%2e`/`%2f`, absolute-URI request line, duplicate/space-prefixed Host or path, trailing dot, CL.TE/TE.CL smuggling, header/newline injection into the CGI env (`PATH_INFO`/`SCRIPT_NAME`). DELIVER: the winning request + why it works. Room to discover the exact primitive.

- Codex attempt 01 reversed the edge UDP control plane. A seed packet plus route packet can register arbitrary edge routes; local proof `solve/attempt-codex-01/route_probe.py` registered `/p -> 127.0.0.1:19000` and received the local nonce flag from a throwaway upstream.
- Live instancing requires the NHNC token with cookie-preserving POST to `/create`; `solve/attempt-codex-01/spawn_and_exploit.py` handles this without writing the token.
- Live route primitive works against spawned instances: route `/x -> courier:7000` reaches the worker; localhost targets return `upstream unavailable`.
- `courier.cgi` is packed. Codex attempt 01 unpacked it with `solve/attempt-codex-01/unpack_courier_payload.py` into `solve/attempt-codex-01/recon/courier_payload.elf`; the real gate is `host_body_chain_ok`, not the edge route.
- Codex attempt 03 solved the second-stage worker gate. The winning request registers `/YcGmCHk-vy -> courier:7000`, sends a 576-byte POST whose internal body field still advertises `0xf8`, fills the copied heap/tape fields after `host_body_chain_ok`, and decrypts the final command to `cat /flag.txt`. `solve/attempt-codex-03/remote_http_full_gate.py` reproduces the live flag and passed the `verify_flag` nonce gate.

## Dead ends

- Direct routing to worker flag paths (`/flag`, `/flag.txt`, `/admin/flag`) only returns `flag export requires render worker approval`.
- Client headers, `Proxy:`/httpoxy guesses, route flag variants, and simple GET/POST query parameters did not satisfy the render-worker approval gate.
- Visual/LSB-plane and container-carving sweeps over `chal.zip` and extracted files found no hidden flag: bit-plane renders, offset/stride LSB decoding, ZIP comments/extra fields, overlays, and nested signatures only exposed the local `NHNC{TEST}` config value and normal ZIP/ELF structure.
