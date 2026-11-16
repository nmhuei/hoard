#!/usr/bin/env python3
# Solution for: Crypto Challenge 4 (Monoalphabetic Substitution Cipher)
import argparse
import os
import re
import sys
from pathlib import Path

# The substitution cipher map recovered from corpus analysis:
# Ciphertext -> Plaintext
SUB_MAP = {
    'x': 't', 'i': 'h', 'v': 'e',
    'g': 'v', 'p': 'i', 'n': 'n', 'q': 'a', 's': 'm', 'y': 's',
    'w': 'r', 'j': 'c', 'r': 'l', 'z': 'b', 'o': 'g', 'l': 'u',
    'f': 'o', 'm': 'd', 'b': 'p', 'd': 'f', 't': 'w',
    'a': 'y', 'c': 'q', 'e': 'x', 'k': 'k'
}

def parse_args():
    parser = argparse.ArgumentParser(description="Solver for Crypto Challenge 4 (Substitution Cipher)")
    parser.add_argument('--file', help='Path to intercepted text file', default=None)
    parser.add_argument('--url', help='Optional remote URL adapter')
    parser.add_argument('--remote', metavar='HOST:PORT', help='Optional remote TCP adapter')
    return parser.parse_args()

def decrypt_text(text: str) -> str:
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

def solve(options):
    file_path = options.file
    if not file_path:
        default_path = Path(__file__).resolve().parent.parent / 'challenge' / 'intercept.txt'
        if default_path.exists():
            file_path = str(default_path)
        else:
            print("[-] Challenge file intercept.txt not found.")
            sys.exit(1)

    print(f"[*] Reading file: {file_path}")
    raw_content = Path(file_path).read_text(encoding='utf-8', errors='ignore')

    # Look for classified segment or encrypted flag pattern
    classified_match = re.search(r'xiv fbvwqxfw.*', raw_content)
    if classified_match:
        decrypted_segment = decrypt_text(classified_match.group(0))
        print(f"[+] Decrypted segment: {decrypted_segment}")
    else:
        decrypted_segment = decrypt_text(raw_content)

    flag_match = re.search(r'flag\{[0-9a-fA-F]+\}', decrypted_segment)
    if flag_match:
        flag = flag_match.group(0)
        print(f"[+] Recovered Flag: {flag}")
        return flag
    else:
        print("[-] Flag not found in decrypted output.")
        sys.exit(1)

if __name__ == '__main__':
    solve(parse_args())
