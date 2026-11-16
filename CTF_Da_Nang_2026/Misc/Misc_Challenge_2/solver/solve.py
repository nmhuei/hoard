#!/usr/bin/env python3
# Solution for: Misc Challenge 2 (Misc)
import argparse
import os
import ssl
import sys
import urllib.request
import cv2
import numpy as np

def parse_args():
    parser = argparse.ArgumentParser(description="Solver for Misc Challenge 2 (Recovered Fragments / QR Code Forensics)")
    parser.add_argument('--url', help='Remote instance URL (e.g. https://<instance>.nip.io/)')
    parser.add_argument('--remote', metavar='HOST:PORT', help='Optional remote TCP adapter (unused for web challenge)')
    parser.add_argument('--file', help='Path to damaged QR code image', default=None)
    return parser.parse_args()

def decode_image(img_bgr):
    if img_bgr is None:
        raise ValueError("Failed to load image")
    detector = cv2.QRCodeDetector()
    val, points, _ = detector.detectAndDecode(img_bgr)
    if not val:
        # Fallback: try thresholding / grayscale
        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        val, points, _ = detector.detectAndDecode(gray)
    return val

def solve(options):
    img = None
    if options.url:
        target_url = options.url.rstrip('/')
        if not target_url.endswith('.png'):
            target_url = f"{target_url}/damaged.png"
        print(f"[*] Fetching image from remote URL: {target_url}")
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        req = urllib.request.Request(target_url, headers={"User-Agent": "CTF-Solver/1.0"})
        with urllib.request.urlopen(req, context=ctx) as resp:
            data = resp.read()
        arr = np.frombuffer(data, np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    else:
        file_path = options.file
        if not file_path:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            file_path = os.path.join(base_dir, "challenge", "damaged.png")
        print(f"[*] Reading image from local file: {file_path}")
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Target file not found: {file_path}")
        img = cv2.imread(file_path)

    flag = decode_image(img)
    if flag:
        print(f"[+] Found Flag: {flag}")
        return flag
    else:
        print("[-] Failed to decode QR code")
        sys.exit(1)

if __name__ == '__main__':
    solve(parse_args())
