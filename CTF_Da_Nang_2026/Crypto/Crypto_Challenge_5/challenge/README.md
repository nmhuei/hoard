# Crypto Challenge 5

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `300` |
| **Solves** | 0 |
| **Tags** | `difficulty:medium` |

## 📝 Description

The KMS Announces the Bounty to Three Partners, and Only Encrypts It Three Times.


## 📦 Files & Resources

- Remote Container Endpoint: `https://b3557888-13e1-46ec-bb08-4a3cce927c7b.172.31.102.101.nip.io/`

## 🚩 Flag & Solution

- [x] Solved

```
flag{c1ef87c8-15c6-4d18-b67a-6a72455b743a}
```

### Writeup / Notes

1. The service exposes 3 public broadcast endpoints `/api/broadcast/0`, `/api/broadcast/1`, and `/api/broadcast/2`, corresponding to 3 partners (HUTECH, DN-University, FPT-University).
2. Each partner provides an RSA ciphertext $c_i$ and modulus $n_i$ (~1024 bits), all encrypted with common exponent $e = 3$.
3. The underlying payload is 96 bytes long ($m < 2^{768}$). Because $m^3 < 2^{2304} \ll n_0 n_1 n_2 \approx 2^{3070}$, Håstad's broadcast attack applies directly without wrap-around modulo $N$.
4. Applying CRT gives $C = m^3$. Taking the integer cube root of $C$ yields the wire payload:
   `b'flag{c1ef87c8-15c6-4d18-b67a-6a72455b743a}|-broadcast-KMS-1.0|2150d4f920af203bb76fc740748befa5de'`
