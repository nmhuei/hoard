# TEAGod Tech Staff WiFi — chilin.h (500 pts)

**Flag:** `NHNC{Huh...HoW_did_U_10g_iN?_https://zeroday.hitcon.org/vulnerability/ZD-2025-00549}`

## Challenge

> After compromising TEARoam, we began to doubt the company's security mechanisms.
>
> After performing reconnaissance on their infrastructure, we discovered that, in addition to the
> original TEARoam service, one of their machines also seems to have accidentally exposed a server
> used for employees' internal Wi-Fi authentication. Can you try logging in to this authentication
> server?
>
> `udp://tearoam.teagod.tech:18120`

Hints from the organiser:
- No brute force of usernames/passwords is needed.
- Independent of the separate "TEARoam" challenge.
- Everything required is obtainable for free — no money needed.
- "If it works locally but not on remote, your packet may be too large."

Handout: `teagod-staff-wifi.tar.gz` — the FreeRADIUS deployment (Dockerfile + config) for the exposed
service.

## Recon

Unpacking the handout gives a small `docker-compose.yml` + `freeradius/` tree:

```
teagod-staff-wifi/
├── docker-compose.yml
└── freeradius/
    ├── Dockerfile
    ├── clients.conf
    ├── radiusd.conf
    ├── docker-entrypoint.sh
    ├── cert/
    │   ├── ca.pem        (Actalis Authentication Root CA, 2011-2030)
    │   ├── server.pem
    │   └── server.key
    └── mods-enabled/
        └── eap
```

Reading the `Dockerfile` pins the exact upstream build:

```dockerfile
ARG FREERADIUS_VERSION=3.2.10
ARG FREERADIUS_COMMIT=9071ea041b9172e52eabbba91619afaf3a238795
...
COPY cert/ /tmp/challenge-cert/
...
    && cp /tmp/challenge-cert/ca.pem /etc/freeradius/certs/ca.pem \
    && rm -rf /tmp/challenge-cert \
    && awk '... /^[[:space:]]*remove_reply_message_if_eap[[:space:]]*$/ ...
             print "\tupdate reply {"; print "\t\tReply-Message := \"NHNC{TESTFLAG}\""; print "\t}"
       ...' /etc/freeradius/sites-enabled/default > /tmp/default
```

Key recon facts:

- `clients.conf`: any IPv4 source is a valid RADIUS client (`client public_ipv4 { ipaddr = 0.0.0.0/0
  secret = testing123 }`), with `require_message_authenticator` in force. This is *client* auth (the
  NAS→RADIUS shared secret), not user auth — it's intentionally open so anyone can talk to the server.
- `mods-enabled/eap`: `default_eap_type = mschapv2`, but `TLS`, `TTLS`, and `PEAP` are all compiled/enabled.
  The `tls-common` block sets `ca_file = ${cadir}/ca.pem` (the shipped Actalis root) and does **not**
  set `configurable_client_cert = yes`, so `EAP-TLS-Require-Client-Cert` (dictionary attribute 1019)
  cannot be turned off remotely — a client certificate is mandatory for EAP-TLS.
- The `Dockerfile`'s `awk` patch inserts `Reply-Message := "NHNC{...}"` into the **default (non-EAP)
  `post-auth` section**, right after `remove_reply_message_if_eap`. That unblock policy strips
  `Reply-Message` from *EAP* accepts but the flag line is inserted *after* it runs — meaning the flag
  only appears on the final, plain `Access-Accept` that RADIUS sends once the EAP conversation
  concludes successfully (not on an intermediate EAP-Challenge).
- `ca.pem` decodes to the real public **Actalis Authentication Root CA** (`O=Actalis S.p.A./03358520967`,
  valid 2011–2030) — a live, publicly trusted commercial CA, not a challenge-generated one.

Put together: this is a FreeRADIUS box that will accept **EAP-TLS** and hands the flag to whoever
completes a full EAP-TLS handshake with a client certificate the server's trust store (`ca.pem`)
accepts.

## Vulnerability / key insight

**The server trusts a public commercial CA as the root of trust for *client* authentication.**

