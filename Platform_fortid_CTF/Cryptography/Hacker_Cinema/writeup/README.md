# Hacker Cinema - Writeup

## 1. Challenge Summary

| Property | Value |
| :--- | :--- |
| Category | Cryptography |
| Platform | rCTF (FortID CTF) |
| Primitive | ECDSA (secp256k1) Nonce Collision |
| Flag | `FortID{F0rg3_7h3_T1ck37_4nd_H4CK_TH3_PL4N3T!_4160e13a69}` |

---

## 2. Discovery Trail and Vulnerability

### A. Discovery Triggers
- Audited ticket issuance logic in `src/tickets.php`.
- Observed that the ECDSA nonce is derived deterministically from `$domain`.
- Identified that `$domain['date']` uses `kiosk_partition_date($screeningTs)`.
- Identified that `$ticket['date']` uses `ticket_date_from_timestamp($screeningTs)`.
- Detected that `/buy` allows an arbitrary integer parameter `screening` between `-70000000000` and `4102444800`.
- Inspected `src/calendar.php` and discovered two distinct date parsing methods:
  - `DateTimeImmutable::createFromFormat('U', (string)$ts)`
  - `new DateTimeImmutable('@' . (string)$ts)`

### B. Dead-ends & Pivots
- Initial hypothesis: Searched for formatting differences across random 64-bit integer ranges.
- Initial test checked 1,000,000 random samples and found 0 differences.
- Pivoted to exhaustive calendar day analysis over all 857,667 permissible days.
- Discovered an exact divergence point at timestamp `-62164643200`:
  - `ticket_date_from_timestamp(-62164643200)` returned `0000-01-30`.
  - `kiosk_partition_date(-62164643200)` returned `0000-01-29`.
  - Conversely, at `-62164729600`, both functions returned `0000-01-29`.

### C. Exploit Strategy
1. **Trigger Nonce Reuse**:
   - Query `/buy` with seat `'A01'` and timestamp `-62164729600`.
   - Query `/buy` with seat `'A01'` and timestamp `-62164643200`.
   - Both requests produce the same partition date (`0000-01-29`), so $k_A = k_B$.
   - The ticket message dates differ (`0000-01-29` vs `0000-01-30`), so $z_A \ne z_B$.
2. **Recover Private Key**:
   $$k = \frac{z_A - z_B}{s_A - s_B} \pmod N$$
   $$d = \frac{s_A \cdot k - z_A}{r} \pmod N$$
3. **Sign Winning Ticket**:
   - Construct ticket object with `winner: true`.
   - Compute signature with recovered private key $d$.
   - Render ticket JSON into a QR code PNG.
   - Upload QR image to `/check`.

---

## 3. Exploit Execution

1. Executed python solver against `https://hacker-cinema-e7f9f9a37b0e.inst5.ctf.fortid.com`.
2. Recovered private key `d = 0xada998ec736391ecb7dc5546768e09ac4982b4e828a133af69635f01fa823dcc`.
3. Generated QR payload for `winner: true` and submitted to `/check`.
4. Extracted flag from response.

---

## 4. Flag

```
FortID{F0rg3_7h3_T1ck37_4nd_H4CK_TH3_PL4N3T!_4160e13a69}
```
