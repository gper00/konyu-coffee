"""Bangun menu.html dari data menu resmi Konyu (menu kedai 2022).

Satu sumber data: kalau harga berubah, ubah di sini lalu jalankan ulang.
Pakai: python3 scripts/build_menu.py
"""

from pathlib import Path

# (slug, nama, harga, keterangan, favorit)
MENU = [
    ("Signature", "signature", "Racikan sendiri, hanya ada di Konyu.", [
        ("choco-caine", "Choco Caine", 40000, "Cokelat Belgia, susu segar, hazelnut, espresso", True),
        ("nanaba", "Nanaba", 35000, "Pisang, susu segar, espresso", True),
        ("berry-shortcake", "Berry Shortcake", 35000, "Beri, susu segar, espresso", False),
        ("konyu-sun", "Konyu Sun", 32000, "Cold brew, beri, mint, lemon", False),
        ("konyu-moon", "Konyu Moon", 32000, "Cold brew, kombucha", False),
    ]),
    ("Espresso based", "espresso", "Untuk yang mau rasa kopinya tetap utama.", [
        ("americano", "Americano", 25000, "", False),
        ("cappuccino", "Cappuccino", 25000, "", False),
        ("latte", "Latte", 25000, "", False),
        ("picolo", "Picolo", 25000, "", False),
        ("spanish-latte", "Spanish Latte", 25000, "Double shot espresso, susu segar, susu kental manis", True),
        ("moccaccino", "Moccaccino", 28000, "Double shot espresso, susu segar, cokelat", False),
        ("magnum-affogato", "Magnum Affogato", 30000, "Double shot espresso, es krim Magnum", False),
        ("split-coffee", "Split Coffee", 35000, "Satu cangkir espresso dan satu cangkir cappuccino, latte, atau picolo", False),
    ]),
    ("Ice coffee", "ice", "Dingin, untuk siang yang panas di Mataram.", [
        ("flavored-latte", "Flavored Latte", 28000, "Vanila, karamel, atau hazelnut", True),
        ("red-mariko", "Red Mariko", 28000, "Stroberi, susu segar, espresso", False),
        ("matcha-express", "Matcha Express", 28000, "Matcha Jepang, susu segar, espresso", False),
        ("oren-ishii", "O-Ren Ishii", 25000, "Gula aren, susu segar, espresso", True),
        ("cold-brew", "Cold Brew", 28000, "Diseduh dingin", False),
        ("white-brew", "White Brew", 28000, "Cold brew dengan susu", False),
    ]),
    ("Mocktail &amp; refreshing", "mocktail", "Tanpa alkohol, tanpa kopi.", [
        ("new-york-breeze", "New York Breeze", 32000, "Cold brew, apel, kayu manis", False),
        ("sparkling-berries", "Sparkling Berries", 25000, "Soda, lemon, beri campur", True),
        ("sparkling-orange", "Sparkling Orange", 25000, "Soda, jeruk, mint", False),
        ("jinja-hani", "Jinja Hani", 25000, "Ginger ale, sereh, madu, mint, lemon", True),
        ("lychee-tea", "Lychee Tea", 25000, "Teh, leci", False),
        ("lemon-tea", "Lemon Tea", 25000, "Teh, lemon segar", False),
        ("ocha-beri", "Ocha Beri", 32000, "Teh, beri campur", False),
        ("purple-haze", "Purple Haze", 32000, "Soda, madu, apel, stroberi", False),
    ]),
    ("Salad", "salad", "Porsi besar, bisa untuk berdua.", [
        ("caesar-salad", "Caesar Salad", 50000, "Smoked beef, ayam panggang, telur, parmesan, sayur, crouton, saus caesar", True),
        ("ranch-yogurt-chicken", "Ranch Yogurt Chicken", 45000, "Sayur, ayam panggang, tomat ceri, daun bawang, crouton, saus ranch yogurt", False),
    ]),
    ("Brunch", "brunch", "Hanya tersedia 08.00 sampai 15.00.", [
        ("papa-joe-brunch", "Papa Joe's Brunch", 58000, "Dua telur, smoked beef, sosis, jamur, tomat panggang, hash brown, sourdough", True),
        ("egg-benedict", "Egg Benedict", 45000, "Telur poached, saus hollandaise, sourdough, sayur, smoked beef", False),
    ]),
    ("Snack", "snack", "Untuk dimakan bersama.", [
        ("uncle-pom", "Uncle Pom", 40000, "Kentang tumbuk, ragout daging cabai, parmesan, nachos", True),
        ("waffle", "Waffle", 30000, "Maple syrup dan butter, selai stroberi dan es krim, atau cokelat dan es krim", False),
        ("chicken-wings", "Chicken Wings", 35000, "BBQ, pedas, atau original dengan saus", False),
        ("potato-wedges", "Potato Wedges", 23000, "", False),
        ("chicken-finger", "Chicken Finger", 35000, "Potongan ayam dan french fries", True),
        ("onion-rings", "Onion Rings", 23000, "", False),
        ("french-fries", "French Fries", 23000, "", False),
    ]),
    ("Konyu special", "special", "Menu utama, porsi makan.", [
        ("sop-iga", "Sop Iga", 50000, "Nasi putih, iga, kentang, wortel, emping", False),
        ("beef-fried-rice", "Beef Fried Rice", 30000, "Nasi goreng, daging, sayur campur, telur mata sapi, kerupuk", False),
        ("japanese-chicken-curry", "Japanese Chicken Curry", 35000, "Nasi putih, chicken katsu, saus kari Jepang, kentang, wortel", True),
        ("pad-thai", "Pad Thai", 30000, "Mi pad thai, ayam, tahu, kacang, taoge, jeruk nipis", False),
        ("tom-yum-gai", "Tom Yum Gai", 35000, "Ayam, jamur, tomat, sereh, kuah tom yum", False),
    ]),
    ("Ricebowl", "ricebowl", "Satu mangkuk, kenyang.", [
        ("beef-bowl", "Beef Bowl", 45000, "Nasi putih, shortplate, butter karamel, bawang putih, bawang merah", True),
        ("beef-black-pepper", "Beef Black Pepper", 40000, "Nasi putih, daging, bawang bombai, paprika", False),
        ("vietnam-lemongrass", "Vietnam Lemongrass", 28000, "Nasi putih, cabai, sereh, ayam, telur orak-arik", True),
        ("chicken-salted-egg", "Chicken Salted Egg", 38000, "Nasi putih, ayam, saus telur asin, telur mata sapi", False),
        ("thai-chicken-basil", "Thai Chicken Basil", 28000, "Nasi putih, basil, cabai, ayam, telur mata sapi", False),
        ("chicken-katsudon", "Chicken Katsudon", 28000, "Nasi putih, chicken katsu, kecap, madu", False),
    ]),
    ("Pasta", "pasta", "", [
        ("spaghetti-aglio-e-olio", "Spaghetti Aglio e Olio", 35000, "Spaghetti, bawang putih, jamur, cabai, minyak zaitun", False),
        ("spaghetti-carbonara", "Spaghetti Carbonara", 50000, "Spaghetti, smoked beef, keju", True),
        ("chicken-penne-al-pesto", "Chicken Penne al Pesto", 45000, "Penne, pesto basil, parmesan, ayam", False),
    ]),
]


