# random_brainrot — Crypto (900 pts)

**Flag:** `grey{d4t4_4n4ly71c5_15_m4th_15_cRyp70_l0l_s1xs3v3n67676767}`

## Challenge

**Remote:** `nc challs.nusgreyhats.org 34067`

> six sevennnnnn

One handout file: `dist-random_brainrot.zip` containing `server.py`.

## Recon

`server.py` implements a tiny stream cipher built on the **logistic map** PRNG:

```python
class PRNG:
    def __init__(self, r, x):
        self.r = r
        self.x = x
        for i in range(1000):   # warm-up: discard first 1000 values
            self.step()

    def step(self):
        self.x = self.r * self.x * (1 - self.x)

    def generate(self):
        while self.ct <= 3000:  # up to 2000 usable bytes after warm-up
            self.step()
            byte = int(self.x * 256)
            yield byte
```

Server flow on each connection:

1. `RR` is sampled in $[3.676,\; 3.676 + \approx 7.68 \times 10^{-4})$ and **printed to the client** in full float precision.
2. A random 16-byte `SECRET` and a random seed `x` are generated.
3. The client may send hex-encoded plaintexts; each one is encrypted as:

$$c_i = b_i \oplus m_i \oplus \text{SECRET}[i \bmod 16]$$

where $b_i = \lfloor 256 \cdot x_i \rfloor$ is the $i$-th PRNG output byte.

4. If the client sends exactly `SECRET`, the server prints the flag.

The **vulnerability** is twofold: $r$ is disclosed, and the PRNG's output is a deterministic function of $r$ and the unknown seed $x_0$. With enough ciphertext the cyclic structure of `SECRET` leaks enough to reconstruct it.

## Vulnerability / key insight

### The logistic map as a byte generator

For a given parameter $r$, the logistic map

$$x_{n+1} = r \cdot x_n \cdot (1 - x_n)$$

defines a deterministic transition on $[0, 1)$. Quantising to bytes gives $b_n = \lfloor 256 x_n \rfloor \in \{0, \ldots, 255\}$. The crucial property: **if $b_n = a$, then $x_n \in [a/256,\; (a+1)/256)$**, so the next byte $b_{n+1}$ is constrained to a small set of values determined purely by $r$ and $a$.

Concretely, for each $a \in \{0, \ldots, 255\}$ we can enumerate all bytes $b$ such that the image interval

$$r \cdot [a/256,\; (a+1)/256] \cdot (1 - [a/256,\; (a+1)/256])$$

intersects $[b/256,\; (b+1)/256)$.

This gives a transition table $T_r : a \mapsto \{b : a \to b \text{ is feasible under } r\}$, computable offline once $r$ is known.

### Chosen-plaintext recovery of SECRET

Send a zero-byte plaintext of length $L$ (e.g. $L = 1800$). Then:

$$c_i = b_i \oplus \text{SECRET}[i \bmod 16], \qquad i = 0, 1, \ldots, L-1$$

