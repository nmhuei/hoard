#!/usr/bin/env python3
import argparse
import difflib
import re
import string
import zipfile
from pathlib import Path


ZIP_NAME = "7607cb574e040fec38cec54ac37b40e8.zip"
TXT_NAME = "618d0e51213fa164d93bd92ca5e099c3.txt"


def unpack_text(challenge_dir: Path) -> str:
    zpath = challenge_dir / "handout" / ZIP_NAME
    with zipfile.ZipFile(zpath) as zf:
        raw = zf.read(TXT_NAME).decode("ascii")
    return raw


def parse_hexdump(rendered: str) -> bytes:
    out = bytearray()
    for line in rendered.splitlines():
        tokens = line.split()
        hex_tokens = []
        for tok in tokens:
            if len(hex_tokens) >= 16:
                break
            if re.fullmatch(r"[0-9a-fA-F]{2}", tok):
                hex_tokens.append(tok)
            else:
                break
        if hex_tokens:
            out.extend(int(tok, 16) for tok in hex_tokens)
    return bytes(out)


def bits_to_ascii(bits: str) -> str:
    chars = []
    for i in range(0, len(bits) - 7, 8):
        val = int(bits[i : i + 8], 2)
        chars.append(chr(val) if chr(val) in string.printable else ".")
    return "".join(chars)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nonce", default="")
    ap.add_argument("--challenge-dir", default=".")
    args = ap.parse_args()

    challenge_dir = Path(args.challenge_dir).resolve()
    rendered = unpack_text(challenge_dir)
    recovered = parse_hexdump(rendered).decode("ascii", errors="replace")

    # This challenge hides letters in the recovered prose by changing normal
    # lowercase words to contain isolated uppercase letters.
    embedded_caps = []
    contexts = []
    for i, ch in enumerate(recovered):
        prev_ch = recovered[i - 1] if i else ""
        next_ch = recovered[i + 1] if i + 1 < len(recovered) else ""
        if ch.isupper() and prev_ch.islower() and next_ch.islower():
            embedded_caps.append(ch)
            contexts.append(recovered[max(0, i - 35) : i + 36].replace("\n", "\\n"))
    cap_msg = "".join(embedded_caps)

    # Also expose a few alternate channels to make the extraction auditable.
    all_caps = "".join(ch for ch in recovered if ch.isupper())
    diff_msg = ""
    canonical_path = challenge_dir / "solve" / "attempt-codex-01" / "phrack_canonical.txt"
    if canonical_path.exists():
        canonical = canonical_path.read_text()
        canonical = canonical[canonical.index("==Phrack Inc.==") : canonical.rfind("___")]
        recovered_article = recovered[recovered.index("==Phrack Inc.==") :]
        canonical_norm = "\n".join(line.rstrip() for line in canonical.splitlines())
        recovered_norm = "\n".join(line.rstrip() for line in recovered_article.splitlines())
        matcher = difflib.SequenceMatcher(a=canonical_norm, b=recovered_norm, autojunk=False)
        parts = []
        for tag, _i1, _i2, j1, j2 in matcher.get_opcodes():
            if tag in ("replace", "insert"):
                parts.append(recovered_norm[j1:j2])
        diff_msg = "".join(parts)
    printable_lines = [
        f"nonce={args.nonce}" if args.nonce else "nonce=",
        f"rendered_chars={len(rendered)}",
        f"recovered_chars={len(recovered)}",
        f"embedded_caps={cap_msg}",
        "embedded_contexts=" + " | ".join(contexts),
        f"diff_message={diff_msg}",
        f"all_caps_prefix={all_caps[:160]}",
    ]
    flag_match = re.search(r"FLAG-[A-Za-z0-9_{}:-]+", diff_msg) or re.search(
        r"FLAG-[A-Za-z0-9_{}:-]+", cap_msg
    )
    if flag_match:
        printable_lines.append(f"FLAG={flag_match.group(0)}")
    print("\n".join(printable_lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
