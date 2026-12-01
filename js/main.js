(function () {
  var THEME_KEY = "diego-medina-theme";
  var root = document.documentElement;
  var themeToggle = document.getElementById("theme-toggle");
  var navToggle = document.getElementById("nav-toggle");
  var nav = document.getElementById("nav-principal");
  var toast = document.getElementById("toast");
  var toastTimer;

  function currentTheme() {
    return root.getAttribute("data-theme") === "light" ? "light" : "dark";
  }

  function applyTheme(theme) {
    var next = theme === "light" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try {
      localStorage.setItem(THEME_KEY, next);
    } catch (e) {
      /* persistencia opcional */
    }
    var isDark = next === "dark";
    if (themeToggle) {
      themeToggle.setAttribute("aria-pressed", String(isDark));
      themeToggle.setAttribute(
        "aria-label",
        isDark ? "Cambiar a tema claro" : "Cambiar a tema oscuro"
      );
      var label = themeToggle.querySelector("[data-theme-label]");
      if (label) {
        label.textContent = isDark ? "Tema oscuro activo" : "Tema claro activo";
      }
    }
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) {
      meta.setAttribute("content", isDark ? "#070d18" : "#f3f6fb");
    }
  }

  var requested = new URLSearchParams(window.location.search).get("theme");
  if (requested === "light" || requested === "dark") {
    applyTheme(requested);
  } else {
    applyTheme(currentTheme());
  }

  if (themeToggle) {
    themeToggle.addEventListener("click", function () {
      applyTheme(currentTheme() === "dark" ? "light" : "dark");
    });
  }

  function setNav(open) {
    if (!nav || !navToggle) return;
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("nav-open", open);
    navToggle.setAttribute("aria-expanded", String(open));
    navToggle.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
  }

  if (navToggle && nav) {
    navToggle.addEventListener("click", function () {
      setNav(!nav.classList.contains("is-open"));
    });
    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        setNav(false);
      });
    });
  }

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") setNav(false);
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth > 760) setNav(false);
  });

  function showToast(message) {
    if (!toast) return;
    toast.hidden = false;
    toast.textContent = message;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () {
      toast.hidden = true;
    }, 3200);
  }

  document.querySelectorAll(".is-placeholder").forEach(function (el) {
    el.addEventListener("click", function (event) {
      event.preventDefault();
      showToast("Falta completar este dato. Buscá [COMPLETAR] en la página o en el README.");
    });
  });

  var sectionIds = [
    "inicio",
    "sobre-mi",
    "formacion",
    "proyectos",
    "curriculum",
    "contacto",
  ];
  var navLinks = sectionIds
    .map(function (id) {
      return document.querySelector('.site-nav a[href="#' + id + '"]');
    })
    .filter(Boolean);

  var header = document.querySelector(".site-header");

  function updateSpy() {
    var offset = (header ? header.offsetHeight : 68) + 12;
    var current = sectionIds[0];
    sectionIds.forEach(function (id) {
      var node = document.getElementById(id);
      if (node && node.getBoundingClientRect().top - offset <= 0) {
        current = id;
      }
    });
    navLinks.forEach(function (link) {
      var active = link.getAttribute("href") === "#" + current;
      if (active) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    });
  }

  updateSpy();
  window.addEventListener("scroll", updateSpy, { passive: true });
})();
