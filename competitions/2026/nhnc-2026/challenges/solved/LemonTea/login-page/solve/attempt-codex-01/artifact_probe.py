#!/usr/bin/env python3
from urllib.parse import urljoin
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "http://cfddacd1a5e84b70b8b04d12aebd44290.chal2.teagod.tech:8002/"
NAMES = [
    "Login_page", "LoginPage", "login_page", "login-page", "Login", "Web", "App",
    "Challenge", "chal", "server", "Program", "Main", "CTF",
]
SUFFIXES = [
    ".dll", ".pdb", ".deps.json", ".runtimeconfig.json", ".csproj", ".cs",
    ".json", ".xml", ".config",
]
EXTRA = [
    "appsettings.json", "appsettings.Production.json", "appsettings.Development.json",
    "bundleconfig.json", "Properties/launchSettings.json",
    "Views/_ViewImports.cshtml", "Views/_ViewStart.cshtml",
    "Pages/_ViewImports.cshtml", "Pages/_ViewStart.cshtml",
    "wwwroot/css/style.css", "wwwroot/index.html",
]


def get(path):
    url = urljoin(BASE, path)
    req = Request(url, headers={"User-Agent": "codex-ctf-artifact-probe/1.0"})
    try:
        with urlopen(req, timeout=6) as resp:
            return resp.status, dict(resp.headers), resp.read(300_000)
    except HTTPError as e:
        return e.code, dict(e.headers), e.read(100_000)
    except URLError as e:
        return "ERR", {}, str(e).encode()


def main():
    paths = EXTRA + [name + suffix for name in NAMES for suffix in SUFFIXES]
    for path in paths:
        status, headers, body = get(path)
        if status != 404 or len(body):
            ctype = headers.get("Content-Type", "")
            sample = body[:160].decode("utf-8", "replace").replace("\n", "\\n")
            print(f"/{path:38s} status={status} len={len(body):7d} ctype={ctype!r} sample={sample}")


if __name__ == "__main__":
    main()
