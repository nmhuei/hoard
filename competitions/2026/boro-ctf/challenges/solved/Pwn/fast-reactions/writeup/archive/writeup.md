# Fast Reactions · Pwn · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Hum@n1y_im7o5s!ble}`

## Challenge

> Need higher WPM? Try monkeytype.

**Remote:** `nc tnkemaq46125.boroctf.com 56354`

No handout files — remote-only service.

## Recon

Connecting to the service immediately prints a prompt of the form:

```
Please enter 0x<N> characters!
```

where `N` is a random hex value that changes each connection (observed: `0x1f3`, `0x78`, `0x64`, `0x1ab`, `0x11a`). The name "Fast Reactions" and the "monkeytype WPM" hint signal the premise: the server requires you to type a precise number of characters within a deadline that no human typist can meet.

There are no binaries to reverse — the vulnerability is purely a timing/interaction gate.

## Vulnerability / key insight

The service implements a **reaction-time gate**: it demands the user send exactly $N$ characters fast enough (before an internal timeout). A human cannot type hundreds of random characters in milliseconds; a script can do it in a single `send()` call.

Two subtleties are critical:

1. **Parse the exact count from the hex literal.** The count $N$ is randomised per session, so the script must read the banner and parse `0xN` dynamically.

2. **Send exactly $N$ bytes followed by a newline.** The server uses a line-oriented read. Sending $N$ bytes with no trailing `\n` leaves the server's read blocking until the connection closes — no flag is returned. The payload must be `b"A" * N + b"\n"`, not `b"A" * N` alone.

General lesson: "Pwn" challenges sometimes label what are really **scripted-interaction** or **timing** gates — no memory corruption involved. The skill is recognising the protocol (line-oriented vs. raw bytes), parsing the prompt correctly, and responding in one round-trip before any deadline.

## Exploitation

### Step 1 — connect and read the banner

```
$ nc tnkemaq46125.boroctf.com 56354
Please enter 0x1f3 characters!
```

### Step 2 — parse the hex count

Regex `enter (0x[0-9a-fA-F]+) characters` on the received line, then `int(match, 0)` to convert the hex string.

### Step 3 — respond immediately with exactly $N$ bytes + newline

```python
r.send(b"A" * n + b"\n")
```

The server then prints:

```
Nice job! Flag: boroCTF{Hum@n1y_im7o5ble}
```

### Final solve script

```python
#!/usr/bin/env python3
# Fast Reactions - BoroCTF Pwn
# Server prompts "Please enter 0x<N> characters!" with a random N each round.
# You must send a full LINE of exactly N chars (N bytes + newline) fast enough.
# Sending exactly N bytes WITHOUT a newline leaves the line read blocking -> no win.
import re
from pwn import *

context.log_level = "info"
HOST, PORT = "tnkemaq46125.boroctf.com", 56354

r = remote(HOST, PORT)
data = r.recvline(timeout=10)
m = re.search(rb"enter (0x[0-9a-fA-F]+) characters", data)
n = int(m.group(1), 0)
log.info("N = %#x (%d)", n, n)
r.send(b"A" * n + b"\n")          # exactly N chars + newline, sent immediately
resp = r.recvall(timeout=5)
print(resp.decode(errors="replace"))
m = re.search(r"boroCTF\{[^}]*\}", resp.decode(errors="replace"))
if m:
    log.success("FLAG: %s", m.group(0))
```

Self-verified twice across different randomised $N$ values.

## Flag & lesson

```
boroCTF{Hum@n1y_im7o5s!ble}
```

The challenge collapses once you script the interaction: parse the hex count from the banner, respond in one `send()` call before any timeout. The gotcha — the newline requirement for a line-oriented read — is easy to miss and silently causes the server to block with no error, which looks identical to a missed deadline. Always check whether the protocol is line-oriented (needs `\n`) vs. raw-byte when scripting `nc` services.
