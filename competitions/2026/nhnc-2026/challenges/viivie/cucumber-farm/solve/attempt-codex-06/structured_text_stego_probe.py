#!/usr/bin/env python3
import base64
import hashlib
import html
import json
from pathlib import Path
import re
import unicodedata


HERE = Path(__file__).resolve().parent
CHALLENGE_DIR = HERE.parents[1]
HANDOUT = CHALLENGE_DIR / "handout" / "captured-live"
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")
PRINT_RE = re.compile(rb"[\x20-\x7e]{4,}")


def read(path):
    return path.read_text(encoding="utf-8", errors="replace")


def flatten_json(obj, prefix=""):
    rows = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{prefix}.{k}" if prefix else str(k)
            rows.append((p, k))
            rows.extend(flatten_json(v, p))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            p = f"{prefix}[{i}]"
            rows.extend(flatten_json(v, p))
    else:
        rows.append((prefix, obj))
    return rows


def js_strings(text):
    vals = []
    for q in ("'", '"', "`"):
        pat = q + r"((?:\\.|(?!%s).){1,300})" % re.escape(q) + q
        for m in re.finditer(pat, text, re.S):
            vals.append(m.group(1).encode("utf-8", "replace").decode("unicode_escape", "replace"))
    return vals


def html_text(text):
    stripped = re.sub(r"<script\b.*?</script>", " ", text, flags=re.I | re.S)
    stripped = re.sub(r"<style\b.*?</style>", " ", stripped, flags=re.I | re.S)
    stripped = re.sub(r"<[^>]+>", "\n", stripped)
    return [html.unescape(x.strip()) for x in stripped.splitlines() if x.strip()]


def norm(s):
    return unicodedata.normalize("NFKC", str(s))


def cjk_chars(s):
    return "".join(ch for ch in norm(s) if "\u4e00" <= ch <= "\u9fff")


def ascii_chars(s):
    return "".join(ch for ch in norm(s) if 32 <= ord(ch) <= 126)


def id_initials(s):
    parts = re.split(r"[^A-Za-z0-9]+", str(s))
    return "".join(p[:1] for p in parts if p)


def scan_text(label, text, hits):
    for m in FLAG_RE.finditer(text):
        hits.append({"label": label, "flag": m.group(0), "offset": m.start()})
    low = text.lower()
    if any(x in low for x in ("nhnc", "flag", "secret", "cucumber", "redeem")):
        snippet = text[:500]
        hits.append({"label": label, "keyword": True, "snippet": snippet})


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        b = 0
        chunk = bits[i : i + 8]
        if msb:
            for bit in chunk:
                b = (b << 1) | (bit & 1)
        else:
            for j, bit in enumerate(chunk):
                b |= (bit & 1) << j
        out.append(b)
    return bytes(out)


def scan_bytes(label, data, hits):
    text = data.decode("utf-8", "replace")
    scan_text(label + ":utf8", text, hits)
    for s in PRINT_RE.findall(data):
        t = s.decode("ascii", "replace")
        if any(x in t.lower() for x in ("nhnc", "flag", "secret", "cucumber", "redeem")):
            hits.append({"label": label + ":printable", "snippet": t[:300]})


