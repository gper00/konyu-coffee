"""Ambil screenshot halaman dan laporkan error konsol serta overflow horizontal.

Pakai: python3 scripts/screenshot.py [halaman ...]
Butuh server lokal di http://127.0.0.1:8123
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8123"
OUT = Path("screenshots")
VIEWPORTS = {"desktop": (1440, 900), "mobile": (390, 844)}
CHROME = str(Path.home() / ".cache/ms-playwright/chromium-1248/chrome-linux64/chrome")


def run(pages):
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME)
        for name, (w, h) in VIEWPORTS.items():
            ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
            page = ctx.new_page()
            errors = []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            for slug in pages:
                page.goto(f"{BASE}/{slug}", wait_until="networkidle")
                # scroll bertahap supaya gambar lazy dan iframe ikut dimuat
                height = page.evaluate("() => document.body.scrollHeight")
                step = 700
                y = 0
                while y < height:
                    page.evaluate(f"window.scrollTo(0, {y})")
                    page.wait_for_timeout(220)
                    y += step
                    height = page.evaluate("() => document.body.scrollHeight")
                page.evaluate("window.scrollTo(0, 0)")
                page.wait_for_timeout(1200)
                overflow = page.evaluate(
                    "() => document.documentElement.scrollWidth - document.documentElement.clientWidth"
                )
                target = OUT / f"{slug.replace('.html', '').replace('/', '-') or 'index'}-{name}.png"
                page.screenshot(path=str(target), full_page=True)
                print(f"{slug} [{name}] overflow={overflow}px -> {target}")
            if errors:
                print(f"  console errors [{name}]: {errors}")
            ctx.close()
        browser.close()


if __name__ == "__main__":
    run(sys.argv[1:] or ["index.html"])
