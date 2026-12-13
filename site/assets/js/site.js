/* Kawori site behaviour.
   Theme toggle, grouped navigation, documentation TOC, code copy buttons and
   the wiki index filter. No dependencies. */
(function () {
  "use strict";

  var root = document.documentElement;
  var themeKey = "kawori-theme";
  var media = window.matchMedia
    ? window.matchMedia("(prefers-color-scheme: dark)")
    : null;

  /* Theme ------------------------------------------------------------- */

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

  /* Navigation -------------------------------------------------------- */

  var navToggle = document.querySelector("[data-nav-toggle]");
  var nav = document.getElementById("site-nav");
  var header = document.querySelector(".site-header");
  var navGroups = nav ? Array.prototype.slice.call(nav.querySelectorAll(".nav-group")) : [];
  var desktopNav = window.matchMedia
    ? window.matchMedia("(min-width: 1025px)")
    : null;

  navGroups.forEach(function (group) {
    if (group.querySelector("[aria-current]")) {
      group.classList.add("is-current");
    }
  });

  function closeGroups(except) {
    navGroups.forEach(function (group) {
      if (group !== except) {
        group.removeAttribute("open");
      }
    });
  }

  function setNav(open) {
    if (!navToggle || !nav) {
      return;
    }
    nav.classList.toggle("is-open", open);
    navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    navToggle.setAttribute(
      "aria-label",
      open ? "Close navigation" : "Open navigation"
    );
    document.body.classList.toggle("nav-open", open && !isDesktop());
    if (!open) {
      closeGroups(null);
    } else if (!isDesktop()) {
      var firstItem = nav.querySelector("a, summary");
      if (firstItem) {
        firstItem.focus({ preventScroll: true });
      }
    }
  }

  function isDesktop() {
    return desktopNav ? desktopNav.matches : window.innerWidth > 1024;
  }

  if (navToggle && nav) {
    navToggle.addEventListener("click", function () {
      setNav(!nav.classList.contains("is-open"));
    });

    nav.addEventListener("click", function (event) {
      var link = event.target.closest("a");
      if (link) {
        setNav(false);
      }
    });

    navGroups.forEach(function (group) {
      group.addEventListener("toggle", function () {
        if (group.open) {
          closeGroups(group);
        }
      });
    });

    document.addEventListener("keydown", function (event) {
      if (event.key !== "Escape") {
        return;
      }
      if (nav.classList.contains("is-open")) {
        setNav(false);
        navToggle.focus({ preventScroll: true });
      }
      navGroups.forEach(function (group) {
        group.removeAttribute("open");
      });
    });

    document.addEventListener("click", function (event) {
      if (nav.classList.contains("is-open")) {
        if (!nav.contains(event.target) && !navToggle.contains(event.target)) {
          setNav(false);
        }
        return;
      }
      navGroups.forEach(function (group) {
        if (group.open && !group.contains(event.target)) {
          group.removeAttribute("open");
        }
      });
    });

    if (desktopNav && typeof desktopNav.addEventListener === "function") {
      desktopNav.addEventListener("change", function () {
        if (isDesktop()) {
          setNav(false);
          document.body.classList.remove("nav-open");
        }
      });
    }
  }

  /* Documentation table of contents ---------------------------------- */

  function setupToc() {
    var toc = document.querySelector(".toc");
    if (!toc) {
      return;
    }

    var list = toc.querySelector("ul");
    if (!list) {
      return;
    }

    var toggle = toc.querySelector(".toc-toggle");
    if (!toggle) {
      var listId = list.id || "toc-list";
      list.id = listId;
      toggle = document.createElement("button");
      toggle.className = "toc-toggle";
      toggle.type = "button";
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-controls", listId);
      toggle.innerHTML =
        '<span>On this page</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
      toc.insertBefore(toggle, list);
      toggle.addEventListener("click", function () {
        var open = !toc.classList.contains("is-open");
        toc.classList.toggle("is-open", open);
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }

    function applyTocMode() {
      var collapsible = window.innerWidth <= 900;
      toc.classList.toggle("is-collapsible", collapsible);
      if (!collapsible) {
        toc.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    }

    applyTocMode();
    window.addEventListener("resize", applyTocMode);

    var links = Array.prototype.slice.call(toc.querySelectorAll('a[href^="#"]'));
    var targets = links
      .map(function (link) {
        var id = link.getAttribute("href").slice(1);
        var heading = document.getElementById(id);
        return heading ? { link: link, heading: heading } : null;
      })
      .filter(Boolean);

    if (!targets.length) {
      return;
    }

    var ticking = false;

    function updateCurrent() {
      ticking = false;
      var offset = (parseInt(getComputedStyle(root).getPropertyValue("--header-h"), 10) || 68) + 32;
      var active = targets[0];
      targets.forEach(function (item) {
        if (item.heading.getBoundingClientRect().top <= offset) {
          active = item;
        }
      });

      targets.forEach(function (item) {
        if (item === active) {
          item.link.setAttribute("aria-current", "location");
        } else {
          item.link.removeAttribute("aria-current");
        }
      });
    }

    function requestUpdate() {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updateCurrent);
      }
    }

    window.addEventListener("scroll", requestUpdate, { passive: true });
    window.addEventListener("resize", requestUpdate);
    updateCurrent();
  }

  setupToc();

  /* Copy code blocks -------------------------------------------------- */

  var copyStatus = document.createElement("p");
  copyStatus.className = "copy-status";
  copyStatus.setAttribute("role", "status");
  copyStatus.setAttribute("aria-live", "polite");
  document.body.appendChild(copyStatus);

  function legacyCopy(text) {
    var area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.top = "-1000px";
    document.body.appendChild(area);
    area.select();
    var copied = false;
    try {
      copied = document.execCommand("copy");
    } catch (error) {
      copied = false;
    }
    document.body.removeChild(area);
    return copied;
  }

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return Promise.resolve(legacyCopy(text) ? undefined : Promise.reject());
  }

  Array.prototype.slice.call(document.querySelectorAll("pre")).forEach(function (pre) {
    var code = pre.querySelector("code");
    if (!code || !code.textContent.trim()) {
      return;
    }
    var button = document.createElement("button");
    button.className = "copy-button";
    button.type = "button";
    button.textContent = "Copy";
    button.setAttribute("aria-label", "Copy code to clipboard");
    pre.appendChild(button);

    button.addEventListener("click", function () {
      var text = code.textContent.replace(/\s+$/, "");
      copyText(text).then(
        function () {
          button.textContent = "Copied";
          button.setAttribute("aria-label", "Copied to clipboard");
          button.classList.add("is-copied");
          copyStatus.textContent = "Code copied to clipboard.";
          window.setTimeout(function () {
            button.textContent = "Copy";
            button.setAttribute("aria-label", "Copy code to clipboard");
            button.classList.remove("is-copied");
          }, 2000);
        },
        function () {
          button.textContent = "Select";
          copyStatus.textContent =
            "Copying was blocked. Select the code and copy it manually.";
          window.setTimeout(function () {
            button.textContent = "Copy";
          }, 2000);
        }
      );
    });
  });

  /* Wiki index filter ------------------------------------------------- */

  var filter = document.querySelector("[data-doc-filter]");
  if (filter) {
    var items = Array.prototype.slice.call(
      document.querySelectorAll(".link-list li")
    );
    var sections = Array.prototype.slice.call(
      document.querySelectorAll(".doc-columns section")
    );
    var status = document.querySelector("[data-doc-filter-status]");
    var empty = document.querySelector("[data-doc-empty]");

    function filterDocs() {
      var query = filter.value.trim().toLowerCase();
      var shown = 0;

      items.forEach(function (item) {
        var match = !query || item.textContent.toLowerCase().indexOf(query) !== -1;
        item.classList.toggle("is-filtered", !match);
        if (match) {
          shown += 1;
        }
      });

      sections.forEach(function (section) {
        var visible = section.querySelectorAll(".link-list li:not(.is-filtered)").length;
        section.hidden = query !== "" && visible === 0;
      });

      if (status) {
        status.textContent =
          query === ""
            ? items.length + " entries"
            : shown + " of " + items.length + " entries match";
      }
      if (empty) {
        empty.classList.toggle("is-visible", shown === 0);
      }
    }

    filter.addEventListener("input", filterDocs);
    filterDocs();
  }

  /* Scrollable regions ------------------------------------------------ */

  function markScrollableRegions() {
    document.querySelectorAll("pre, .toc, .table-wrap").forEach(function (el) {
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
