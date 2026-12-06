import re, zlib, base64

d = open("handout/financial_report", "rb").read()

# Inflate every FlateDecode stream in the PDF and print decompressed content.
# The flag is base64-encoded inside a /JavaScript action in the ObjStm.
for m in re.finditer(rb"stream\r?\n", d):
    s = m.end()
    e = d.find(b"endstream", s)
    raw = d[s:e].rstrip(b"\r\n")
    try:
        out = zlib.decompress(raw)
        print("=== STREAM @ %d, decompressed %d bytes ===" % (s, len(out)))
        print(out.decode(errors="replace"))
        # Extract base64 payload if present
        hit = re.search(rb'encoded\s*=\s*"([A-Za-z0-9+/=]+)"', out)
        if hit:
            flag = base64.b64decode(hit.group(1)).decode()
            print("\n[+] FLAG:", flag)
    except Exception as ex:
        print("stream @ %d decompress error: %s" % (s, ex))
