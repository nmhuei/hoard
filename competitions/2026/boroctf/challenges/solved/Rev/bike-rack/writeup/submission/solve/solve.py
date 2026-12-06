#!/usr/bin/env python3
# Bike Rack encoder model + flag recovery.
# chal: reads PIN, takes every 4th char (compression), running sum of (char-0x30),
# putchar(charset[sum-1]) for each compressed char. Pure encoder, no comparison.
# The startup memmove/strncat on the s2 number-string BUILDS the correct PIN
# (it's the obfuscation, not a red herring): shift s2 left 8, append first 11 of s1.

CS = ("AweQbLpMnorTyUioZxcvbnmCQwertyuioTqwFer{TyUiopasRd@fghjknLzXcvbnmd"
      "Qwerty0u0IopasdMFghjklzxc_VbnmqwerYCvbnZMqw4e2RtyuiopasuFghjklzx%"
      "SdfyGhjklzmNbmqwerty}")

def enc(inp):
    comp = inp[0::4]
    s = 0; out = []
    for ch in comp:
        s += ord(ch) - 0x30
        idx = s - 1
        out.append(CS[idx] if 0 <= idx < len(CS) else '\0')
    return ''.join(out)

# reconstruct the PIN the binary builds at startup:
s1 = "187773102385012356629012836224235219768597857"
s2 = "1927591750185873109357128735:912357132509713257561029375701027357361:2179327561242142098:980985641877731:238"
buf = s2[8:][:len(s2)-7] + s1[:11]   # memmove (shift 8, len 101) + strncat(11)
print("PIN  :", buf)
print("ENC  :", enc(buf).rstrip('\0'))
