#!/usr/bin/env python3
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
]


def osa(script: str, timeout: int = 20) -> str:
    p = subprocess.run(
        ["osascript", "-e", script],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip() or f"osascript exited {p.returncode}")
    return p.stdout.strip()


def chrome_url(url: str) -> None:
    quoted = url.replace('"', '\\"')
    osa(
        textwrap.dedent(
            f"""
            tell application "Google Chrome"
              if not (exists window 1) then make new window
              set URL of active tab of window 1 to "{quoted}"
            end tell
            """
        )
    )


def browser_title_url() -> str:
    return osa(
        textwrap.dedent(
            """
            tell application "Google Chrome"
              set u to URL of active tab of window 1
              set t to title of active tab of window 1
              return t & "\n" & u
            end tell
            """
        )
    )


def visible_text() -> str:
    # Accessibility-only text extraction. This is intentionally coarse; it avoids Chrome JS/cookie APIs.
    return osa(
        textwrap.dedent(
            """
            tell application "System Events"
              tell process "Google Chrome"
                set outText to ""
                repeat with w in windows
                  try
                    set outText to outText & (value of w as text) & "\n"
                  end try
                  try
                    set outText to outText & (description of w as text) & "\n"
                  end try
                  try
                    set elems to entire contents of w
                    repeat with e in elems
                      try
                        set n to name of e
                        if n is not missing value and n is not "" then set outText to outText & n & "\n"
                      end try
                      try
                        set v to value of e
                        if v is not missing value and v is not "" then set outText to outText & v & "\n"
                      end try
                      if (length of outText) > 8000 then exit repeat
                    end repeat
                  end try
                end repeat
                return outText
              end tell
            end tell
            """
        ),
        timeout=30,
    )


def main() -> None:
    for route in ROUTES:
        print(f"=== ROUTE {route}")
        try:
            chrome_url(route)
            time.sleep(5)
            print(browser_title_url())
            text = visible_text()
            print(text[:5000])
        except Exception as exc:
            print("ERROR:", repr(exc))


if __name__ == "__main__":
    main()