def codepoint_channels(label, values, channels, hits):
    cps = [ord(ch) for ch in "".join(norm(v) for v in values)]
    if len(cps) < 8:
        return
    for mod, base in ((26, ord("A")), (36, None), (64, None), (95, 32), (128, 0), (256, 0)):
        chars = []
        for cp in cps:
            r = cp % mod
            if mod == 26:
                chars.append(chr(base + r))
            elif mod == 36:
                chars.append("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[r])
            elif mod == 64:
                chars.append("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"[r])
            else:
                chars.append(chr(base + r))
        s = "".join(chars)
        channels[f"{label}:cp_mod_{mod}"] = s
    bits = [cp & 1 for cp in cps]
    for msb in (True, False):
        scan_bytes(f"{label}:cp_lsb_{'msb' if msb else 'lsb'}", bits_to_bytes(bits, msb), hits)


def add_channel(channels, name, parts):
    text = "".join(norm(x) for x in parts if x is not None)
    if text:
        channels[name] = text


def main():
    outdir = HERE / "structured-text-stego-probe"
    outdir.mkdir(exist_ok=True)
    api = json.loads(read(HANDOUT / "api_state.json"))
    game = read(HANDOUT / "game.js")
    styles = read(HANDOUT / "styles.css")
    index = read(HANDOUT / "index.html")
    hist = read(HANDOUT / "dot-history.txt")

    rows = flatten_json(api)
    values = [v for p, v in rows if isinstance(v, (str, int, float))]
    str_values = [str(v) for v in values if isinstance(v, str)]
    id_values = [str(v) for p, v in rows if p.endswith(".id") and isinstance(v, str)]
    name_values = [str(v) for p, v in rows if p.endswith(".name") and isinstance(v, str)]
    desc_values = [str(v) for p, v in rows if p.endswith(".description") and isinstance(v, str)]
    icon_values = [str(v) for p, v in rows if p.endswith(".icon") and isinstance(v, str)]
    date_values = re.findall(r"\b20\d\d-\d\d-\d\d\b", hist)

    channels = {}
    add_channel(channels, "api_all_strings", str_values)
    add_channel(channels, "api_ids", id_values)
    add_channel(channels, "api_id_initials", [id_initials(x) for x in id_values])
    add_channel(channels, "api_names", name_values)
    add_channel(channels, "api_descriptions", desc_values)
    add_channel(channels, "api_icons", icon_values)
    add_channel(channels, "api_names_first_cjk", [cjk_chars(x)[:1] for x in name_values])
    add_channel(channels, "api_names_last_cjk", [cjk_chars(x)[-1:] for x in name_values])
    add_channel(channels, "api_desc_first_cjk", [cjk_chars(x)[:1] for x in desc_values])
    add_channel(channels, "api_desc_last_cjk", [cjk_chars(x)[-1:] for x in desc_values])
    add_channel(channels, "api_id_sorted_initials", [id_initials(x) for x in sorted(id_values)])
    add_channel(channels, "history_text", [hist])
    add_channel(channels, "history_dates", date_values)
    add_channel(channels, "history_date_digits", [re.sub(r"\D", "", x) for x in date_values])
    add_channel(channels, "game_js_strings", js_strings(game))
    add_channel(channels, "index_visible_text", html_text(index))
    add_channel(channels, "css_comments", re.findall(r"/\*(.*?)\*/", styles, re.S))

    # Per-section catalog channels.
    for key in ("upgrades", "badges", "consumables", "events", "achievements"):
        items = api.get(key) or []
        if not isinstance(items, list):
            continue
        add_channel(channels, f"{key}_ids", [x.get("id") for x in items if isinstance(x, dict)])
        add_channel(channels, f"{key}_id_initials", [id_initials(x.get("id", "")) for x in items if isinstance(x, dict)])
        add_channel(channels, f"{key}_names_first_cjk", [cjk_chars(x.get("name", ""))[:1] for x in items if isinstance(x, dict)])
        add_channel(channels, f"{key}_names_last_cjk", [cjk_chars(x.get("name", ""))[-1:] for x in items if isinstance(x, dict)])
        add_channel(channels, f"{key}_icons", [x.get("icon") for x in items if isinstance(x, dict)])
        nums = []
        for x in items:
            if isinstance(x, dict):
                for nkey in ("baseCost", "scale", "perClick", "cps", "duration", "multiplier", "chance", "weight"):
                    if nkey in x:
                        nums.append(str(x[nkey]))
        add_channel(channels, f"{key}_numbers", nums)

    hits = []
    derived = {}
    for label, text in channels.items():
        scan_text(label, text, hits)
        scan_text(label + ":reverse", text[::-1], hits)
        for step in range(2, 8):
            scan_text(f"{label}:every_{step}", text[::step], hits)
        ascii_only = ascii_chars(text)
        if ascii_only:
            scan_text(label + ":ascii", ascii_only, hits)
            for enc_name, enc in (
                ("b64", lambda s: base64.b64decode(s + "=" * ((4 - len(s) % 4) % 4), validate=False)),
                ("hex", lambda s: bytes.fromhex(s) if len(s) % 2 == 0 else b""),
            ):
                cleaned = re.sub(r"[^A-Za-z0-9+/=_-]" if enc_name == "b64" else r"[^0-9A-Fa-f]", "", ascii_only)
                if len(cleaned) >= 12:
                    try:
                        blob = enc(cleaned.replace("-", "+").replace("_", "/"))
                    except Exception:
                        blob = b""
                    if blob:
                        scan_bytes(label + ":" + enc_name, blob, hits)
        codepoint_channels(label, [text], derived, hits)

    for label, text in derived.items():
        scan_text(label, text, hits)
        if label.endswith("cp_mod_64") and len(text) >= 12:
            try:
                blob = base64.b64decode(text + "=" * ((4 - len(text) % 4) % 4), validate=False)
            except Exception:
                blob = b""
            if blob:
                scan_bytes(label + ":b64", blob, hits)

    # Deduplicate while preserving useful labels.
    seen = set()
    clean_hits = []
    for h in hits:
        key = json.dumps(h, sort_keys=True, ensure_ascii=True)
        if key not in seen:
            seen.add(key)
            clean_hits.append(h)

    digest = hashlib.sha256(json.dumps(channels, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    summary = {
        "channel_count": len(channels),
        "derived_channel_count": len(derived),
        "channel_digest": digest,
        "flags": sorted({h["flag"] for h in clean_hits if "flag" in h}),
        "hits": clean_hits[:300],
        "channel_lengths": {k: len(v) for k, v in sorted(channels.items())},
    }
    summary_path = outdir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
    (outdir / "channels.json").write_text(json.dumps(channels, indent=2, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    print(json.dumps({"summary": str(summary_path), "flag_count": len(summary["flags"]), "hit_count": len(clean_hits), "channel_count": len(channels)}, indent=2))
    for flag in summary["flags"]:
        print(flag)
    return 2 if summary["flags"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
