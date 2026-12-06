#!/usr/bin/env bash
# Say My Name — OSINT. No exploit code; the "solve" is reading the mascot name
# off the official GreyCTF 2026 promo video on the NUS Greyhats Telegram channel.
# Static logo assets (SVG/PNG) only carried generic Inkscape metadata, so the
# name had to come from the promotional media the prompt points at.
set -euo pipefail

# 1. Pull the Telegram post's public embed page; it contains the promo MP4 URL.
curl -Ls 'https://t.me/nusgreyhats/415?embed=1&mode=tme' -o telegram_415_embed.html
#   (extract the .mp4 URL from telegram_415_embed.html, then download it)
#   curl -Ls '<mp4-url-from-embed>' -o telegram_415_1.mp4

# 2. Extract one frame per second; the final title card shows the mascot + name.
mkdir -p frames
ffmpeg -i telegram_415_1.mp4 -vf fps=1,scale=1280:-1 frames/frame_%03d.png

# 3. Frames 29-31 show "Stand Ready For My Arrival" and the name BIBBLE
#    under the mascot logo. Prompt says lowercase ->  grey{bibble}
echo 'grey{bibble}'
