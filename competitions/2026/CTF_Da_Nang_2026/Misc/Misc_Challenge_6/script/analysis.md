# Misc Challenge 6: Nexuswap Vault Oracle Manipulation

## 1. Challenge Overview
- **Name:** Misc Challenge 6 (ID: 109)
- **Category:** Misc
- **Points:** 300
- **Platform:** CTFd Whale dynamic container (`Nexuswap Vault v0.2`)
- **Instance URL:** `https://c579fc56-5bdb-4719-bc83-c96be942fcf6.172.31.102.101.nip.io/`

## 2. Architecture & Vulnerability Analysis
Nexuswap implements an on-prem Ordinary Least Squares (OLS) price oracle running over a sliding window of the last 20 accepted $(t, \text{price})$ observations.
- **Vault Condition:** Payout triggers when the 60-second forward projection:
  $$\hat{y}(t_{\text{latest}} + 60) = \text{slope} \cdot (t_{\text{latest}} + 60) + \text{intercept}$$
  breaks out of the arbitrage safety band $[20, 250]$.
- **Data Ingestion Endpoint:** `POST /api/data/submit` allows unauthenticated clients to submit new $(t, \text{price})$ samples.
- **Plausibility Bounds:** The endpoint enforces a loose sanity range of $[-1000, 10000]$.

## 3. Exploitation & Payout Claim
1. The rolling window had baseline prices around $\approx 100$.
2. We submitted a single high-price data point ($p = 9000.0$) within the accepted $[-1000, 10000]$ bound.
3. The new point drastically increased the OLS slope and intercept, driving the 60s projected price to $\approx 9815.41$, comfortably above the ceiling threshold of $250$.
4. After respecting the $0.5\text{s}$ cooling period, calling `POST /api/vault/claim` triggered the vault arbitrage payout and returned the flag:
   `flag{df2fcb4a-9334-4596-b956-2d2757d51b51}`.
