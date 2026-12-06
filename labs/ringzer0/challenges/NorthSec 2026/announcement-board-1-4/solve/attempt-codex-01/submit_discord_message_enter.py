#!/usr/bin/env python3
import subprocess
import time

subprocess.run(
    ["osascript", "-e", 'tell application "Discord" to activate', "-e", 'tell application "System Events" to key code 36'],
    check=True,
    timeout=10,
)
time.sleep(5)
print("pressed enter in Discord")
