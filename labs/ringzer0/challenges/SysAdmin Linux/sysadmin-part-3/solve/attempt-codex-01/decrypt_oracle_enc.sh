#!/usr/bin/env bash
set -euo pipefail
enc_b64='VTJGc2RHVmtYMS90UlJtUjZBdjBMYkljS2M3aXhqejZiNHZ3a0xwRUJxWXduTHRiRkhrYnNsUFVPNlJaWWZ1cwoxNWVvbzZjSmlLZmlMU0Q2S1BIaXlRPT0K'
work=${TMPDIR:-/tmp}/oracle_enc_$$
mkdir -p "$work"
printf '%s' "$enc_b64" | openssl base64 -d -A > "$work/outer.b64"
openssl base64 -d -A -in "$work/outer.b64" -out "$work/blob"

cat > "$work/words" <<'WORDS'
oracle
Oracle
The Oracle
1800-133-7133
1337133
Persephone
persephone
345-555-1244
trinity
Trinity
cypher
Cypher
neo
Neo
architect
Architect
FLAG-d325e738fa7d87d4f5607c302b37db20
Flag-d325e738fa7d87d4f5607c302b37db20
Flag-7e0cfcf090a2fe53c97ea3edd3883d0d
WORDS

while IFS= read -r pass; do
  for cipher in aes-256-cbc aes-128-cbc des3 des-ede3-cbc bf-cbc; do
    for md in md5 sha256; do
      out=$(openssl enc -d "-$cipher" -md "$md" -salt -in "$work/blob" -pass "pass:$pass" 2>/dev/null || true)
      if printf '%s' "$out" | grep -Eq 'Flag-|FLAG-|[[:print:]]{20,}'; then
        printf 'HIT cipher=%s md=%s pass=%s :: %s\n' "$cipher" "$md" "$pass" "$out"
      fi
    done
  done
done < "$work/words"
