#!/usr/bin/env bash
set -euo pipefail
needle='5925aa85f2884be6e84cda12342d4d2b'
out='/Users/jeromequeck/CTF/competitions/ringzer0/challenges/Pwnage Linux/remote-auth/solve/attempt-codex-01/local_cache_md5_search.out'
: > "$out"
{
  echo "== filename search under user cache/download areas =="
  find /Users/jeromequeck/Downloads /Users/jeromequeck/Library/Caches /Users/jeromequeck/Library/Application\ Support/Google/Chrome \
    -maxdepth 8 -type f -iname "*${needle}*" -print 2>/dev/null || true
  echo "== exact string search in cache metadata/text-like files =="
  rg -n --hidden --no-ignore -S "$needle|Remote Auth|Rao password|CRISCO Shell" \
    /Users/jeromequeck/Library/Caches /Users/jeromequeck/Library/Application\ Support/Google/Chrome/Default/Cache \
    /Users/jeromequeck/Library/Application\ Support/Google/Chrome/Default/Code\ Cache \
    /Users/jeromequeck/Library/Application\ Support/Google/Chrome/Default/Service\ Worker/CacheStorage \
    2>/dev/null || true
} | tee "$out"
