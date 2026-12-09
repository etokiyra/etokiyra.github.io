/* Kawori site behaviour: theme toggle, mobile navigation, no dependencies. */
(function () {
  "use strict";

  var root = document.documentElement;
  var themeKey = "kawori-theme";
  var media = window.matchMedia
    ? window.matchMedia("(prefers-color-scheme: dark)")
    : null;

  function storedTheme() {
    try {
      var value = window.localStorage.getItem(themeKey);
      return value === "light" || value === "dark" ? value : null;
    } catch (error) {
      return null;
    }
  }

  function effectiveTheme() {
    if (root.dataset.theme === "light" || root.dataset.theme === "dark") {
      return root.dataset.theme;
    }
    return media && media.matches ? "dark" : "light";
  }

  function syncThemeColor() {
    var color = effectiveTheme() === "dark" ? "#241a24" : "#f7f3ec";
    document.querySelectorAll('meta[name="theme-color"]').forEach(function (meta) {
      meta.setAttribute("content", color);
    });
  }

  function updateThemeButtons() {
    var current = effectiveTheme();
    var next = current === "dark" ? "light" : "dark";

    document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
      button.setAttribute("aria-label", "Switch to " + next + " theme");
      button.setAttribute("title", "Switch to " + next + " theme");
      button.setAttribute("aria-pressed", current === "dark" ? "true" : "false");
    });

    syncThemeColor();
  }

  document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
    button.addEventListener("click", function () {
      var next = effectiveTheme() === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try {
        window.localStorage.setItem(themeKey, next);
      } catch (error) {
        /* Private mode or storage disabled: the theme still applies. */
      }
      updateThemeButtons();
    });
  });

  if (media) {
    var onSchemeChange = function () {
      /* A manual choice wins; otherwise CSS follows the system. */
      if (!storedTheme()) {
        updateThemeButtons();
      }
    };
    if (typeof media.addEventListener === "function") {
      media.addEventListener("change", onSchemeChange);
    } else if (typeof media.addListener === "function") {
      media.addListener(onSchemeChange);
    }
  }

  updateThemeButtons();

  var navToggle = document.querySelector("[data-nav-toggle]");
  var nav = document.getElementById("site-nav");

  if (navToggle && nav) {
    function setNav(open) {
      nav.classList.toggle("is-open", open);
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      navToggle.setAttribute(
        "aria-label",
        open ? "Close navigation" : "Open navigation"
      );
    }

    navToggle.addEventListener("click", function () {
      setNav(!nav.classList.contains("is-open"));
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        setNav(false);
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setNav(false);
        navToggle.focus();
      }
    });

    document.addEventListener("click", function (event) {
      if (!nav.classList.contains("is-open")) {
        return;
      }
      if (!nav.contains(event.target) && !navToggle.contains(event.target)) {
        setNav(false);
      }
    });
  }
  /* Command blocks and long tables of contents can scroll. Give them a tab
     stop so keyboard users can reach the overflow instead of only a mouse. */
  function markScrollableRegions() {
    document.querySelectorAll("pre, .toc").forEach(function (el) {
      if (
        el.scrollWidth > el.clientWidth + 1 ||
        el.scrollHeight > el.clientHeight + 1
      ) {
        if (!el.hasAttribute("tabindex")) {
          el.setAttribute("tabindex", "0");
        }
      }
    });
  }

  markScrollableRegions();
  window.addEventListener("resize", markScrollableRegions);
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(markScrollableRegions);
  }
})();
