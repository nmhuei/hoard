#!/usr/bin/env python3
import subprocess
import time

script = """
tell application "Discord" to activate
delay 0.3
tell application "System Events"
  click at {426, 742}
  delay 0.2
  keystroke "a" using {command down}
  delay 0.1
  key code 51
end tell
"""
subprocess.run(["osascript", "-e", script], check=True, timeout=10)
time.sleep(1)
print("cleared Discord composer")
