#!/bin/sh
set -eu
url='https://www.itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords'
out="$(dirname "$0")/article.curl.html"
curl -sSL --compressed \
  -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' \
  -H 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8' \
  -H 'Accept-Language: en-US,en;q=0.9' \
  "$url" -o "$out"
printf 'saved=%s bytes=%s\n' "$out" "$(wc -c < "$out")"
grep -Eio '((flag|ringzer0|ctf|default|password|credential|username|admin|login|stolen|weak)[^<]{0,160})' "$out" | head -120
