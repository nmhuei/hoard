#!/usr/bin/env python3
import subprocess
import textwrap
import time

URL = "https://discord.com/channels/720285215116755058/1075591805397123113"

script = textwrap.dedent(
    f"""
    tell application "Google Chrome"
      if not (exists window 1) then make new window
      set URL of active tab of window 1 to "{URL}"
      activate
    end tell
    """
)
subprocess.run(["osascript", "-e", script], check=True, timeout=20)
time.sleep(8)
print(f"opened {URL}")
