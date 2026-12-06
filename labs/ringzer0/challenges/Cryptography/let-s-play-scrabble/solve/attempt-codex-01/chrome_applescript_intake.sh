#!/usr/bin/env bash
set -euo pipefail

OUT_DIR="$(cd "$(dirname "$0")" && pwd)/chrome_applescript"
mkdir -p "$OUT_DIR"

URL="https://ringzer0ctf.com/challenges/300"

osascript >"$OUT_DIR/page_extract.txt" <<'APPLESCRIPT'
set targetUrl to "https://ringzer0ctf.com/challenges/300"
tell application "Google Chrome"
  activate
  if (count of windows) = 0 then make new window
  set URL of active tab of front window to targetUrl
end tell
delay 5
tell application "Google Chrome"
  set pageUrl to URL of active tab of front window
  set pageTitle to title of active tab of front window
  try
    set pageText to execute active tab of front window javascript "document.body ? document.body.innerText : ''"
    set pageLinks to execute active tab of front window javascript "Array.from(document.querySelectorAll('a')).map(a => (a.innerText || '').trim() + ' -> ' + a.href).join('\n')"
    set pageForms to execute active tab of front window javascript "Array.from(document.querySelectorAll('form')).map(f => 'FORM action=' + f.action + ' method=' + f.method + ' text=' + f.innerText).join('\n---\n')"
  on error errText
    set pageText to "JS_ERROR: " & errText
    set pageLinks to ""
    set pageForms to ""
  end try
end tell
return "URL: " & pageUrl & linefeed & "TITLE: " & pageTitle & linefeed & "TEXT:" & linefeed & pageText & linefeed & "LINKS:" & linefeed & pageLinks & linefeed & "FORMS:" & linefeed & pageForms
APPLESCRIPT

printf 'saved %s\n' "$OUT_DIR/page_extract.txt"
sed -n '1,220p' "$OUT_DIR/page_extract.txt"
