"""Screenshot explorer asli untuk video demo Payday Splitter (Reactive Omni).
Headed Chromium via Xvfb :98 + mitmproxy 127.0.0.1:8080 (stack Patchright).
TIDAK login ke mana pun, hanya buka halaman explorer publik.
"""
import json
import os

OUT = "/home/hatch/workspace/reactive-omni/payday-splitter/docs/shots"
os.makedirs(OUT, exist_ok=True)

TARGETS = [
    ("unichain-address", "https://sepolia.uniscan.xyz/address/0xf20756b8a3d7ffeb14f86e9f5aeb2fa2fb10363e"),
    ("unichain-payday-tx", "https://sepolia.uniscan.xyz/tx/0x0fb89e289422259fdc03267c1d6a9dfefeeadb058fb37aea7a418b0c2faeddee"),
    ("lasna-address", "https://lasna.reactscan.net/address/0x9d5b6a0f23203eca39be9756a536b05946cc792c"),
    ("lasna-react-tx", "https://lasna.reactscan.net/tx/0xd47231d9725f3f387707505488748535d8056afb6e4a9a9590bd6488b29eaf00"),
    ("unichain-callback-tx", "https://sepolia.uniscan.xyz/tx/0x02880daafeffa4300a40d256ce7355c9e722d8e924b4562577d60f170de2cc9a"),
]

def main():
    from patchright.sync_api import sync_playwright
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            proxy={"server": "http://127.0.0.1:8080"},
            args=["--no-sandbox", "--disable-dev-shm-usage"],
        )
        ctx = browser.new_context(
            viewport={"width": 1280, "height": 720},
            ignore_https_errors=True,
        )
        page = ctx.new_page()
        for name, url in TARGETS:
            r = {"url": url, "ok": False}
            try:
                resp = page.goto(url, wait_until="domcontentloaded", timeout=90000)
                r["http_status"] = resp.status if resp else None
                page.wait_for_timeout(12000)
                r["title"] = page.title()
                r["final_url"] = page.url
                page.screenshot(path=f"{OUT}/{name}.png")
                r["ok"] = True
            except Exception as e:
                r["error"] = str(e)[:300]
                try:
                    page.screenshot(path=f"{OUT}/{name}-error.png")
                except Exception:
                    pass
            results[name] = r
            print(name, "->", r.get("http_status"), r.get("title", "")[:80], r.get("error", ""))
        browser.close()
    with open(f"{OUT}/shots.json", "w") as f:
        json.dump(results, f, indent=2)
    print("DONE", sum(1 for v in results.values() if v["ok"]), "/", len(results))

if __name__ == "__main__":
    main()
