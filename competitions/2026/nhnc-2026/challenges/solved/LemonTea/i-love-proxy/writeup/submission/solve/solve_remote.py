"""Stub placeholder for the edge UDP route-registration primitive.

The original implementation (`attempt-codex-01/solve_remote.py`) reversed `edge-httpd`'s UDP
control port (default 5555 in the compose file) and confirmed live that:

  1. a *seed* packet sent to that port returns a session key (`gkey`) in the reply, and
  2. a follow-up *route* packet, keyed by that `gkey`, registers an arbitrary
     `<path> -> <host>:<port>` entry into the live HTTP routing table (proven locally with
     `/p -> 127.0.0.1:19000`, and live with `/x -> courier:7000` reaching the internal worker
     while `127.0.0.1:...` targets correctly returned "upstream unavailable").

That script was not preserved in the archived `solve/` tree by the time this writeup was
assembled, so the exact UDP wire format (packet layout/fields) is not reproduced here — see
`writeup/archive/writeup.md` ("Layer 1") for what is documented about it. To restore
`remote_http_full_gate.py`'s live end-to-end capture, re-implement the two functions below
against `edge-httpd`'s UDP control port (reverse `handout/chal.zip`'s `proxy/edge-httpd` binary;
look for the UDP recv loop referenced by the `udp bind`/`UDP_PORT` strings).

The rest of the exploit chain (the `courier.cgi` gate reconstruction — the actual hard/novel part
of the challenge) is fully self-contained in `craft_full_gate_body.py` /
`build_http_full_gate_request.py` and does not depend on this module.
"""


def send_seed(sock, host, port, seed):
    raise NotImplementedError(
        "edge-httpd UDP seed-packet format not preserved in the archive; "
        "see this module's docstring and writeup/archive/writeup.md (Layer 1)."
    )


def send_route(sock, host, port, gkey, path, target):
    raise NotImplementedError(
        "edge-httpd UDP route-packet format not preserved in the archive; "
        "see this module's docstring and writeup/archive/writeup.md (Layer 1)."
    )
