#!/usr/bin/env python3
import json
import urllib.request

UA = {"User-Agent": "ctf-workspace-readonly-intake", "Accept": "application/json"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


cats = get("https://ringzer0ctf.com/api/categories")
print(json.dumps(cats, indent=2)[:2000])
cat_id = None
for row in cats.get("data", {}).get("categories", []):
    cat = row.get("category", row)
    if cat.get("title") == "Pwnage Linux":
        cat_id = cat.get("id")
        print(f"PWNAGE_ID={cat_id}")
if not cat_id:
    raise SystemExit("no Pwnage Linux category id")
chals = get(f"https://ringzer0ctf.com/api/category/challenges/{cat_id}")
for row in chals.get("data", {}).get("challenges", []):
    chal = row.get("challenge", row)
    if str(chal.get("id")) == "109" or "service password" in json.dumps(chal).lower():
        print(json.dumps(chal, indent=2))
