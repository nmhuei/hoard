#!/usr/bin/env python3
"""
Test script for monoalphabetic substitution decryption of Crypto Challenge 4.
"""
from pathlib import Path
import re

SUB_MAP = {
    'x': 't', 'i': 'h', 'v': 'e',
    'g': 'v', 'p': 'i', 'n': 'n', 'q': 'a', 's': 'm', 'y': 's',
    'w': 'r', 'j': 'c', 'r': 'l', 'z': 'b', 'o': 'g', 'l': 'u',
    'f': 'o', 'm': 'd', 'b': 'p', 'd': 'f', 't': 'w',
    'a': 'y', 'c': 'q', 'e': 'x', 'k': 'k'
}

def decrypt(text: str) -> str:
    res = []
    for ch in text:
        if ch.islower():
            res.append(SUB_MAP.get(ch, ch))
        elif ch.isupper():
            low = ch.lower()
            if low in SUB_MAP:
                res.append(SUB_MAP[low].upper())
            else:
                res.append(ch)
        else:
            res.append(ch)
    return ''.join(res)

def main():
    target_file = Path(__file__).resolve().parent.parent / 'challenge' / 'intercept.txt'
    content = target_file.read_text()
    
    # Extract classified line
    match = re.search(r'xiv fbvwqxfw.*', content)
    if not match:
        raise ValueError("Classified segment not found in intercept.txt")
    
    decrypted_line = decrypt(match.group(0))
    print("Decrypted line:", decrypted_line)
    
    flag_match = re.search(r'flag\{[0-9a-fA-F]+\}', decrypted_line)
    if not flag_match:
        raise ValueError("Flag pattern not matched")
    
    flag = flag_match.group(0)
    print("Extracted flag:", flag)
    assert flag == "flag{2ff175db8984f529da3c908c}"
    print("Verification passed!")

if __name__ == '__main__':
    main()