EAP-TLS in "PKI mode" is designed so each side proves identity with a certificate chained to a CA the
*other* side trusts. In an enterprise deployment, the RADIUS server's `ca_file`/`ca_path` should point
at the organisation's **private** internal CA (or an intermediate the org itself issues from), so that
only certificates the org deliberately issued to its own devices/staff can authenticate. Here, the
`ca_file` is the **Actalis Authentication Root CA** — a root that Actalis (a real, ETSI-qualified,
publicly trusted CA) uses to issue certificates to the *general public*, including free low-assurance
`S/MIME` (email) certificates that carry `clientAuth`/`SSL client: Yes` in their EKU.

This is exactly the trust-boundary confusion described in HITCON's zeroday
[ZD-2025-00549](https://zeroday.hitcon.org/vulnerability/ZD-2025-00549) (referenced directly in the
flag): if a RADIUS/EAP-TLS deployment's trust anchor is a *public* CA rather than a private
organisational one, **anyone who can obtain any certificate from that public CA** — regardless of
identity, employer, or intent — presents a certificate that chains to the configured trust anchor and
is treated as a legitimate "staff" credential. There is no CN/SAN/policy-OID pinning in the shown
config to narrow this down to "certificates issued to `@teagod.tech`" or similar — any leaf under
`Actalis Authentication Root CA` with `clientAuth` works.

The general lesson: **"requires a client certificate" is not the same as "requires *our* client
certificate."** The security of certificate-based auth lives entirely in *which CA(s) are trusted*,
not merely in "is TLS mutual auth enabled." Audit `ca_file`/`ca_path`/trust-store configuration for any
mTLS/EAP-TLS/client-cert deployment and confirm it's scoped to an org-controlled issuer — a public CA
(any public CA, even the biggest browser-trusted ones) is never an appropriate trust anchor for
"is this one of *our* employees/devices".

Corollary from the "packet too large" hint: a full EAP-TLS handshake carrying a CA-issued cert chain
(leaf + any intermediates) does not fit in one RADIUS/EAP-TLS fragment at default MTU assumptions;
some client stacks (or intervening network paths to the remote judge) drop/mis-handle oversized
UDP fragments. The fix is entirely on the *client* side — negotiate a smaller EAP-TLS fragment size
(`fragment_size` in `wpa_supplicant`/`eapol_test`) so the handshake is chunked into RADIUS-sized EAP
fragments; it is not a server-side flaw.

## Exploitation

### 1. Confirm the server wants EAP-TLS with a client cert

A `wpa_supplicant`/`hostapd` `eapol_test` build (any recent `eapol_test`, e.g. from
`wpa_supplicant-2.10`, compiled with TLS support) against `tearoam.teagod.tech:18120` /
`testing123` shows:

- PAP and default MSCHAPv2 negotiate but always end in `Access-Reject` (no valid users are configured
  — expected, since "no brute force" is a stated hint).
- Forcing `eap=TLS` without a client cert fails locally (`Private key not configured`) — a client cert
  is mandatory.
- The bundled `server.pem`/`server.key` chain to a *different* Actalis root
  (`Actalis TLS Server RSA Root CA 2025`, serverAuth-only) — not usable as a client credential.

This confirms the only path forward is: obtain a certificate that (a) chains to the exact
`Actalis Authentication Root CA` shipped as `ca.pem`, and (b) carries a `clientAuth` EKU.

### 2. Get a free Actalis client-auth certificate

Actalis sells (and gives away, for the lowest assurance tier) `S/MIME MV Certificate`s — free,
email-validated personal certificates that include `clientAuth`/`SSL client: Yes` in their EKU and
chain to the same public `Actalis Authentication Root CA`. The whole issuance flow can be completed
without paying anything and without owning a real domain:

1. Register a disposable mailbox (e.g. via `mail.tm`).
2. On `www.actalis.com`, add the free **S/MIME MV Certificate** SKU (product 51 / SKU `H09`) to the cart
   and complete the order/checkout with that mailbox as the contact address (`$0` order, MV = Mailbox
   Validation only).
3. Complete account registration / profile / "accept terms" steps to reach the customer dashboard.
4. Activate the pending certificate request (`.../hosactalisservices/…activate…`) — this triggers a
   mailbox-verification email (`confirmmcv` link) to the `mail.tm` inbox.
5. Poll the `mail.tm` mailbox, extract the `confirmmcv` verification link, and visit it to confirm
   mailbox ownership — Actalis then issues the certificate.
