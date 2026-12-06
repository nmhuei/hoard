# Cryptographic Modeling and Analysis: VinAI SecureChat (AES-CTR Nonce/Keystream Reuse)

## 1. System Overview and Parameters
- **Cipher Primitive:** AES-128 in CTR (Counter) mode.
- **Key Scope:** Session-scoped key $K$ and nonce $N$.
- **Endpoint:**
  - Archival logs: `/api/log` (JSON export of transcripts for session `2026-04-15`).
  - Encryption Oracle: `POST /api/send` with `{"text": "<user_input>"}`.

## 2. Mathematical Primitive and Security Reduction
In AES-CTR mode:
Given a key $K$ and nonce/initial counter $IV_0$, the block cipher produces a pseudorandom stream of blocks:
$$S = E_K(IV_0) \mathbin{\Vert} E_K(IV_1) \mathbin{\Vert} E_K(IV_2) \mathbin{\Vert} \dots$$

The ciphertext $C$ for a plaintext $P$ is computed as:
$$C = P \oplus S[0 : |P|]$$

### Flaw: Nonce / Counter Reuse (Two-Time / Multi-Time Pad)
The service re-initializes the counter to $IV_0$ for every message within the session, instead of incrementing or generating a fresh nonce per message.
Therefore, for any message $i$:
$$C_i = P_i \oplus S[0 : |P_i|]$$
where $S$ is identical across all messages in that session.

### Chosen-Plaintext Attack (CPA) / Oracle Recovery
Because the gateway exposes `/api/send`, an attacker can submit a chosen plaintext $P_{\text{probe}}$ of length $L \ge \max_i |C_i|$:
$$C_{\text{probe}} = P_{\text{probe}} \oplus S[0 : L]$$

The attacker directly recovers the keystream prefix:
$$S[0 : L] = C_{\text{probe}} \oplus P_{\text{probe}}$$

With $S$ known, any ciphertext $C_i$ with $|C_i| \le L$ is decrypted without knowing key $K$ or nonce $N$:
$$P_i = C_i \oplus S[0 : |C_i|]$$
