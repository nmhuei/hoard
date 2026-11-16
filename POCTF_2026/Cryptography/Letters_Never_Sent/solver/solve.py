#!/usr/bin/env python3
"""Verified Beaufort solver for POCTF Letters Never Sent.
Key recovered from red-starred border crib: INFANT.
"""

CIPHERTEXT = "TZDHI{2.930.ITGY6HLUYCO4HGYU.BUIGRHMD4X45OJ7EJJ56XBRF7T}"
KEY = "INFANT"
EXPECTED = "POCTF{2.930.LPHH6TCZKLR4THVO.MLSHCBBC4D45ZK7EEW56DMCD7U}"


def beaufort(text: str, key: str) -> str:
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
    result = beaufort(CIPHERTEXT, KEY)
    print(result)
    assert result == EXPECTED
    assert result.startswith('POCTF{') and result.endswith('}')
