#!/usr/bin/env python3
import hashlib, re, sys
from urllib.parse import urljoin
import requests

BASES = [
    'https://ringzer0ctf.com/challenges/327',
    'http://challenges.ringzer0ctf.com:10327/',
    'https://challenges.ringzer0ctf.com:10327/',
    'http://challenges.ringzer0ctf.com:327/',
]

s = requests.Session()
for base in BASES:
    print('===', base)
    try:
        r = s.get(base, timeout=10, allow_redirects=True, verify=False)
        print('status', r.status_code, 'url', r.url, 'ctype', r.headers.get('content-type'), 'len', len(r.content), 'sha256', hashlib.sha256(r.content).hexdigest()[:16])
        print(r.text[:300].replace('\n',' ') if 'text' in r.headers.get('content-type','') or r.text else r.content[:80])
        for m in re.findall(r'(?:src|href)=["\']([^"\']+)', r.text, flags=re.I):
            if 'getimage' in m or 'challenge' in m:
                print('link', urljoin(r.url, m))
    except Exception as e:
        print('ERR', type(e).__name__, e)