def rupiah(value):
    return "Rp{:,}".format(value).replace(",", ".")


def dish(slug, name, price, desc, fav):
    badge = '<span class="dish__fav">Favorit</span>\n              ' if fav else ""
    desc_html = f'\n            <p class="dish__desc">{desc}</p>' if desc else ""
    return f"""          <article class="dish" data-reveal>
            <div class="dish__media">
              {badge}<img src="assets/img/menu/{slug}.jpg" width="640" height="640" alt="{name}" loading="lazy" decoding="async">
              <span class="dish__tag">{rupiah(price)}</span>
            </div>
            <h3 class="dish__name">{name}</h3>{desc_html}
          </article>"""


def section(index, title, anchor, note, items):
    note_html = f"\n          <p>{note}</p>" if note else ""
    dishes = "\n".join(dish(*item) for item in items)
    return f"""    <section class="section section--tight" id="{anchor}" aria-labelledby="{anchor}-title">
      <div class="wrap">
        <div class="section__head" data-reveal>
          <p class="eyebrow">{index:02d}</p>
          <h2 id="{anchor}-title">{title}</h2>{note_html}
        </div>

        <div class="dish-grid">
{dishes}
        </div>
      </div>
    </section>
"""


CHIPS = "\n".join(
    f'          <a class="chip" href="#{anchor}">{title.replace("&amp;", "&amp;")}</a>'
    for title, anchor, _, _ in MENU
)

