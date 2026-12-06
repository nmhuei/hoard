#!/usr/bin/env python3
import subprocess
import textwrap
import time

URL = "discord://discord.com/channels/720285215116755058/1075591805397123113"
COMMAND = "$spawn2pwn tracks 14"

script = textwrap.dedent(
    f"""
    tell application "Discord" to activate
    delay 1
    tell application "System Events"
      keystroke "l" using {{command down}}
      delay 0.2
      keystroke "{URL}"
      key code 36
      delay 2
      keystroke "{COMMAND}"
      key code 36
    end tell
    """
)
subprocess.run(["osascript", "-e", script], check=True, timeout=20)
time.sleep(6)
print(f"sent {COMMAND} to northsec-challenges")
