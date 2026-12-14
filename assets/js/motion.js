// Gerak halaman: reveal saat scroll, parallax ringan, entrance hero.
// Butuh GSAP dari CDN. Kalau GSAP tidak ada atau user minta gerak dikurangi,
// semua konten tampil biasa tanpa animasi.

(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var gsap = window.gsap;

  if (reduce || !gsap) {
    return;
  }

  var ScrollTrigger = window.ScrollTrigger;
  var root = document.documentElement;

  if (ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
  }

  root.classList.add("has-motion");

  function revealAll() {
    document.querySelectorAll("[data-reveal]").forEach(function (el) {
      el.classList.add("is-in");
      el.style.opacity = "1";
      el.style.transform = "none";
    });
  }

  // Kalau ScrollTrigger gagal, jangan biarkan konten tersembunyi.
  if (!ScrollTrigger) {
    revealAll();
  } else {
    document.querySelectorAll("[data-reveal]").forEach(function (el) {
      gsap.to(el, {
        opacity: 1,
        y: 0,
        duration: 0.7,
        ease: "power2.out",
        scrollTrigger: { trigger: el, start: "top 88%", once: true },
        onStart: function () {
          el.classList.add("is-in");
        },
      });
    });

    document.querySelectorAll("[data-parallax]").forEach(function (el) {
      var amount = parseFloat(el.getAttribute("data-parallax")) || 8;
      gsap.fromTo(
        el,
        { yPercent: -amount },
        {
          yPercent: amount,
          ease: "none",
          scrollTrigger: {
            trigger: el.closest(".band") || el,
            start: "top bottom",
            end: "bottom top",
            scrub: true,
          },
        }
      );
    });
  }

  var heroMedia = document.querySelector("[data-hero-media]");
  if (heroMedia) {
    gsap.fromTo(
      heroMedia,
      { clipPath: "inset(0 0 100% 0)" },
      { clipPath: "inset(0 0 0% 0)", duration: 1.1, ease: "power3.out", delay: 0.1 }
    );
  }

  var heroLines = document.querySelectorAll("[data-hero-line]");
  if (heroLines.length) {
    gsap.from(heroLines, {
      yPercent: 110,
      duration: 0.9,
      ease: "power3.out",
      stagger: 0.08,
      delay: 0.05,
    });
  }

  window.addEventListener("load", function () {
    if (ScrollTrigger) {
      ScrollTrigger.refresh();
    }
  });
})();
