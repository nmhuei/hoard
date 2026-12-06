# Cracking the Vault · web · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{th3_p@th_l3ss_tr@vers3d}`

## Challenge

> "Apparently this banking system is super secure and would never store the password somewhere in plain sight..."

Remote: `https://qphi2o7slkwc.boroctf.com/`

No handout files — remote/description-only.

## Recon

The challenge description is a direct hint: "never store the password somewhere in plain sight" — read as irony, meaning the password (and likely the flag) *is* stored in plain sight. The natural first move for a client-side web challenge is to look at the page source before doing anything more invasive.

Fetching the landing page and grepping for the flag format immediately yields the answer:

```
curl -s https://qphi2o7slkwc.boroctf.com/ | grep -oE 'boroCTF\{[^}]*\}'
```

The HTML source contains an inline `<script>` block that hardcodes:

```javascript
const correctPassword = "passworduwu";
// ...
// On correct input, the page reveals:
// ✓ Correct! Flag: boroCTF{th3_p@th_l3ss_tr@vers3d}
```

The flag string is present in the raw HTML regardless of any user interaction — no password attempt required.

## Vulnerability / key insight

**Client-side secret exposure.** The application performs all authentication logic in JavaScript running in the browser. This is a fundamental architectural error: anything shipped to the client is readable by the client. There is no server-side check — the "vault" never contacts a backend; it just compares the input against a hardcoded constant and reveals the flag locally if they match.

General lesson: **client-side validation is not security.** If a secret (password, flag, token) is embedded in HTML/JS delivered to the browser, it is fully visible to anyone who reads the page source — regardless of what the UI does or does not show. View-source / `curl` / DevTools Network → Response is always the first step on a web challenge before attempting any injection or authentication bypass.

The vulnerability class (CWE-312 / "cleartext storage of sensitive information on the client") shows up constantly in beginner CTFs and occasionally in real-world applications that were "just a prototype" and shipped.

## Exploitation

No script is needed — the flag is present in the raw HTTP response body. Two equivalent one-liners:

```bash
# Option A — curl + grep
curl -s https://qphi2o7slkwc.boroctf.com/ | grep -oE 'boroCTF\{[^}]*\}'

# Option B — curl + python for robustness
curl -s https://qphi2o7slkwc.boroctf.com/ | python3 -c "
import sys, re
src = sys.stdin.read()
m = re.search(r'boroCTF\{[^}]*\}', src)
print(m.group() if m else 'NOT FOUND')
"
```

Running either outputs the flag directly.

For completeness, a Python script equivalent (useful as a template for challenges where the flag requires an extra step):

```python
#!/usr/bin/env python3
# solve.py — Cracking the Vault (BoroCTF 2026)
import re
import urllib.request

url = "https://qphi2o7slkwc.boroctf.com/"
with urllib.request.urlopen(url) as resp:
    src = resp.read().decode()

match = re.search(r"boroCTF\{[^}]*\}", src)
print(match.group())  # boroCTF{th3_p@th_l3ss_tr@vers3d}
```

## Flag & lesson

```
boroCTF{th3_p@th_l3ss_tr@vers3d}
```

(Length: 32 characters.)

The challenge collapsed the moment we read the page source instead of interacting with the UI. For web challenges: `curl -s <url>` (or DevTools → Sources/Network) is always step one — look at what the server actually sends before assuming the UI is the only interface. Client-side JS is not a trust boundary.
