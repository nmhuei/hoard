import os
import re


def load_vocab():
    two_letter = set("am an as at be by do go he hi if in is it me my no of oh ok on or ox so to up us we".split())
    vocab = set(two_letter) | {"a", "i"}
    for p in ("/usr/share/dict/words", "/usr/share/dict/american-english"):
        if os.path.isfile(p):
            with open(p, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    w = line.strip()
                    if w.isalpha() and w.islower() and len(w) >= 3:
                        vocab.add(w)
            break
    extra = set()
    for w in list(vocab):
        if len(w) >= 4:
            extra.add(w + "ed")
            extra.add(w + "er")
            extra.add(w + "s")
            for pref in ("de", "re", "un", "en"):
                extra.add(pref + w)
                extra.add(pref + w + "ed")
    vocab |= extra
    return vocab


def build_grid(keyword):
    seen = []
    for ch in keyword + "abcdefghijklmnopqrstuvwxyz":
        if ch == "j":
            ch = "i"
        if ch not in seen:
            seen.append(ch)
    grid = [seen[i * 5 : (i + 1) * 5] for i in range(5)]
    pos = {grid[r][c]: (r, c) for r in range(5) for c in range(5)}
    pos["j"] = pos["i"]
    return grid, pos


def playfair_pair(grid, pos, a, b, step):
    ra, ca = pos[a]
    rb, cb = pos[b]
    if ra == rb:
        return grid[ra][(ca + step) % 5] + grid[rb][(cb + step) % 5]
    if ca == cb:
        return grid[(ra + step) % 5][ca] + grid[(rb + step) % 5][cb]
    return grid[ra][cb] + grid[rb][ca]


def playfair_transform(grid, pos, text, step):
    out = []
    for i in range(0, len(text), 2):
        out.append(playfair_pair(grid, pos, text[i], text[i + 1], step))
    return "".join(out)


def unpad(s):
    res = list(s)
    i = 1
    while i < len(res) - 1:
        if res[i] == "x" and res[i - 1] == res[i + 1]:
            res.pop(i)
        else:
            i += 1
    if res and res[-1] == "x":
        res.pop()
    return "".join(res)


def can_segment(s, vocab):
    n = len(s)
    dp = [None] * (n + 1)
    dp[0] = 0
    for i in range(n):
        if dp[i] is None:
            continue
        for j in range(i + 1, min(n, i + 16) + 1):
            if s[i:j] in vocab:
                if dp[j] is None or dp[i] + 1 < dp[j]:
                    dp[j] = dp[i] + 1
    return dp[n]


def recover_plaintext(grid, pos, ct, vocab):
    pairs = [ct[i : i + 2] for i in range(0, len(ct), 2)]
    opts = []
    for a, b in pairs:
        base = playfair_pair(grid, pos, a, b, -1)
        cands = [(0, base)]
        ra, ca = pos[a]
        rb, cb = pos[b]
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            na = grid[(ra + dr) % 5][(ca + dc) % 5]
            cands.append((1, playfair_pair(grid, pos, na, b, -1)))
            nb = grid[(rb + dr) % 5][(cb + dc) % 5]
            cands.append((1, playfair_pair(grid, pos, a, nb, -1)))
        seen_p = set()
        uniq = []
        for cost, p in cands:
            if p not in seen_p:
                seen_p.add(p)
                uniq.append((cost, p))
        opts.append(uniq)

    for max_cost in range(3):
        best = None

        def search(idx, acc, cost):
            nonlocal best
            if idx == len(opts):
                if cost != max_cost:
                    return
                u = unpad(acc)
                wc = can_segment(u, vocab)
                if wc is not None:
                    score = (wc, u)
                    if best is None or score < best:
                        best = score
                return
            for c, p in opts[idx]:
                if cost + c <= max_cost:
                    search(idx + 1, acc + p, cost + c)

        search(0, "", 0)
        if best is not None:
            return best[1]
    return unpad(playfair_transform(grid, pos, ct, -1))


def find_challenge_file():
    roots = [os.environ.get("CTF_CHALLENGE_DIR", ""), "."]
    for root in roots:
        if not root:
            continue
        for rel in ("challenge/notplayingfair.txt", "notplayingfair.txt"):
            path = os.path.join(root, rel)
            if os.path.isfile(path):
                return path
    raise FileNotFoundError("notplayingfair.txt not found")


def main():
    path = find_challenge_file()
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().strip()

    first_sentence = text.split(".")[0]
    acrostic = "".join(w[0].lower() for w in first_sentence.split() if w)
    assert acrostic.startswith("thewordis")
    keyword = acrostic[len("thewordis") :]

    match = re.search(r"Here is a string ([a-z]+)", text)
    assert match is not None
    ct = match.group(1)

    grid, pos = build_grid(keyword)
    raw_pt = playfair_transform(grid, pos, ct, -1)
    assert playfair_transform(grid, pos, raw_pt, 1) == ct.replace("j", "i")

    vocab = load_vocab()
    pt = recover_plaintext(grid, pos, ct, vocab)
    flag = "TUCTF{" + pt + "}"
    assert re.fullmatch(r"TUCTF\{[^}]+\}", flag) is not None
    print(flag)


if __name__ == "__main__":
    main()
