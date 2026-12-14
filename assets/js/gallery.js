// Slider galeri: tombol, geser, keyboard, dan bilah kemajuan.
// Tanpa dependensi. Kalau JS mati, daftar foto tetap bisa digeser.

(function () {
  var sliders = document.querySelectorAll("[data-slider]");

  sliders.forEach(function (slider) {
    var viewport = slider.querySelector("[data-slider-viewport]");
    var slides = slider.querySelectorAll(".slider__slide");
    var prev = slider.querySelector("[data-slider-prev]");
    var next = slider.querySelector("[data-slider-next]");
    var bar = slider.querySelector("[data-slider-progress]");
    var count = slider.querySelector("[data-slider-count]");

    if (!viewport || !slides.length) {
      return;
    }

    var total = slides.length;
    var index = 0;

    if (bar) {
      bar.style.width = Math.max(100 / total, 8) + "%";
    }

    function step() {
      var first = slides[0].getBoundingClientRect().width;
      var gap = parseFloat(getComputedStyle(viewport).columnGap || "16") || 16;
      return first + gap;
    }

    function sync() {
      var size = step();
      var raw = size ? viewport.scrollLeft / size : 0;
      index = Math.max(0, Math.min(total - 1, Math.round(raw)));

      if (count) {
        count.textContent = index + 1 + " / " + total;
      }
      if (bar) {
        var span = bar.parentElement.getBoundingClientRect().width;
        var w = bar.getBoundingClientRect().width;
        bar.style.transform = "translateX(" + (index * w) + "px)";
        bar.dataset.ready = span ? "1" : "";
      }
      if (prev) {
        prev.disabled = viewport.scrollLeft <= 4;
      }
      if (next) {
        next.disabled = viewport.scrollLeft + viewport.clientWidth >= viewport.scrollWidth - 4;
      }
    }

    function go(delta) {
      viewport.scrollBy({ left: delta * step(), behavior: "smooth" });
    }

    if (prev) {
      prev.addEventListener("click", function () {
        go(-1);
      });
    }
    if (next) {
      next.addEventListener("click", function () {
        go(1);
      });
    }

    viewport.addEventListener("scroll", function () {
      window.requestAnimationFrame(sync);
    }, { passive: true });

    viewport.addEventListener("keydown", function (event) {
      if (event.key === "ArrowRight") {
        event.preventDefault();
        go(1);
      } else if (event.key === "ArrowLeft") {
        event.preventDefault();
        go(-1);
      }
    });

    // Geser dengan mouse, karena scroll horizontal bawaan hanya jalan di trackpad.
    var dragging = false;
    var startX = 0;
    var startScroll = 0;

    viewport.addEventListener("pointerdown", function (event) {
      if (event.pointerType !== "mouse") {
        return;
      }
      dragging = true;
      startX = event.clientX;
      startScroll = viewport.scrollLeft;
      viewport.setPointerCapture(event.pointerId);
      viewport.style.cursor = "grabbing";
    });

    viewport.addEventListener("pointermove", function (event) {
      if (!dragging) {
        return;
      }
      viewport.scrollLeft = startScroll - (event.clientX - startX);
    });

    ["pointerup", "pointercancel", "pointerleave"].forEach(function (name) {
      viewport.addEventListener(name, function () {
        if (!dragging) {
          return;
        }
        dragging = false;
        viewport.style.cursor = "";
        go(Math.round((viewport.scrollLeft - startScroll) / step()));
      });
    });

    window.addEventListener("resize", sync);
    sync();
  });
})();
