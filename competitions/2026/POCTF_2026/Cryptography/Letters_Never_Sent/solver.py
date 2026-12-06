#!/usr/bin/env python3

CT = "TZDHI{2.930.ITGY6HLUYCO4HGYU.BUIGRHMD4X45OJ7EJJ56XBRF7T}"
KEY = "INFANT"

# Beaufort cipher: C = K - P (mod 26)
# Therefore plaintext: P = K - C (mod 26)

def beaufort_decrypt(text, key):
    out = []
    ki = 0
    for ch in text:
        if ch.isalpha():
            k = ord(key[ki % len(key)].upper()) - ord('A')
            c = ord(ch.upper()) - ord('A')
            out.append(chr((k - c) % 26 + ord('A')))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)

if __name__ == '__main__':
    result = beaufort_decrypt(CT, KEY)
    print(result)
    assert result == "POCTF{2.930.LPHH6TCZKLR4THVO.MLSHCBBC4D45ZK7EEW56DMCD7U}"
    assert result.startswith("POCTF{") and result.endswith("}")
