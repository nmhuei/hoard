# Writeup: Crypto Challenge 8

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `300` |
| **Author** | `-` |
| **Solves** | `0` |

---

## 📝 Challenge Overview

The challenge presents a query-signing API using a secret-prefix MAC construction with a Merkle–Damgård hash function. The challenge description states: *\"The Signer Guards Every Query It Willingly Signs, and Signs Every Query You Extend for It.\"*

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Architecture & Construction:
  - The service authenticates query strings using a message authentication code computed as:
    $$\text{tag} = H(\text{secret} \parallel \text{message})$$
  - The endpoint allows signing specific whitelisted queries (e.g. `user=guest`) and requires a valid signature on a privileged query command (`admin=1`) to release the flag.
  - Endpoint `/api/sign?q=...` rejects any input containing `admin=`.
- Vulnerability:
  - Hash functions based on the Merkle–Damgård construction (such as SHA-256) maintain an internal state between compression function invocations that corresponds directly to the intermediate hash output.
  - Because the MAC is constructed as naive secret-prefix $H(\text{secret} \parallel m)$ rather than HMAC ($H(K \oplus \text{opad} \parallel H(K \oplus \text{ipad} \parallel m))$), an attacker who observes a valid pair $(m, \text{tag})$ can perform a **Hash Length Extension Attack**.

---

## 💻 Mathematical Reduction & Exploitation Strategy

1. **State Reconstruction**:
   - Given a signed sample query $m_{\text{orig}}$ and its tag $\text{tag}_{\text{orig}} = H(\text{secret} \parallel m_{\text{orig}})$, parse the hash output into the 8 internal 32-bit state registers $(a, b, c, d, e, f, g, h)$.
2. **Padding Computation**:
   - Compute the MD-compliant padding for an assumed secret length $L_{\text{secret}}$:
     $$\text{pad} = \text{pad}(L_{\text{secret}} + |m_{\text{orig}}|)$$
3. **Payload Extension**:
   - Append the privileged parameter:
     $$m_{\text{ext}} = \text{"&admin=1"}$$
   - Construct the new message:
     $$m_{\text{forged}} = m_{\text{orig}} \parallel \text{pad} \parallel m_{\text{ext}}$$
4. **Forged Tag Calculation**:
   - Initialize the hash engine with the internal state registers set to $\text{tag}_{\text{orig}}$ and compress $m_{\text{ext}}$ with the updated total length $(L_{\text{secret}} + |m_{\text{orig}}| + |\text{pad}| + |m_{\text{ext}}|) \times 8$.
   - The resulting hash is mathematically equal to:
     $$H(\text{secret} \parallel m_{\text{orig}} \parallel \text{pad} \parallel m_{\text{ext}})$$
5. **Execution**:
   - Submit $(m_{\text{forged}}, \text{tag}_{\text{forged}})$ to `/api/admin`.
   - Bruteforcing key lengths $L \in [1, 64]$ hits a match at $L = 16$.
   - The server validates the signature and releases the flag.

---

## 🚩 Flag

- Status: `- [x] Solved`
- Flag: `flag{da3eda72-08aa-435d-9e32-44efd5f75808}`
