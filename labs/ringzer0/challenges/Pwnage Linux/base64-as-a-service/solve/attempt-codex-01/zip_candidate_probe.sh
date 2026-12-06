#!/usr/bin/env bash
set -euo pipefail

zip_path="/work/solve/attempt-codex-01/external_garigouster_CTF/RingZer0 Team/Pwnage Linux/RZTOC-l232.zip"
out_dir="/work/solve/attempt-codex-01/rztoc_l232_try"
mkdir -p "$out_dir"

cat > "$out_dir/candidates.txt" <<'EOF'
FLAG-base64
FLAG-BASE64
FLAG-Base64AsAService
FLAG-Base64_As_A_Service
FLAG-Base64-As-A-Service
FLAG-RZ_B64
FLAG-RZ-B64
FLAG-ringzer0-base64
RZTOC-l232
RZTOC-l232.pdf
Pwn232.pdf
Base64 As A Service
base64-as-a-service
ringzer0
RingZer0
EOF

while IFS= read -r pw; do
  rm -f "$out_dir/RZTOC-l232.tar"
  if 7z x -y "-p$pw" "-o$out_dir" "$zip_path" >/dev/null 2>&1; then
    echo "FOUND_PASSWORD=$pw"
    file "$out_dir/RZTOC-l232.tar"
    exit 0
  fi
done < "$out_dir/candidates.txt"

echo "no candidate password matched"
