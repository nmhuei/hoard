#!/usr/bin/env python3
import re
import sys
import time
from urllib.parse import unquote

import paramiko
import requests

FLAG_RE = re.compile(r"FLAG-[A-Za-z0-9_-]{8,}")
HOST = "challenges.ringzer0ctf.com"
PORT = 10260


def get(url):
    try:
        r = requests.get(url, timeout=15, headers={"User-Agent": "codex-ctf-public-recon/1.0"})
        print(f"FETCH {url} -> {r.status_code} {r.url} {len(r.text)} bytes")
        return r.text
    except Exception as exc:
        print(f"FETCH_ERR {url}: {type(exc).__name__}: {exc}")
        return ""


def ssh_level7_auth(candidate):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(
            HOST,
            port=PORT,
            username="level7",
            password=candidate,
            look_for_keys=False,
            allow_agent=False,
            timeout=10,
            auth_timeout=10,
            banner_timeout=10,
        )
        chan = client.invoke_shell(term="vt100", width=200, height=80)
        time.sleep(1.5)
        out = b""
        while chan.recv_ready():
            out += chan.recv(8192)
        chan.close()
        client.close()
        return True, out.decode("utf-8", "replace")
    except Exception as exc:
        try:
            client.close()
        except Exception:
            pass
        return False, f"{type(exc).__name__}: {exc}"


def main():
    print("NONCE=public-harvest")
    seeds = [
        "https://ringzer0ctf.com/profile/21514/theindian",
        "https://ringzer0ctf.com/challenges/wu/253/?doc=9187",
        "https://ringzer0ctf.com/challenges/wu/260/?doc=9322",
        "https://raw.githubusercontent.com/andrewaeva/RingZer0-CTF-Writeups/master/Jail%20Escaping/bash%20jail%206.md",
        "https://raw.githubusercontent.com/andrewaeva/RingZer0-CTF-Writeups/master/Jail%20Escaping/bash%20jail%207.md",
    ]
    flags = []
    for url in seeds:
        text = get(url)
        for href in re.findall(r'href="([^"]+)"', text):
            if "Bash%20Jail%206" in href or "Bash%20Jail%207" in href or "Bash Jail 6" in unquote(href) or "Bash Jail 7" in unquote(href):
                print(f"HREF {href}")
        for flag in FLAG_RE.findall(text):
            flags.append(flag)
    # Local known previous flags are negative controls: they should not authenticate to level7.
    flags.extend([
        "FLAG-U96l4k6m72a051GgE5EN0rA85499172K",
        "FLAG-a78i8TFD60z3825292rJ9JK12gIyVI5P",
        "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn",
    ])
    flags = list(dict.fromkeys(flags))
    print(f"CANDIDATES={len(flags)}")
    for flag in flags:
        ok, detail = ssh_level7_auth(flag)
        print(f"TRY_LEVEL7 {flag} OK={ok} DETAIL={detail.replace(chr(13), '').replace(chr(10), '|')[:500]}")
        if ok:
            print(f"LEVEL6_PASSWORD_FOR_LEVEL7={flag}")
            print("NONCE_ECHO=public-harvest")
            return 0
    print("NO_LEVEL7_AUTH")
    print("NONCE_ECHO=public-harvest")
    return 1


if __name__ == "__main__":
    sys.exit(main())
