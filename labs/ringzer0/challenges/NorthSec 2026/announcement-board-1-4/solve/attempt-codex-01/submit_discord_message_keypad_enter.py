#!/usr/bin/env python3
import subprocess
import time

script = 'tell application "Discord" to activate\n' \
         'delay 0.2\n' \
         'tell application "System Events" to key code 76\n'
subprocess.run(["osascript", "-e", script], check=True, timeout=10)
time.sleep(5)
print("pressed keypad enter in Discord")
