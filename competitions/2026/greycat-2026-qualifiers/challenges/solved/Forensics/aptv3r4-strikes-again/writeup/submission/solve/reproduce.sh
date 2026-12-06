#!/usr/bin/env bash
# Re-derive the flag from the saved artifacts (run inside ctftools or any box with openssl).
# Offline: uses solve/flag.enc (carved from live mem_dump) + solve/smb_objects keyfile.
set -e
cd "$(dirname "$0")"
KEYFILE="smb_objects/%5ckeyfile.txt"
echo "keyfile: $(tr -d '\n' < "$KEYFILE")"
echo -n "flag:    "
openssl enc -d -aes-256-cbc -pbkdf2 -pass file:"$KEYFILE" -in flag.enc