6. Poll `/module/hosactalisservices/rendercertificate` on the dashboard until the certificate (id
   `344289` in this solve) shows issued, then download the P12 bundle:
   `GET /module/hosactalisservices/download?id=<cert_id>&type=p12`.
7. The P12 **import password** arrives separately, in an Actalis "Credential Notification" email to the
   same mailbox (grep for a `Password: <value>` line, distinct from the account password you chose
   during registration).

Verifying the issued leaf locally:

```
openssl pkcs12 -in actalis_344289.p12 -clcerts -nokeys -out client.crt -passin pass:<P12 password>
openssl x509 -in client.crt -noout -purpose         # confirms "SSL client : Yes"
openssl verify -purpose sslclient -CAfile ca.pem -untrusted chain.crt client.crt   # verifies OK
```

`ca.pem` here is the exact file from the challenge handout (`freeradius/cert/ca.pem`) — the leaf
verifies against it, confirming this is precisely the credential the server's `tls-common` block will
accept.

### 3. Authenticate over EAP-TLS with fragmentation

Build/obtain an `eapol_test` binary (from `wpa_supplicant` with TLS enabled) and run EAP-TLS with a
small `fragment_size` (per the "packet too large" hint):

```ini
network={
    key_mgmt=WPA-EAP
    eap=TLS
    identity="<the mail.tm address used for the Actalis account>"
    client_cert="client-chain.pem"      # leaf + any Actalis intermediate
    private_key="client.key"
    fragment_size=500
    phase1="tls_disable_tlsv1_0=1 tls_disable_tlsv1_1=1 tls_disable_tlsv1_3=1"
}
```

```
eapol_test -c eap-tls.conf -a tearoam.teagod.tech -p 18120 -s testing123 -r 1 -t 30
```

With `fragment_size=500` the EAP-TLS handshake is chunked small enough that every fragment round-trips
cleanly to the remote judge; the server verifies the client certificate against `ca.pem`, the TLS
handshake completes, and FreeRADIUS finishes the request in the default `post-auth` section — emitting
the injected `Reply-Message` on the final, non-EAP-stripped `Access-Accept`.

Final `solve.py`/script (curated, see `writeup/submission/solve/solve.sh`) is the P12-extraction +
`eapol_test` invocation above, parameterised over the account-specific P12 path/password/nonce. It ends
by grepping the `eapol_test` transcript for `Access-Accept`/`Reply-Message` and the `NHNC{...}` flag
pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
# see writeup/submission/solve/solve.sh for the full, parameterised script
p12="$1"; p12_pass="$2"; host="${3:-tearoam.teagod.tech}"; port="${4:-18120}"
openssl pkcs12 -in "$p12" -clcerts -nokeys -out client.crt -passin "pass:$p12_pass"
openssl pkcs12 -in "$p12" -nocerts -nodes -out client.key -passin "pass:$p12_pass"
openssl pkcs12 -in "$p12" -cacerts -nokeys -out chain.crt -passin "pass:$p12_pass" || true
cat client.crt chain.crt > client-chain.pem
cat > eap-tls.conf <<EOF
network={
    key_mgmt=WPA-EAP
    eap=TLS
    identity="ctf@example.invalid"
    client_cert="client-chain.pem"
    private_key="client.key"
    fragment_size=500
}
EOF
eapol_test -c eap-tls.conf -a "$host" -p "$port" -s testing123 -r 1 -t 30 | \
  grep -aoE 'NHNC\{[^}]+\}'
```

## Flag + lesson

`NHNC{Huh...HoW_did_U_10g_iN?_https://zeroday.hitcon.org/vulnerability/ZD-2025-00549}`

It worked because the RADIUS server's EAP-TLS trust anchor was a **publicly issuable** commercial CA
(Actalis) rather than an organisation-private one — so a certificate any member of the public can
obtain for free (a low-assurance S/MIME certificate) satisfies "present a client certificate this
server trusts." The lesson generalises well beyond RADIUS: whenever you see mutual-TLS / client-cert
auth ("only people with a certificate can log in"), the *actual* access-control boundary is "who can
obtain a certificate from the configured trust anchor(s)" — always check that the CA is scoped to the
organisation, not a public root. The secondary lesson is protocol-level: EAP-TLS carries a full X.509
chain inside RADIUS's small UDP-based EAP fragments, so real client tooling must tune
`fragment_size` down when the certificate chain (or intervening path MTU) is larger than the default
assumes.
