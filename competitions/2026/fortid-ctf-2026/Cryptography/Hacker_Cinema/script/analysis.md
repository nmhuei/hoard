# Cryptographic Analysis: Hacker Cinema

## 1. Challenge Architecture

| Parameter | Specification |
| :--- | :--- |
| Curve | secp256k1 ($y^2 = x^3 + 7 \pmod P$) |
| Order $N$ | `0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141` |
| Signature Algorithm | ECDSA-secp256k1-SHA256 |
| Target Objective | Redeem a verified ticket with `winner: true` at `/check` |

---

## 2. Nonce Derivation Disparity

The service computes the ECDSA nonce $k$ deterministically via:
$$\text{HMAC-SHA256}(k_{nonce}, \text{"ticket-v1\|"} \mathbin{\Vert} \text{canonical\_json}(domain))$$

The domain dictionary contains:
- `movie`: `'Hackers'`
- `screen`: `'mainframe-1'`
- `seat`: user-provided seat identifier (e.g., `'A01'`)
- `date`: `kiosk_partition_date(screeningTs)`
- `winner`: `false`

The ticket message signed by ECDSA contains:
- `date`: `ticket_date_from_timestamp(screeningTs)`

---

## 3. Calendar Inconsistency around Year 0000

In PHP 8.4, `DateTimeImmutable::createFromFormat('U', (string)$ts)` and `new DateTimeImmutable('@' . (string)$ts)` diverge around negative timestamps near Year 0000:

| Timestamp $ts$ | `ticket_date_from_timestamp` | `kiosk_partition_date` |
| :--- | :--- | :--- |
| `-62164729600` | `0000-01-29` | `0000-01-29` |
| `-62164643200` | `0000-01-30` | `0000-01-29` |

### Consequences:
1. Both requests produce the same `kiosk_partition_date` (`0000-01-29`).
2. Therefore, both requests yield the same nonce $k$.
3. The ticket messages differ in date (`0000-01-29` vs `0000-01-30`), yielding $z_A \ne z_B$.

---

## 4. Key Recovery & Ticket Forgery

With two signatures $(r, s_A)$ and $(r, s_B)$ sharing nonce $k$:
$$k = \frac{z_A - z_B}{s_A - s_B} \pmod N$$
$$d = \frac{s_A \cdot k - z_A}{r} \pmod N$$

After extracting private key $d$:
1. Construct ticket JSON with `winner = true`.
2. Generate valid signature $(r_{win}, s_{win})$ using recovered $d$.
3. Encode payload as QR code image.
4. Submit image to `/check` to obtain flag.
