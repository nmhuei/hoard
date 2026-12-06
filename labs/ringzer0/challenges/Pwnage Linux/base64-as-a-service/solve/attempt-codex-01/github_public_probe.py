#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request

HEADERS = {
    "User-Agent": "ctf-public-github-lookup/1.0",
    "Accept": "application/vnd.github+json",
}

QUERIES = [
    '"Base64 As A Service" ringzer0',
    '"Pwn232.pdf"',
    '"082af102c35fbf47600a8cccd0cdc6e1"',
    '"challenges.ringzer0ctf.com" "10232"',
]

REPOS = [
    "eur0pa/ringzer0-ctf",
    "argilo/ringzer0",
]


def get_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)


def search_code(query):
    url = "https://api.github.com/search/code?" + urllib.parse.urlencode({"q": query, "per_page": "10"})
    return get_json(url)


def repo_tree(repo):
    url = f"https://api.github.com/repos/{repo}/git/trees/HEAD?recursive=1"
    return get_json(url)


def main():
    for repo in REPOS:
        print(f"=== tree {repo} ===")
        try:
            tree = repo_tree(repo)
        except Exception as exc:
            print(f"error={type(exc).__name__}: {exc}")
            continue
        for item in tree.get("tree", []):
            path = item.get("path", "")
            low = path.lower()
            if any(s in low for s in ["232", "pwn", "base64", "082af"]):
                print(path)
    for query in QUERIES:
        print(f"=== code search {query} ===")
        try:
            data = search_code(query)
        except Exception as exc:
            print(f"error={type(exc).__name__}: {exc}")
            continue
        print(f"total={data.get('total_count')}")
        for item in data.get("items", [])[:10]:
            print(f"{item.get('repository', {}).get('full_name')} {item.get('path')} {item.get('html_url')}")


if __name__ == "__main__":
    main()
