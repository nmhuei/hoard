---
title: "SABLE - ai"
date: "2026-05-30"
---

# SABLE - ai - 124 pts

**Flag:** `grey{w40w_Y0u_h4Z_a_L0t_oF_Fr3n5_inDeEd_:0}`

## Challenge
The prompt described a spam detector that looks at a user's friends and decides whether the user is suspicious.

Connection: `nc challs.nusgreyhats.org 38267`

The handout contained `server.py`, `model.py`, `model.pt`, `graph_utils.py`, `public_graph.json`, and `requirements.txt`.

## Recon
The model is `SDPAEgoSpamNet`, a single-target graph-attention classifier. For the target user, the target feature vector is the query and the target's friends are the keys and values. The attention output is concatenated with a transformed target vector and passed through a final linear classifier.

The server accepts a JSON payload, validates it with `graph_utils.validate_and_apply_payload`, adds the requested friend nodes and edges, and returns the flag when the target risk falls below `0.05`. The baseline target risk was effectively `1.0`.

The useful decomposition is:

```text
logit = fixed_target_part + W_attended . attended
attended = softmax(q k^T / 2) . v
```

The target-side term is fixed. Only the attention-weighted friend value can be controlled.

## Key Insight
This was a white-box adversarial graph-editing problem. Since the model weights and graph validator were given, the payload could be optimized directly against the real model instead of guessed from queries.

For a new friend feature vector, `report` and `external_link` are bad for both attention and the final classifier, while `realness` and `trust` are good. `overlap` and `interaction` are the tradeoff: they attract attention, but also push the classifier in the wrong direction. The validator blocks the naive perfect node through plausibility rules, forcing a small amount of report/external-link noise.

The optimum sits near high overlap and moderate interaction: roughly `overlap = 0.95`, `interaction = 0.72`, `realness = trust = 1.0`, with just enough `report` and `external_link` to pass the validator.

## Exploitation
The payload adds six new friends. Six diverse near-optimal nodes pull most of the softmax attention away from the original spam-ring neighbors, so the attended value is dominated by the crafted low-risk friends.

`solve/optimize.py` performs Adam optimization against the exact `model.pt` forward pass, adds soft penalties for the validator's plausibility and diversity constraints, repairs the final rows into the feasible region, and verifies the result through the real `validate_and_apply_payload` function. The final payload is committed as `solve/payload.json`.

The repaired payload validated at:

```text
ok: true
risk: 0.028754
threshold: 0.05
```

The final live submission script is:

```python
#!/usr/bin/env python3
"""Submit the proven SABLE payload to the live service and print the flag."""
import socket, sys, time
from pathlib import Path

HOST, PORT = "challs.nusgreyhats.org", 38267
PAYLOAD = (Path(__file__).resolve().parent / "payload.json").read_bytes()


def attempt():
    s = socket.create_connection((HOST, PORT), timeout=15)
    s.settimeout(3)
    pre = b""
    try:
        chunk = s.recv(4096)
        if chunk:
            pre += chunk
    except socket.timeout:
        pass
    s.settimeout(15)
    s.sendall(PAYLOAD)
    try:
        s.shutdown(socket.SHUT_WR)
    except OSError:
        pass
    buf = pre
    try:
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            buf += chunk
    except socket.timeout:
        pass
    s.close()
    return buf.decode("utf-8", "replace")


def main():
    wait = "--wait" in sys.argv
    while True:
        try:
            print(attempt())
            return 0
        except (ConnectionRefusedError, socket.timeout, OSError) as e:
            print(f"[service down] {type(e).__name__}: {e}", file=sys.stderr)
            if not wait:
                return 1
            time.sleep(20)


if __name__ == "__main__":
    raise SystemExit(main())
```

Running it against the live challenge returned:

```text
grey{w40w_Y0u_h4Z_a_L0t_oF_Fr3n5_inDeEd_:0}
```

## Flag & Lesson
`grey{w40w_Y0u_h4Z_a_L0t_oF_Fr3n5_inDeEd_:0}`

The reusable lesson is that white-box ML challenges often become constrained optimization problems. Read the validator first, derive which features control attention versus output score, and optimize under the exact constraints instead of trying random payloads.
