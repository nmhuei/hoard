import sys, time
from playwright.sync_api import sync_playwright

TOKEN = "REPRO_ADMIN_TOKEN_123"
URL = "http://127.0.0.1:4000/view/expl/start"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=[
        "--no-sandbox",
        "--js-flags=--jitless,--no-expose-wasm",
        "--unsafely-treat-insecure-origin-as-secure=http://127.0.0.1:4000,http://127.0.0.1:4555",
    ])
    ctx = b.new_context()
    ctx.add_cookies([{"name": "session", "value": TOKEN, "domain": "127.0.0.1", "path": "/",
                      "httpOnly": True, "sameSite": "Lax"}])
    pg = ctx.new_page()
    pg.on("console", lambda m: print("[console]", m.type, m.text))
    pg.on("pageerror", lambda e: print("[pageerror]", e))
    pg.on("requestfailed", lambda r: print("[reqfail]", r.url, r.failure))
    nresp = {"n": 0}
    def onresp(r):
        if "/p?" in r.url:
            nresp["n"] += 1
            if nresp["n"] <= 3:
                try: print("[resp]", r.status, r.url, "len-hdr=", r.headers.get("content-length"))
                except: pass
    pg.on("response", onresp)
    try:
        pg.goto(URL, wait_until="domcontentloaded", timeout=15000)
    except Exception as e:
        print("goto:", e)
    time.sleep(float(sys.argv[1]) if len(sys.argv) > 1 else 20)
    b.close()
