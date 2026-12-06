#!/bin/sh
# boro-senpai-1 — recover Kurisu's @channel handle from board posts, fetch her profile.
# Handle found by reading /sg/ posts: "KuriGohanandKamehameha" (Kurisu's embarrassing handle).
BASE="https://w03xj6cjsucj.boroctf.com"
curl -s -m 15 "$BASE/profile/KuriGohanandKamehameha" | grep -oE 'boroCTF\{[^}]*\}' | sort -u
