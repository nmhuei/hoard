# Reproducing this solve

`solve.sh` is the minimal, parameterised EAP-TLS auth step (adapted from the winning attempt's
`solve/attempt-codex-02/solve_with_issued_actalis_p12.sh` + `inside_issued_actalis_eap_tls.sh`). It is
**not** self-contained end-to-end because the client certificate is account-specific, mailbox-verified,
and free-but-not-redistributable credential material — you must obtain your own before running it.

## 1. Obtain a free Actalis client-auth certificate

1. Register a disposable mailbox (e.g. `mail.tm`, no signup needed beyond an API call).
2. On `https://www.actalis.com`, add the free **S/MIME MV Certificate** to the cart (product 51 / SKU
   `H09` at solve time — Actalis's cheapest/free mailbox-validated personal certificate tier) and
   complete the `$0` checkout using that mailbox as the contact address.
3. Complete the account registration / profile / terms-acceptance steps to reach the dashboard.
4. Activate the pending certificate request; Actalis emails a mailbox-verification link
   (`.../confirmmcv?...`) to the mailbox — visit it to confirm ownership.
5. Poll the dashboard's `/module/hosactalisservices/rendercertificate` until the certificate shows
   issued, then download:
   `GET https://www.actalis.com/module/hosactalisservices/download?id=<cert_id>&type=p12`
6. The **P12 import password** arrives in a separate "Credential Notification" email to the same
   mailbox (a `Password: <value>` line — distinct from the account login password you chose).

This whole flow is free and does not require CAPTCHA-bypass or any paid product; it is Actalis's
standard email-validated certificate issuance process. A fresh certificate can be obtained the same way
at any time — the specific certificate id (`344289`) issued during this solve is not reusable/shared and
is not included in this writeup.

## 2. Build `eapol_test`

`eapol_test` ships as part of `wpa_supplicant` (not `hostapd`) when built with EAP-TLS support:

```
git clone https://w1.fi/wpa_supplicant.git   # or download a release tarball, e.g. 2.10
cd wpa_supplicant-2.10/wpa_supplicant
cp defconfig .config
printf 'CONFIG_EAPOL_TEST=y\nCONFIG_EAP_TLS=y\nCONFIG_TLS=openssl\n' >> .config
make eapol_test -j"$(nproc)"
```

Run all of this only inside the sandbox (`sandbox/box`), never on the host — it's untrusted upstream C
+ talks to the remote challenge service.

## 3. Run the solve

```
./solve.sh /path/to/actalis_<cert_id>.p12 '<p12 import password>' tearoam.teagod.tech 18120 testing123
```

`fragment_size=500` in the generated `wpa_supplicant` network block is required per the challenge's own
hint ("if it works locally but not remote, your packet may be too large") — the certificate chain does
not fit in one unfragmented EAP-TLS/RADIUS round trip.

## Verification note

The winning attempt's flag was confirmed via the `verify_flag` nonce gate: a fresh re-run of
`solve/attempt-codex-02/verify_reproduce_issued_actalis.sh` with a caller-supplied nonce reproduced the
same flag with the nonce echoed back in the same output (`reproduced=true`, `verified=true`,
`nonce_roundtripped=true`).
