import sys, time
from playwright.sync_api import sync_playwright

EXE = "/Users/jeromequeck/.cache/puppeteer/chrome/mac_arm-126.0.6478.63/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"
TOKEN = "REPRO_ADMIN_TOKEN_123"
URL = "http://127.0.0.1:4000/view/expl/start"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, executable_path=EXE, args=[
        "--no-sandbox", "--js-flags=--jitless,--no-expose-wasm",
        "--unsafely-treat-insecure-origin-as-secure=http://127.0.0.1:4000,http://127.0.0.1:4555",
    ])
    print("VERSION", b.version)
    ctx = b.new_context()
    ctx.add_cookies([{"name": "session", "value": TOKEN, "domain": "127.0.0.1", "path": "/",
                      "httpOnly": True, "sameSite": "Lax"}])
    pg = ctx.new_page()
    pg.on("console", lambda m: print("[console]", m.type, m.text))
    pg.on("pageerror", lambda e: print("[pageerror]", e))
    try:
        pg.goto(URL, wait_until="domcontentloaded", timeout=15000)
    except Exception as e:
        print("goto:", e)
    time.sleep(float(sys.argv[1]) if len(sys.argv) > 1 else 12)
    b.close()
