"""Cek klik dasar: menu seluler, Escape, tautan internal, dan error konsol."""

from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8123"
PAGES = ["index.html", "menu.html", "ruang.html", "kunjungi.html"]
CHROME = str(Path.home() / ".cache/ms-playwright/chromium-1248/chrome-linux64/chrome")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME)
    ctx = browser.new_context(viewport={"width": 390, "height": 844})
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))

    for slug in PAGES:
        page.goto(f"{BASE}/{slug}", wait_until="load")

        toggle = page.locator(".nav-toggle")
        toggle.click()
        opened = page.locator("#mobile-nav").get_attribute("data-open")
        expanded = toggle.get_attribute("aria-expanded")
        page.keyboard.press("Escape")
        closed = page.locator("#mobile-nav").get_attribute("data-open")
        print(f"{slug}: menu open={opened}/{expanded} esc={closed} label={toggle.inner_text()}")

        links = page.eval_on_selector_all(
            "a[href]", "els => els.map(e => e.getAttribute('href'))"
        )
        broken = []
        for href in links:
            if href.startswith(("http", "tel:", "mailto:", "#", "data:")):
                continue
            target = href.split("#")[0]
            if not (Path.cwd() / target).exists():
                broken.append(href)
        anchors = [h for h in links if h.startswith("#")]
        print(f"  tautan={len(links)} rusak={broken or 'tidak ada'} anchor={anchors}")

    print("console errors:", errors or "tidak ada")
    ctx.close()
    browser.close()
