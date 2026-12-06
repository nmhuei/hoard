# web — playbook (tool invocations + method)

> `source sandbox/env.sh` first. NEVER touch the platform — only the *challenge's* app/URL. Run untrusted
> server stacks in the sandbox. Self-verify by re-hitting the service. Flag: `SEKAI{...}`.

## Toolchain
- Recon/fuzz: `ffuf`, `feroxbuster` (content discovery), `nuclei` (templated checks), `httpx-pd`
  (`~/go/bin/httpx-pd` — disambiguated from py-httpx), `katana` (crawl).
- Exploit: `requests`/`httpx` scripts in `solve/` (sessions/cookies/CSRF). `sqlmap` (SQLi), `dalfox`
  (XSS), `SSTImap` (SSTI), `jwt_tool` (JWT alg-confusion/`none`/weak-key). `interactsh` for OOB
  (SSRF/blind XXE/RCE callback — Community Burp has no Collaborator).
- Headless browser (XSS-to-bot, client-side): Playwright + chromium.
- **Burp MCP** (operator-loaded, in-Burp extension): proxy/repeater/history when you need it; the GUI is
  the human's. Drive everything else from CLI/Python so it's reproducible.

## Method
1. **Read the source if provided** — routes, auth, DB queries, template rendering, deserialization, file
   handling, the stack (Flask/Express/PHP/Next/…). 2. Identify the vuln class (SQLi/SSTI/SSRF/XSS/auth-JWT/
   deserialization/prototype-pollution/path-traversal/smuggling/upload) → PayloadsAllTheThings
   (`reference/wordlists/PayloadsAllTheThings`). 3. Build a reproducible exploit script. 4. Chain to
   RCE/file-read/cookie-exfil → flag. Public payload hosting → ask operator for a tunnel.
