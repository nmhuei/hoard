#!/bin/sh
set -eu
for q in \
  '"Hacking skill are optional" ringzer0' \
  '"Want to become an APT group" ringzer0' \
  '"challenges/297" ringzer0' \
  '"63-of-data-breaches-involve-weak-default-or-stolen-passwords" ringzer0'
do
  printf '\nQUERY %s\n' "$q"
  gh search code "$q" --limit 20 --json repository,path,url 2>&1 || true
done
