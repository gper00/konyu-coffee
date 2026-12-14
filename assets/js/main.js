// Konyu: menu seluler saja. Tanpa build step, tanpa dependensi.

(function () {
  var toggle = document.querySelector(".nav-toggle");
  var panel = document.getElementById("mobile-nav");

  if (!toggle || !panel) {
    return;
  }

  function setOpen(open) {
    toggle.setAttribute("aria-expanded", String(open));
    panel.setAttribute("data-open", String(open));
    toggle.textContent = open ? "Tutup" : "Menu";
  }

  toggle.addEventListener("click", function () {
    setOpen(toggle.getAttribute("aria-expanded") !== "true");
  });

  panel.addEventListener("click", function (event) {
    if (event.target.closest("a")) {
      setOpen(false);
    }
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && panel.getAttribute("data-open") === "true") {
      setOpen(false);
      toggle.focus();
    }
  });
})();

// Kategori menu: tandai chip yang sedang dibaca.

(function () {
  var nav = document.querySelector(".menu-nav");
  var chips = nav ? Array.prototype.slice.call(nav.querySelectorAll(".chip")) : [];
  var sections = chips
    .map(function (chip) {
      return document.querySelector(chip.getAttribute("href"));
    })
    .filter(Boolean);

  if (!sections.length) {
    return;
  }

  function setActive(id) {
    chips.forEach(function (chip) {
      var on = chip.getAttribute("href") === "#" + id;
      if (on) {
        chip.setAttribute("aria-current", "true");
      } else {
        chip.removeAttribute("aria-current");
      }
    });
  }

  if (!("IntersectionObserver" in window)) {
    return;
  }

  var seen = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          setActive(entry.target.id);
          var chip = nav.querySelector('.chip[href="#' + entry.target.id + '"]');
          if (chip && nav.scrollWidth > nav.clientWidth) {
            chip.scrollIntoView({ block: "nearest", inline: "center" });
          }
        }
      });
    },
    { rootMargin: "-45% 0px -50% 0px" }
  );

  sections.forEach(function (section) {
    seen.observe(section);
  });
})();
