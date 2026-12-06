# Analysis — EU Gift

## 1. Source review (`handout.zip` -> `eu_gift/app.py`, `config.yml`)
- `GET /` + `POST /flag` creates EVS verification session, renders QR (`verify.html`).
- `GET /verification-session/<id>/status` proxies to EVS `fetch_verification_session_status`.
  No binding between the browser session and `verification_session_id` — arbitrary UUID accepted.
- `GET /flag/<id>` re-fetches EVS status, calls `evaluate_claims`, renders `private/flag.svg|jpg`
  only if `allowed == True`.
- `evaluate_country_claims`: `issuing_country` must be valid ISO alpha-2, then
  `blocked` check against `BLOCKED_COUNTRIES` from `config.yml`.

## 2. Norway problem (root allowlist bypass)
- `config.yml` line `  - NO` unquoted. PyYAML 6.0.2 (YAML 1.1) parses `NO` as `False`.
- Verified: `[x for x in blocked if not isinstance(x,str)] == [False]`,
  `blocked_count==249`, `pycountry==249`, `set(codes)-set(blocked)=={'NO'}`.
- So `normalize_country_value("NO") == ["NO"]`, `"NO" not in {False,...}` -> `("NO","allowed")`.
- Flag meme (Haaland) confirms Norway intent. All other 248 valid codes are blocked.

## 3. Verifier (EVS `https://evs.fortid.com`) findings
- `POST /verification-session/initiate` with handout `api_key=9LFH...` works.
- `trustConfig` accepts string `"trust_all"` (200) — list `[{"type":"trust_all"}]` 400,
  empty 400. So attacker can create permissive sessions with the leaked key.
- `GET /verification-session/status/{id}` with same key returns `IN_PROGRESS`.
- Remote app `GET /verification-session/<attacker_sid>/status` returned
  `{"status":"IN_PROGRESS"}` — proves **session confusion**: app queries the same
  EVS backend with the same key, no ownership check.
- `response_mode=direct_post.jwt`: wallet must POST `response=<JWE>` (form urlencoded)
  to `.../protocol/authorization-response/<state>`. Manual JWE (ECDH-ES+A256GCM)
  avoided by using official FortID Wallet Service.

## 4. Official protocol path (docs.fortid.com)
- Wallet backend `https://ews.fortid.com`, auth `POST https://cape.fortid.com/token` (no body).
- `POST /wallets` -> walletId. Issuer `https://eis.fortid.com`, playground key
  `HCLN4ZKn...`, issuer `fortid_issuer` supports `eu.europa.ec.eudi.pid_vc_sd_jwt`
  (vct `urn:eudi:pid:1`) with claim `issuing_country`.
- Issuance: `POST /control/issuer/fortid_issuer/initiate` with flat SD-JWT claims
  (`place_of_birth` string, dates `...T00:00:00Z`), `PreAuthorizedCodeWithoutTxCode`
  -> `credentialOfferUri`. Wallet `.../issue/initiate` -> `.../issue/{sid}/consent`
  `{"preAuthorizedCodeFlow":{}}` -> `ISSUANCE_SUCCEEDED`.
- Verification: EVS initiate trust_all -> `authorization_request`. Wallet
  `.../verify/initiate` -> `.../verify/{wvsid}/session-status` shows
  `matching_credentials[0].decodedPayload issuing_country=NO` -> `.../verify/{wvsid}/present`
  `{"selectedCredentialId":...}` -> EVS `VERIFICATION_SUCCEEDED presentedClaims {issuing_country:NO}`.
- Redeem: `GET https://<inst>/flag/<evs_vsid>` -> `Verified issuing country: NO` +
  `data:image/jpeg;base64,...` (126211 bytes, Haaland meme).

## 5. Dead ends
- Manual `direct_post.jwt` JWE crafting: POST variants probed (`vp_token`, `state`,
  `response=foo`, `alg:none` JWT) all 400/422. Required encrypted response to
  ephemeral P-256 key. Abandoned once Wallet Service documented flow found.
- IPv6 to `*.inst10.ctf.fortid.com:443` hangs on TLS hello; `-4`/IPv4 works
  (0.75s, HTTP 200). Initial timeout was network, not app down.
- Trying to chain to FortID Dev CA (`x5chain_root` cert in config) without private
  key: unnecessary — `trust_all` session + confusion is intended path.
- IDA: rejected — pure Python source challenge, no binary.
