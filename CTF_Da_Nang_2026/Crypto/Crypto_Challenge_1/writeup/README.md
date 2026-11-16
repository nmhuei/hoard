# Writeup: Crypto Challenge 1

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `100` |
| **Author** | `-` |
| **Solves** | `1` |

---

## 📝 Challenge Overview

End-to-end encryption, a very public compliance export, and an admin who keeps putting secrets in the archive.

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `https://15683da5-70f0-42c1-beed-72d90de09992.172.31.102.101.nip.io/`
- Primitive: AES-128 in CTR mode with an 8-byte nonce.
- Public Transcripts: The dashboard exposes `/sessions/2026-04-15` and a compliance export at `/api/log`.
- Composition Oracle: The console allows users to send messages via `POST /api/send`, which are encrypted and appended to the transcript.
- Vulnerability:
  CTR mode generates a keystream stream $S$ by encrypting successive counter blocks with key $K$ and initial nonce $IV_0$. The application uses the exact same session key and nonce for every message, resetting the counter to 0 for each message rather than generating fresh nonces or advancing the counter stream across messages.
  Consequently, all messages $i$ in the session satisfy:
  $$C_i = P_i \oplus S[0 : |P_i|]$$

---

## 💻 Mathematical Reduction & Exploitation Strategy

1. Send a chosen plaintext $P_{\text{probe}}$ of length 512 bytes (e.g. `'A' * 512`) to `POST /api/send`.
2. Retrieve the updated transcript from `GET /api/log`. The final ciphertext $C_{\text{probe}}$ corresponds to the probe.
3. Extract the keystream prefix:
   $$S[0 : 512] = C_{\text{probe}} \oplus P_{\text{probe}}$$
4. Decrypt previous messages in the transcript by XORing with $S$:
   $$P_i = C_i \oplus S[0 : |C_i|]$$
5. In message sequence 2 from admin:
   `[admin] Session flag for the internal audit: flag{d15e2566-9ebb-465f-ac12-d011a65e7697} -- do not share it publicly.`

Exploit script is located at [`../solver/solve.py`](../solver/solve.py).

```bash
python3 ../solver/solve.py
```

---

## 🚩 Flag

- Status: `- [x] Solved`
- Flag: `flag{d15e2566-9ebb-465f-ac12-d011a65e7697}`
