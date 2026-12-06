#!/usr/bin/env bash
set -euo pipefail

_x() { printf '%b' "$1"; }
_g="$("FLAG")"
_o="$("/flag.txt")"
_v="${!_g:-$("local-test-flag")}"
unset "$_g"
printf '%s\n' "$_v" > "$_o"
chown root:root "$_o"
chmod 0400 "$_o"

_e() {
  local _n="$1"
  local _d="$2"
  printf '%s' "${!_n:-$_d}"
}

_m=0
for _f in \
  "$(_e DB_PATH "$("/app/data/whcms.sqlite")")" \
  "$(_e PUBLIC_KEY_PATH "$("/app/config/uov_public.bin")")" \
  "$(_e PRIVATE_KEY_PATH "$("/run/whcms/uov_private.json")")" \
  "$(_e SIGNER_SECRET_PATH "$("/run/whcms/signer_secret")")" \
  "$(_e LOG_DIR "$("/app/logs")")/$("uov-selftest.log")"; do
  if [ ! -f "$_f" ]; then
    _m=1
    break
  fi
done

if [ "$_m" -ne 0 ]; then
  gosu whcms "$("/app/bin/whcms-init")"
fi

_p=()
gosu whcms "$("/app/bin/whcms-signer")" &
_p+=("$!")
gosu whcms "$("/app/bin/whcms-web")" &
_p+=("$!")
gosu whcms "$("/app/bin/whws")" &
_p+=("$!")

_t() {
  kill "${_p[@]}" 2>/dev/null || true
}
trap _t INT TERM

while :; do
  for _q in "${_p[@]}"; do
    if ! kill -0 "$_q" 2>/dev/null; then
      _t
      wait || true
      exit 1
    fi
  done
  sleep 1
done
