#!/usr/bin/env bash
# TEAGod Tech Staff WiFi (chilin.h, NHNC 2026) — EAP-TLS solve.
#
# Prerequisite: an ISSUED Actalis client-auth P12 + its import password (see NOTE.md
# for how to obtain one for free — it is NOT bundled here, it is account-specific).
#
# Usage:
#   ./solve.sh <path-to-issued.p12> <p12-import-password> [host] [port] [secret]
#
# Requires:
#   - openssl (cert extraction / verification)
#   - eapol_test (from wpa_supplicant, built with TLS support — see NOTE.md)
#
# Run this ONLY inside an isolated sandbox against the challenge's own remote service.

set -euo pipefail

p12="${1:?usage: solve.sh <issued.p12> <p12-password> [host] [port] [secret]}"
p12_pass="${2:?p12 import password required}"
host="${3:-tearoam.teagod.tech}"
port="${4:-18120}"
secret="${5:-testing123}"

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

echo "[*] Extracting client cert/key from $p12" >&2
extract() {
  if ! openssl pkcs12 "$@" 2>"$work/pkcs12.err"; then
    openssl pkcs12 -legacy "$@"
  fi
}
extract -in "$p12" -clcerts -nokeys -out "$work/client.crt" -passin "pass:$p12_pass"
extract -in "$p12" -nocerts -nodes -out "$work/client.key" -passin "pass:$p12_pass"
extract -in "$p12" -cacerts -nokeys -out "$work/chain.crt" -passin "pass:$p12_pass" || true
cat "$work/client.crt" "$work/chain.crt" > "$work/client-chain.pem" 2>/dev/null || cp "$work/client.crt" "$work/client-chain.pem"

echo "[*] Certificate purpose:" >&2
openssl x509 -in "$work/client.crt" -noout -purpose | grep -i "SSL client" >&2 || true

identity="$(openssl x509 -in "$work/client.crt" -noout -email 2>/dev/null | head -1)"
identity="${identity:-ctf@example.invalid}"

cat > "$work/eap-tls.conf" <<EOF
network={
    key_mgmt=WPA-EAP
    eap=TLS
    identity="$identity"
    client_cert="$work/client-chain.pem"
    private_key="$work/client.key"
    fragment_size=500
}
EOF

echo "[*] Running EAP-TLS against $host:$port (fragment_size=500 per the 'packet too large' hint)" >&2
eapol_test -c "$work/eap-tls.conf" -a "$host" -p "$port" -s "$secret" -r 1 -t 30 \
  | tee "$work/eapol_test.log" \
  | grep -E "SUCCESS|FAILURE|Access-Accept|Access-Reject|Reply-Message" >&2 || true

echo "[*] Flag (if any):" >&2
grep -aoE 'NHNC\{[^}]+\}' "$work/eapol_test.log" || { echo "no flag found in transcript" >&2; exit 1; }
