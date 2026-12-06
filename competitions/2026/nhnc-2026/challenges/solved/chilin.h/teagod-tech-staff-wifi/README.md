# TEAGod Tech Staff WiFi  ·  chilin.h · 500 pts

## Challenge

After compromising TEARoam, we began to doubt the company’s security mechanisms.

After performing reconnaissance on their infrastructure, we discovered that, in addition to the original TEARoam service, one of their machines also seems to have accidentally exposed a server used for employees’ internal Wi-Fi authentication. Can you try logging in to this authentication server?

udp://tearoam.teagod.tech:18120

Flag format: `NHNC{...}`

Chal by chilin.h

* You DO NOT need to brute-force any usernames or passwords.
* This challenge is completely independent of TEARoam; you can solve it even if you have not completed TEARoam.
* You do not need to spend any money on this challenge; everything required for the challenge can be obtained for free.
* If you solved it locally but cannot solve it on the remote server, your packet may be too large.

## Handout

- `teagod-staff-wifi.tar.gz`

## Analysis

- Handout is a FreeRADIUS 3.2.10 deployment. It exposes public IPv4 clients with shared secret `testing123`, requires `Message-Authenticator`, enables EAP TLS/TTLS/PEAP, and injects `Reply-Message := "NHNC{TESTFLAG}"` after successful EAP auth in the default site.
- Remote behavior matches the config: PAP rejects; EAP identity returns MSCHAPv2 by default; EAP NAK can negotiate TLS/TTLS/PEAP.
- The likely intended path is EAP-TLS with a certificate chaining to `Actalis Authentication Root CA`, because `ca.pem` is that public Actalis auth root and no client CN policy is configured. Actalis S/MIME certificates include clientAuth EKU and are available for free, but issuance requires email verification/reCAPTCHA.
- An expired public Actalis S/MIME example cert/key chains to the correct Actalis Authentication Root and reaches the remote EAP-TLS client-certificate verification step before Access-Reject. This confirms the missing ingredient is an unexpired Actalis client-auth certificate, not a different RADIUS credential.
- The remote packet-size warning can be handled with `eapol_test` `fragment_size`: `fragment_size=1000` kept max Access-Request near 1157 bytes and `fragment_size=500` near 654 bytes in the expired-cert test. Both still rejected due to certificate validity, not packet size.
- Solved by completing the official free Actalis `S/MIME MV Certificate` order/activation flow, downloading the issued P12, extracting a current `SSL client : Yes` certificate chaining to the challenge `Actalis Authentication Root CA`, and using it for EAP-TLS; the remote returned `Access-Accept` with the flag in `Reply-Message`.

## Dead ends

- Bundled `radius.teagod.tech` `server.key`/`server.pem` does not authenticate as a client: the cert chains to `Actalis TLS Server RSA Root CA 2025`, not the configured `Actalis Authentication Root CA`, and has only serverAuth EKU. Remote rejects after client certificate exchange.
- FreeRADIUS upstream defaults at the pinned commit contain no usable default users; TTLS/PAP and PEAP/MSCHAPv2 probes with config-derived values (`testing123`, `whatever`, `testing`, `radius.teagod.tech`, empty) all rejected.
- CT logs only show the current `radius.teagod.tech` cert; broader `teagod.tech` wildcard certs are serverAuth-only and do not match the bundled private key.
- Direct Actalis free-mail automation with disposable mailboxes did not yield a verification email. Correct endpoint is `doSendEmail`, but the response still returns Actalis/reCAPTCHA content and no mail; no CAPTCHA bypass was attempted.
- GitHub/public-code search found only expired Actalis client-auth keypairs or cert-only examples; no usable non-expired keypair was located.
- Broader searches for `Actalis Authentication Root CA`, `03358520967`, `actalis-autclig3`, and generic Actalis Client Authentication private-key/P12 material also found only CA bundles, docs, or the already-tested expired examples.
- Realm/proxy probing did not reveal a bypass: `example.com`/`NULL`/`LOCAL` identities reject or return to normal local EAP handling.
- `Status-Server` returns bare Access-Accept but no `Reply-Message`; accounting requests time out on the exposed auth port.
- EAP-TLS without a client cert fails before auth (`Private key not configured`). Outer EAP-GTC negotiates but rejects with tested config-derived values.
- FreeRADIUS 3.2.10 source/config audit found no remotely settable control-attribute bypass: `configurable_client_cert` is not enabled, and `EAP-TLS-Require-Client-Cert` is an internal attribute, not a usable on-wire RADIUS attribute.
- EAP-TLS resumption/ticket probing with the expired but correctly-rooted Actalis client cert produced only full handshakes ending in `Access-Reject`; no EAP session key/id was available to resume.
- Less-common EAP method negotiation (`MD5`, `OTP`, `PWD`, `IKEV2`, `FAST`; local client lacked `PSK`/`TEAP`) did not expose another auth path; NAKs away from MSCHAPv2 returned `Access-Reject`.
- Bounded malformed EAP-TLS fragment probes (ACK-only, huge/short claimed lengths, reserved flags, zero-length start) returned either another TLS challenge or bare `Access-Reject`, with no flag-bearing `Reply-Message`.
- Local artifact keypair audit found no usable non-expired Actalis client-auth keypair. The only matching Actalis clientAuth keypair is the expired public Sid example; current matching keys are serverAuth-only or forged/untrusted.
