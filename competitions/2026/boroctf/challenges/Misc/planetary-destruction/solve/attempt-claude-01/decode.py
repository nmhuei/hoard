#!/usr/bin/env python3
# Planetary Destruction — decode obfuscated YouTube ID.
# Poem key = "VOID" (all-caps every stanza; "shift the code"/"redshift" => Vigenere).
# Rule: Vigenere DECRYPT on letters only (own 26-ring), digits pass through and
# do NOT advance the key index.
s = "e2STziuFWUS"
key = "VOID"
out, ki = [], 0
for c in s:
    if c.isalpha():
        k = ord(key[ki % len(key)]) - 65
        base = 65 if c.isupper() else 97
        out.append(chr((ord(c) - base - k) % 26 + base))
        ki += 1
    else:
        out.append(c)
print(''.join(out))  # -> j2ELwngXTZE  (youtube.com/watch?v=j2ELwngXTZE)
# Video: "How do black holes work???" by Dr.Dominus. Verified via YouTube oembed (HTTP 200).
