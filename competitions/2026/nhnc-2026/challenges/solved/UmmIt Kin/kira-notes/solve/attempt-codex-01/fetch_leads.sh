#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fetched

fetch() {
  local name="$1"
  local url="$2"
  echo "=== $name $url ==="
  curl -L --max-time 20 -A 'Mozilla/5.0 CTF research' \
    -D "fetched/${name}.headers" \
    -o "fetched/${name}.body" \
    "$url" || true
  wc -c "fetched/${name}.body" 2>/dev/null || true
  sed -n '1,40p' "fetched/${name}.headers" 2>/dev/null || true
  printf '\n'
}

fetch github_repo_html 'https://github.com/UmmItKin/Kira-Notes'
fetch github_repo_api 'https://api.github.com/repos/UmmItKin/Kira-Notes'
fetch github_repo_contents 'https://api.github.com/repos/UmmItKin/Kira-Notes/contents'
fetch retro_root 'http://151.158.224.74:31337/'
fetch retro_guestbook 'http://151.158.224.74:31337/#guestbook'
fetch retro_eyeswap 'http://151.158.224.74:31337/dl/eyeswap.bin'
fetch retro_notebook 'http://151.158.224.74:31337/dl/notebook-crack.tgz'
fetch proton_share 'https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw'

echo "=== flag grep ==="
grep -RaoE 'NHNC\{[^}]*\}' fetched || true
echo "=== interesting grep ==="
grep -RaniE 'flag|NHNC|kira|note|death|download|guest|hidden|secret|password|proton|github|commit|archive|mirror' fetched || true