SECTIONS = "\n".join(section(i + 1, t, a, n, items) for i, (t, a, n, items) in enumerate(MENU))

HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Menu dan Harga, Konyu Coffee &amp; Space Mataram</title>
  <meta name="description" content="Menu lengkap Konyu Coffee &amp; Space Mataram: signature, espresso based, ice coffee, mocktail, salad, brunch, snack, ricebowl, dan pasta. Semua dengan foto dan harga.">
  <meta name="robots" content="noindex, nofollow">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Konyu Coffee &amp; Space">
  <meta property="og:title" content="Konyu Coffee &amp; Space, Mataram">
  <meta property="og:description" content="Menu, suasana, dan lokasi Konyu. Buka setiap hari mulai 08.00.">
  <meta property="og:image" content="https://gper00.github.io/konyu-coffee/assets/img/hero-interior.jpg">
  <meta property="og:image:width" content="1248">
  <meta property="og:image:height" content="832">
  <meta property="og:url" content="https://gper00.github.io/konyu-coffee/menu.html">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#0c2f22">
  <link rel="icon" type="image/svg+xml" href="assets/img/logo-k.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..600&family=Karla:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/style.css">
  <link rel="stylesheet" href="assets/css/visual.css">
  <link rel="stylesheet" href="assets/css/theme.css">
</head>
<body>
  <a class="skip-link" href="#main">Lewati ke isi</a>

  <header class="site-header">
    <div class="wrap site-header__inner">
      <a class="brand" href="index.html" aria-label="Konyu Coffee and Space, beranda">
        <img class="brand__mark" src="assets/img/logo-mark.svg" alt="" width="34" height="34">
        <span>
          <span class="brand__name">Konyu</span>
          <span class="brand__sub">Coffee &amp; Space</span>
        </span>
      </a>

      <nav class="nav" aria-label="Navigasi utama">
        <ul class="nav__list">
          <li><a class="nav__link" href="index.html">Beranda</a></li>
          <li><a class="nav__link" href="menu.html" aria-current="page">Menu</a></li>
          <li><a class="nav__link" href="ruang.html">Ruang</a></li>
          <li><a class="nav__link" href="kunjungi.html">Kunjungi</a></li>
        </ul>
      </nav>

      <div class="header-actions">
        <a class="btn btn--wa" href="https://wa.me/6281339299699?text=Halo%20Konyu%2C%20saya%20mau%20pesan.">Pesan lewat WhatsApp</a>
      </div>

      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav">Menu</button>
    </div>

    <div class="mobile-nav" id="mobile-nav" data-open="false">
      <nav class="wrap" aria-label="Navigasi seluler">
        <ul class="mobile-nav__list">
          <li><a href="index.html">Beranda</a></li>
          <li><a href="menu.html" aria-current="page">Menu</a></li>
          <li><a href="ruang.html">Ruang</a></li>
          <li><a href="kunjungi.html">Kunjungi</a></li>
          <li><a href="https://wa.me/6281339299699?text=Halo%20Konyu%2C%20saya%20mau%20pesan.">Pesan lewat WhatsApp</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main id="main">
    <section class="page-head">
      <div class="wrap page-head__inner">
        <p class="eyebrow">Menu</p>
        <h1>Semua yang ada di dapur.</h1>
        <p class="page-head__sub">Minuman, makanan, dan camilan. Semua dibuat saat dipesan. Kalau mau pesan lebih dulu sebelum sampai, kirim daftarnya lewat WhatsApp.</p>
      </div>
    </section>

    <nav class="menu-nav" aria-label="Kategori menu">
      <div class="wrap menu-nav__inner">
{CHIPS}
      </div>
    </nav>

