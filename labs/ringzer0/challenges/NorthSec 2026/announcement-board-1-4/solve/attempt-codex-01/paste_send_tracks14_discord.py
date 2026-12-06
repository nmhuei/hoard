#!/usr/bin/env python3
import subprocess
import textwrap
import time

COMMAND = "$spawn2pwn tracks 14"

set_clip = subprocess.run(["pbcopy"], input=COMMAND, text=True, check=True)
script = textwrap.dedent(
    """
    tell application "Discord" to activate
    delay 0.5
    tell application "System Events"
      click at {455, 742}
      delay 0.3
      keystroke "a" using {command down}
      delay 0.1
      keystroke "v" using {command down}
      delay 0.2
      key code 36
    end tell
    """
)
subprocess.run(["osascript", "-e", script], check=True, timeout=15)
time.sleep(6)
print("pasted and pressed return")
