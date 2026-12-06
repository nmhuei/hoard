#!/usr/bin/env python3
import json
import subprocess
import textwrap
import time

ROUTES = [
    "https://ringzer0ctf.com/challenges/420",
    "https://ringzer0ctf.com/challenges/420/",
    "https://ringzer0ctf.com/challenges/wu/420",
    "https://ringzer0ctf.com/challenges/writeup/420",
    "https://ringzer0ctf.com/challenges/420/writeup",
    "https://ringzer0ctf.com/writeups/420",
    "https://ringzer0ctf.com/challenges/420/solution",
]


def osa(script: str) -> str:
    p = subprocess.run(
        ["osascript", "-e", script],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=20,
    )
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip() or f"osascript exited {p.returncode}")
    return p.stdout


def js_string(s: str) -> str:
    return json.dumps(s)


def navigate(url: str) -> None:
    script = textwrap.dedent(
        f"""
        tell application "Google Chrome"
          if not (exists window 1) then make new window
          set URL of active tab of window 1 to {js_string(url)}
        end tell
        """
    )
    osa(script)


def snapshot() -> dict:
    js = r"""
    JSON.stringify({
      url: location.href,
      title: document.title,
      text: document.body ? document.body.innerText.slice(0, 4000) : "",
      links: Array.from(document.links).slice(0, 80).map(a => [a.innerText.trim().slice(0, 120), a.href])
    })
    """
    script = textwrap.dedent(
        f"""
        tell application "Google Chrome"
          execute active tab of window 1 javascript {js_string(js)}
        end tell
        """
    )
    raw = osa(script).strip()
    return json.loads(raw)


def main() -> None:
    for route in ROUTES:
        print(f"=== ROUTE {route}")
        try:
            navigate(route)
            time.sleep(4)
            snap = snapshot()
            print("URL:", snap.get("url"))
            print("TITLE:", snap.get("title"))
            text = snap.get("text", "")
            print("TEXT:")
            print(text[:2200])
            print("LINKS:")
            for label, href in snap.get("links", []):
                if "write" in label.lower() or "write" in href.lower() or "challenge" in href.lower():
                    print(f"- {label!r} -> {href}")
        except Exception as exc:
            print("ERROR:", repr(exc))


if __name__ == "__main__":
    main()
