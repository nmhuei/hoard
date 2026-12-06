#!/usr/bin/env python3
# solve.py — Cracking the Vault (BoroCTF 2026)
# Fetches the landing page and extracts the flag from the raw HTML source.
# The flag is embedded in an inline <script> block — no auth required.
import re
import urllib.request

url = "https://qphi2o7slkwc.boroctf.com/"
with urllib.request.urlopen(url) as resp:
    src = resp.read().decode()

match = re.search(r"boroCTF\{[^}]*\}", src)
print(match.group())  # boroCTF{th3_p@th_l3ss_tr@vers3d}
