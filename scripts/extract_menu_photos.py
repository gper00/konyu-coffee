"""Potong foto produk dari halaman menu PNG resmi Konyu (blogspot, 2022).

Grid kolom dan baris diukur dari halaman asli 1414x2000: tile dipisah
latar sage, jadi batasnya bisa dideteksi. Hasil: assets/img/menu/<slug>.jpg

Pakai: python3 scripts/extract_menu_photos.py /tmp/konyu-menu
"""

import sys
from pathlib import Path

from PIL import Image

OUT = Path("assets/img/menu")
SIZE = 640
INSET = 8

# berkas: (kolom x0, baris y0, lebar, tinggi, slug urut kiri ke kanan lalu atas ke bawah)
PAGES = {
    "signature.png": (
        [51, 509, 978], [334, 1000], 370, 340,
        ["choco-caine", "nanaba", "berry-shortcake", "konyu-sun", "konyu-moon"],
    ),
    "espresso.png": (
        [105, 543, 981], [352, 830, 1398], 328, 340,
        ["americano", "cappuccino", "latte", "picolo",
         "spanish-latte", "moccaccino", "magnum-affogato", "split-coffee"],
    ),
    "ice.png": (
        [147, 905], [296, 858, 1441], 366, 380,
        ["flavored-latte", "red-mariko", "matcha-express",
         "oren-ishii", "cold-brew", "white-brew"],
    ),
    "mocktail.png": (
        [105, 543, 981], [352, 848, 1410], 328, 340,
        ["new-york-breeze", "sparkling-berries", "sparkling-orange",
         "jinja-hani", "lychee-tea", "lemon-tea", "ocha-beri", "purple-haze"],
    ),
    "salad-brunch.png": (
        [48, 760], [223, 1163], 593, 554,
        ["caesar-salad", "ranch-yogurt-chicken", "papa-joe-brunch", "egg-benedict"],
    ),
    "snack.png": (
        [105, 543, 981], [313, 852, 1407], 328, 339,
        ["uncle-pom", "waffle", "chicken-wings",
         "potato-wedges", "chicken-finger", "onion-rings", "french-fries"],
    ),
    "special.png": (
        [45, 509, 966], [334, 1000], 395, 340,
        ["sop-iga", "beef-fried-rice", "japanese-chicken-curry", "pad-thai", "tom-yum-gai"],
    ),
    "pasta.png": (
        [49, 502, 954], [715], 412, 411,
        ["spaghetti-aglio-e-olio", "spaghetti-carbonara", "chicken-penne-al-pesto"],
    ),
    "ricebowl.png": (
        [45, 509, 978], [334, 1000], 395, 340,
        ["beef-bowl", "beef-black-pepper", "vietnam-lemongrass",
         "chicken-salted-egg", "thai-chicken-basil", "chicken-katsudon"],
    ),
}


def main(src):
    src = Path(src)
    OUT.mkdir(parents=True, exist_ok=True)
    total = 0
    for name, (cols, rows, w, h, slugs) in PAGES.items():
        img = Image.open(src / name).convert("RGB")
        boxes = [(x, y, x + w, y + h) for y in rows for x in cols]
        if len(boxes) < len(slugs):
            raise SystemExit(f"{name}: tile {len(boxes)} < nama {len(slugs)}")
        for slug, box in zip(slugs, boxes):
            crop = img.crop((box[0] + INSET, box[1] + INSET, box[2] - INSET, box[3] - INSET))
            side = min(crop.size)
            left = (crop.width - side) // 2
            top = (crop.height - side) // 2
            crop = crop.crop((left, top, left + side, top + side))
            crop.resize((SIZE, SIZE), Image.LANCZOS).save(OUT / f"{slug}.jpg", quality=84, optimize=True)
            total += 1
    print(f"{total} foto ditulis ke {OUT}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/konyu-menu")
