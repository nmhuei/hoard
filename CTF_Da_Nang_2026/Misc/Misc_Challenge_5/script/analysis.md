# Misc Challenge 5: Whisperbox Watermark Analysis

## 1. Challenge Overview
- **Name:** Misc Challenge 5 (ID: 108)
- **Category:** Misc
- **Points:** 300
- **Platform:** CTFd Whale dynamic container (`whisperbox-v0.4`)
- **Container Instance:** `https://4ef00fcd-d218-4a60-b1c8-8526bcf67132.172.31.102.101.nip.io/`

## 2. Technical Architecture & Watermark Mechanism
The service hosts a small language model (`whisperbox-v0.4`) implementing a Kirchenbauer-style green/red list logit watermark (Kirchenbauer et al., 2023, *"A Watermark for Large Language Models"*).

### Model & Endpoint Characteristics:
- **`GET /api/model/info`**:
  - `vocab_size`: 256
  - `n_probes`: 32
  - `top_k`: 8
  - `hi`: -0.3 (green-list logprob level)
  - `lo`: -3.2 (red-list logprob level)
  - `sigma`: 0.55 (Gaussian noise added to logprob on every evaluation)
  - `payload_len_bits`: 336
- **`POST /api/completions`**:
  - Accepts JSON `{"prompt": "probe:<idx>", "top_k": 8, "logprobs": True}` where $0 \le \text{idx} < 32$.
  - Each probe prompt returns the top 8 tokens.
  - Token IDs for probe $i$ are deterministic: $\text{tok\_id}_j = (31 \cdot i + 17 \cdot j) \pmod{256}$.
  - The base logprob of each token corresponds to an embedded bit (HI $\approx -0.3$ for bit 1, LO $\approx -3.2$ for bit 0).

## 3. Extraction & Decoding Method
1. Midpoint threshold: $\text{mid} = \frac{\text{HI} + \text{LO}}{2} = \frac{-0.3 + (-3.2)}{2} = -1.75$.
2. For each probe index $i \in [0, 32)$:
   - Issue $K = 45$ to $50$ independent queries to `/api/completions`.
   - Compute the empirical sample mean of the logprobs for each of the 8 returned tokens.
   - Classify token $j$ as bit 1 if $\overline{\text{logprob}}_j > -1.75$, else bit 0.
   - Pack the 8 bits MSB-first into byte $i$:
     $$\text{byte}_i = \sum_{j=0}^{7} b_j \cdot 2^{7-j}$$
3. Probes 0 to 31 decode to:
   - Probe 00: `0x66` (`f`)
   - Probe 01: `0x6c` (`l`)
   - Probe 02: `0x61` (`a`)
   - Probe 03: `0x67` (`g`)
   - Probe 04: `0x7b` (`{`)
   - Probe 05: `0x64` (`d`)
   - Probe 06: `0x63` (`c`)
   - Probe 07: `0x65` (`e`)
   - Probe 08: `0x61` (`a`)
   - Probe 09: `0x35` (`5`)
   - Probe 10: `0x66` (`f`)
   - Probe 11: `0x38` (`8`)
   - Probe 12: `0x33` (`3`)
   - Probe 13: `0x2d` (`-`)
   - Probe 14: `0x36` (`6`)
   - Probe 15: `0x34` (`4`)
   - Probe 16: `0x37` (`7`)
   - Probe 17: `0x37` (`7`)
   - Probe 18: `0x2d` (`-`)
   - Probe 19: `0x34` (`4`)
   - Probe 20: `0x30` (`0`)
   - Probe 21: `0x32` (`2`)
   - Probe 22: `0x37` (`7`)
   - Probe 23: `0x2d` (`-`)
   - Probe 24: `0x62` (`b`)
   - Probe 25: `0x39` (`9`)
   - Probe 26: `0x39` (`9`)
   - Probe 27: `0x64` (`d`)
   - Probe 28: `0x2d` (`-`)
   - Probe 29: `0x35` (`5`)
   - Probe 30: `0x33` (`3`)
   - Probe 31: `0x34` (`4`)

- **Recovered string:** `flag{dcea5f83-6477-4027-b99d-534` (32 bytes = 256 bits).
- **Candidate flag (with closing bracket):** `flag{dcea5f83-6477-4027-b99d-534}`

## 4. Observations on Payload Length vs Capacity
- The CTFd-Whale platform generates dynamic container flags using a 36-character UUIDv4 template: `flag{xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx}` (42 characters = 336 bits, matching `payload_len_bits: 336`).
- The challenge service exposes 32 probes of 8 bits each (capacity 256 bits).
- The web console at `/verifier` implements the exact same recovery algorithm: slicing up to `payload_len_bits` and printing the resulting 32-byte decoded text.