{SECTIONS}
    <section class="section section--deep">
      <div class="wrap menu-cta">
        <h2>Pesan sebelum sampai.</h2>
        <p>Kirim daftar pesanan lewat WhatsApp. Sebutkan nama, jumlah, dan jam pengambilan, supaya makanan dan minuman bisa disiapkan mendekati jam itu.</p>
        <p class="fineprint">Harga minuman dan makanan di halaman ini diambil dari menu resmi kedai tahun 2022 dan bisa sudah berubah. Menu aslinya memakai satuan K, di sini ditulis lengkap. Harga dan ketersediaan makanan belum dikonfirmasi pemilik, tanyakan lewat WhatsApp sebelum pesan.</p>
        <div class="menu-cta__actions">
          <a class="btn" href="https://wa.me/6281339299699?text=Halo%20Konyu%2C%20saya%20mau%20pesan.">Pesan lewat WhatsApp</a>
          <a class="btn btn--ghost" href="kunjungi.html">Lihat lokasi dan jam</a>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div class="footer__grid">
        <div class="footer__brand">
          <span class="brand__name">Konyu</span>
          <span class="brand__sub">Coffee &amp; Space</span>
          <p class="footer__address">Jl. Catur Warga, Pejanggik, Kota Mataram, NTB 83126.</p>
        <div class="social" aria-label="Konyu di media sosial">
          <a class="social__btn" href="https://www.instagram.com/konyu.coffee/" aria-label="Instagram Konyu" rel="noopener">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg>
          </a>
          <a class="social__btn" href="https://wa.me/6281339299699?text=Halo%20Konyu%2C%20saya%20mau%20pesan." aria-label="WhatsApp Konyu" rel="noopener">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.7 13.6L3 21l4.5-1.2A9 9 0 1 0 12 3Z"/><path d="M8.6 8.4c.3-.6 1.2-.5 1.4.1l.6 1.4c.1.3 0 .6-.2.8l-.5.5c.7 1.4 1.8 2.5 3.2 3.2l.5-.5c.2-.2.5-.3.8-.2l1.4.6c.6.2.7 1.1.1 1.4-1.2.6-2.7.2-4-.7a11 11 0 0 1-3.6-3.6c-.8-1.3-.9-2.4.3-3Z" fill="currentColor" stroke="none"/></svg>
          </a>
          <a class="social__btn" href="https://www.google.com/maps/search/?api=1&amp;query=Konyu+Coffee+%26+Space+Mataram" aria-label="Konyu di Google Maps" rel="noopener">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 21s7-5.7 7-11a7 7 0 1 0-14 0c0 5.3 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/></svg>
          </a>
        </div>
        </div>

        <div class="footer__col">
          <h3>Halaman</h3>
          <ul>
            <li><a href="index.html">Beranda</a></li>
            <li><a href="menu.html">Menu</a></li>
            <li><a href="ruang.html">Ruang</a></li>
            <li><a href="kunjungi.html">Kunjungi</a></li>
          </ul>
        </div>

        <div class="footer__col">
          <h3>Kontak</h3>
          <ul>
            <li><a href="https://www.instagram.com/konyu.coffee/" rel="noopener">Instagram @konyu.coffee</a></li>
            <li><a href="https://wa.me/6281339299699?text=Halo%20Konyu%2C%20saya%20mau%20pesan.">WhatsApp</a></li>
            <li><a href="tel:+6281339299699">+62 813-3929-9699</a></li>
            <li>Buka setiap hari, mulai 08.00</li>
          </ul>
        </div>
      </div>

      <div class="footer__note">
        <p>Demo situs, bukan situs resmi Konyu. Foto produk diambil dari menu resmi Konyu 2022, foto ruang adalah ilustrasi. Data bertanda * berasal dari Google Maps atau artikel daring, termasuk jam tutup, belum dikonfirmasi pemilik.</p>
        <p>Dibuat sebagai contoh penawaran jasa pembuatan website, Desember 2026.</p>
      </div>
    </div>
  </footer>

  <a class="wa-fab" href="https://wa.me/6281339299699?text=Halo%20Konyu%2C%20saya%20mau%20pesan.">Pesan WhatsApp</a>

  <script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js" defer></script>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js" defer></script>
  <script src="assets/js/main.js" defer></script>
  <script src="assets/js/motion.js" defer></script>
</body>
</html>
"""

Path("menu.html").write_text(HTML)
print(f"menu.html ditulis, {len(MENU)} kategori, {sum(len(m[3]) for m in MENU)} item")
