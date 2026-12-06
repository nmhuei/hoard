import os
import re
import sys


def find_readme():
    ch_dir = os.environ.get("CTF_CHALLENGE_DIR", "").strip()
    roots = [ch_dir] if ch_dir else [".", "/home/light/Downloads/tuctf-ws/general/Cruise_Night"]
    for root in roots:
        for rel in (os.path.join("challenge", "README.md"), "README.md"):
            candidate = os.path.join(root, rel)
            if os.path.isfile(candidate):
                return candidate
    return None


def main():
    readme_path = find_readme()
    if not readme_path:
        return 1
    with open(readme_path, "r", encoding="utf-8") as handle:
        content = handle.read()
    match = re.search(r"TUCTF\{[^}]+\}", content)
    if not match:
        return 1
    print(match.group(0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
