#!/usr/bin/env python3
import json
import re
import sys
import urllib.parse
import urllib.request

BASE = "https://ringzer0ctf.com"
UA = "Mozilla/5.0 (compatible; CTF metadata recon; no auth)"


def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def clean(text):
    text = re.sub(r"<script.*?</script>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text)


def main():
    out = []
    for cid in (301,):
        for limit in (100,):
            url = f"{BASE}/api/challenge/writeups/{cid}/{limit}"
            data = json.loads(get(url))
            out.append(f"API {url}")
            cats = data.get("data", {}).get("categories", [])
            users_by_id = {u["user"]["id"]: u["user"]["username"] for u in data.get("data", {}).get("users", [])}
            docs = []
            for cat in cats:
                for chal in cat["category"].get("challenges", []):
                    ch = chal["challenge"]
                    if ch.get("id") == cid:
                        for wu in ch.get("writeUps", []):
                            w = wu["writeUp"]
                            docs.append((w["id"], w["userId"], users_by_id.get(w["userId"], "?"), w["isSpecialMention"], w["receivedTime"]))
            for doc_id, uid, uname, special, received in docs:
                out.append(f"doc={doc_id} user={uid}:{uname} special={special} received={received}")
                prof = get(f"{BASE}/profile/{uid}/{urllib.parse.quote(uname)}")
                text = clean(prof)
                near = []
                for m in re.finditer(r"/challenges/wu/301/\?doc=\d+[^<]*", prof):
                    snippet = prof[max(0, m.start() - 160):m.end() + 160]
                    near.append(clean(snippet))
                names = re.findall(r'href="/challenges/wu/301/\?doc=\d+">([^<]+)</a>', prof)
                if names:
                    out.append(f"  profile_names={names}")
                if near:
                    for s in near[:3]:
                        out.append(f"  profile_context={s}")
            out.append("")
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    main()