For adjacent positions $(\text{pos},\; \text{pos}+1)$ sharing the same pair of SECRET residues $(j,\; j' = j+1 \bmod 16)$:

- $\text{SECRET}[j] = c[\text{pos}] \oplus a$
- $\text{SECRET}[j'] = c[\text{pos}+1] \oplus b$

…for every feasible transition $(a, b) \in T_r$. Collect all such candidate pairs $(\text{SECRET}[j], \text{SECRET}[j'])$ across all positions with residue $j$, then **intersect** the candidate sets. With 1800 bytes there are $\lfloor 1800/16 \rfloor = 112$ samples per residue, which reduces each residue-pair relation to a handful of candidates.

### Cyclic closure

After intersecting, for each residue $j$ we hold a small set of feasible pairs $(\text{SECRET}[j], \text{SECRET}[j+1 \bmod 16])$. These form 16 binary relations on $\{0, \ldots, 255\}^2$ that must be simultaneously satisfied — a **cyclic consistency** constraint:

$$\text{SECRET}[0] \to \text{SECRET}[1] \to \cdots \to \text{SECRET}[15] \to \text{SECRET}[0]$$

A depth-first search over this cycle, closing the back-edge $(\text{SECRET}[15], \text{SECRET}[0])$, typically produces exactly one solution.

This approach is purely algebraic: no floating-point inversion, no brute-force over the seed, no knowledge of $x_0$.

## Exploitation

**Step 1 — Precompute the transition table.**
Given $r$ (received from the server), build $T_r$ by evaluating the logistic map over each unit interval $[a/256, (a+1)/256)$ and collecting all output bytes.

**Step 2 — Oracle query.**
Send 1800 zero bytes; receive 1800 ciphertext bytes.

**Step 3 — Build edge relations per residue.**
For each residue $j \in \{0, \ldots, 15\}$ and each position $\text{pos} \equiv j \pmod{16}$:

- Enumerate all feasible $(a, b) \in T_r$ pairs.
- Map each to candidate pair $(\text{SECRET}[j], \text{SECRET}[j+1 \bmod 16]) = (c[\text{pos}] \oplus a,\; c[\text{pos}+1] \oplus b)$.
- Intersect with the running candidate set for residue $j$.

**Step 4 — Cyclic DFS.**
Traverse the 16 binary relations with backtracking; close the cycle at $j = 15$ to check $(\text{SECRET}[15], \text{SECRET}[0])$. This yields a unique 16-byte candidate.

**Step 5 — Submit SECRET.**
Send the 16-byte secret in hex on the same connection; the server prints the flag.

```python
#!/usr/bin/env python3
import argparse
import math
import re
import socket
import sys
import time


FLAG_RE = re.compile(rb"grey\{[^}\r\n]*\}")


class BufferedSocket:
    def __init__(self, sock):
        self.sock = sock
        self.buf = b""

    def recv_until(self, token, timeout=8.0):
        deadline = time.monotonic() + timeout
        while token not in self.buf:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(f"timed out waiting for {token!r}; buffer={self.buf[:200]!r}")
            self.sock.settimeout(remaining)
            chunk = self.sock.recv(4096)
            if not chunk:
                raise EOFError(f"connection closed waiting for {token!r}; buffer={self.buf[:200]!r}")
            self.buf += chunk
        idx = self.buf.index(token) + len(token)
        out, self.buf = self.buf[:idx], self.buf[idx:]
        return out

    def recv_line(self, timeout=8.0):
        return self.recv_until(b"\n", timeout)

    def recv_available(self, timeout=2.0):
        self.sock.settimeout(timeout)
        chunks = [self.buf]
        self.buf = b""
        while True:
            try:
                chunk = self.sock.recv(4096)
            except socket.timeout:
                break
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks)

    def send_line(self, line):
        self.sock.sendall(line + b"\n")


def logistic_nexts(r, eps=1e-12):
    nexts = []
    for a in range(256):
        lo = a / 256.0
        hi = (a + 1) / 256.0
        points = [lo, hi]
        if lo <= 0.5 <= hi:
            points.append(0.5)
        values = [r * x * (1.0 - x) for x in points]
        mn = max(0.0, min(values) - eps)
        mx = min(1.0, max(values) + eps)

        possible = []
        for b in range(256):
            blo = b / 256.0
            bhi = (b + 1) / 256.0
            if mx >= blo - eps and mn <= bhi + eps:
                possible.append(b)
        nexts.append(possible)
    return nexts


def edge_relations(r, ciphertext):
    nexts = logistic_nexts(r)
    relations = []
    for residue in range(16):
        pairs = None
        for pos in range(residue, len(ciphertext) - 1, 16):
            current = set()
            c0 = ciphertext[pos]
            c1 = ciphertext[pos + 1]
            for byte0, possible_nexts in enumerate(nexts):
                secret0 = c0 ^ byte0
                for byte1 in possible_nexts:
                    current.add((secret0, c1 ^ byte1))

            pairs = current if pairs is None else pairs & current
            if not pairs:
                raise ValueError(f"no feasible secret-byte transition at residue {residue}")
        relations.append(pairs)
    return relations


def solve_cycle(relations, limit=32):
    adjacency = []
    for relation in relations:
        by_first = {}
        for first, second in relation:
            by_first.setdefault(first, set()).add(second)
        adjacency.append(by_first)

    solutions = []
    for first_byte in sorted(adjacency[0]):
        secret = [first_byte]

        def dfs(residue):
            if len(solutions) >= limit:
                return
            if residue == 15:
                if (secret[15], secret[0]) in relations[15]:
                    solutions.append(bytes(secret))
                return
            for next_byte in sorted(adjacency[residue].get(secret[residue], ())):
                secret.append(next_byte)
                dfs(residue + 1)
                secret.pop()

        dfs(0)
    return solutions


def recover_secret(r, ciphertext):
    relations = edge_relations(r, ciphertext)
    print("edge candidate counts:", " ".join(str(len(x)) for x in relations), file=sys.stderr)
    solutions = solve_cycle(relations)
    if len(solutions) != 1:
        rendered = ", ".join(s.hex() for s in solutions[:8])
        raise ValueError(f"expected one secret, got {len(solutions)}: {rendered}")
    return solutions[0]


def solve_remote(host, port, query_len):
    with socket.create_connection((host, port), timeout=10.0) as sock:
        reader = BufferedSocket(sock)
        banner = reader.recv_until(b"Enter message (in hex): ")
        rr_line = banner.split(b"\n", 1)[0].strip()
        r = float(rr_line)
        print(f"r={r:.15f}", file=sys.stderr)

        reader.send_line(b"00" * query_len)
        ct_line = reader.recv_line(timeout=15.0).strip()
        ciphertext = bytes.fromhex(ct_line.decode())
        if len(ciphertext) != query_len:
            raise ValueError(f"expected {query_len} ciphertext bytes, got {len(ciphertext)}")

        secret = recover_secret(r, ciphertext)
        print(f"secret={secret.hex()}", file=sys.stderr)

        reader.send_line(secret.hex().encode())
        final = reader.recv_available(timeout=4.0)
        match = FLAG_RE.search(final)
        if not match:
            raise ValueError(f"secret sent but no flag seen; output={final!r}")
        return match.group(0).decode(), secret.hex(), final.decode(errors="replace")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="challs.nusgreyhats.org")
    parser.add_argument("--port", type=int, default=34067)
    parser.add_argument("--query-len", type=int, default=1800)
    args = parser.parse_args()

    flag, secret_hex, transcript = solve_remote(args.host, args.port, args.query_len)
    print(f"FLAG={flag}")
    print(f"SECRET_HEX={secret_hex}")
    print("TRANSCRIPT_BEGIN")
    print(transcript, end="" if transcript.endswith("\n") else "\n")
    print("TRANSCRIPT_END")


if __name__ == "__main__":
    main()
```

## Flag + lesson

`grey{d4t4_4n4ly71c5_15_m4th_15_cRyp70_l0l_s1xs3v3n67676767}`

Disclosing a chaotic map's parameter $r$ is not the same as disclosing its state — but it is enough. Because the logistic byte output is a coarse quantisation of a continuous interval, each observed byte constrains the next to a small finite set. XOR-ing that against a short cyclic key turns the problem into an intersection puzzle with 16 cyclic edge constraints: collect enough samples per residue to collapse each edge relation to a singleton, close the cycle with DFS, and the key falls out without ever recovering the PRNG seed. The lesson: **stream ciphers built on a chaotic map remain vulnerable to chosen-plaintext attacks if the map parameter is leaked, because interval-arithmetic over the byte quantisation reconstructs the key without recovering the continuous state.**
