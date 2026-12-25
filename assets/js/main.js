(function () {
  var KEY = "intro-seen";
  var NAME = "Eduardo Levy";
  var root = document.documentElement;
  var seen = true;

  try {
    seen = sessionStorage.getItem(KEY) === "1";
  } catch (e) {}

  if (seen || (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches)) return;
  var screen = document.createElement("div");
  root.classList.add("intro");

  var safety = setTimeout(function () {
    root.classList.remove("intro");
    if (screen.parentNode) screen.remove();
  }, 4000);

  screen.className = "intro-screen";
  screen.setAttribute("aria-hidden", "true");
  var word = document.createElement("p");
  word.className = "intro-word";

  NAME.split("").forEach(function (ch, i) {
    var letter = document.createElement("span");
    letter.className = "intro-letter";
    letter.textContent = ch === " " ? " " : ch;
    letter.style.setProperty("--i", i);
    word.appendChild(letter);
  });

  var dot = document.createElement("span");
  dot.className = "intro-dot";
  dot.textContent = ".";
  word.appendChild(dot);
  screen.appendChild(word);
  root.appendChild(screen);

  screen.addEventListener("animationstart", function (ev) {
    if (ev.animationName === "intro-lift") root.classList.remove("intro");
  });

  screen.addEventListener("animationend", function (ev) {
    if (ev.animationName !== "intro-lift") return;
    screen.remove();
    clearTimeout(safety);
    try {
      sessionStorage.setItem(KEY, "1");
    } catch (e) {}
  });
})();

document.addEventListener("DOMContentLoaded", function () {
  (function () {
    var root = document.documentElement;
    var lang = root.lang.indexOf("pt") === 0 ? "pt" : "en";
    var toggle = document.querySelector("[data-theme-toggle]");
    function setTheme(theme) {
      root.setAttribute("data-theme", theme);
      document.querySelector('meta[name="theme-color"]').content = theme === "dark" ? "#0c0d11" : "#f4f2ec";
      if (toggle) toggle.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      try {
        localStorage.setItem("theme", theme);
      } catch (e) {}
    }
    if (toggle) {
      toggle.setAttribute("aria-pressed", root.getAttribute("data-theme") === "dark" ? "true" : "false");
      toggle.addEventListener("click", function () {
        setTheme(root.getAttribute("data-theme") === "dark" ? "light" : "dark");
      });
    }
    var greeting = document.querySelector("[data-greeting]");
    if (greeting) {
      var h = new Date().getHours();
      var words =
        lang === "pt"
          ? h < 5
            ? "Boa noite,"
            : h < 12
              ? "Bom dia,"
              : h < 18
                ? "Boa tarde,"
                : "Boa noite,"
          : h < 5
            ? "Good evening,"
            : h < 12
              ? "Good morning,"
              : h < 18
                ? "Good afternoon,"
                : "Good evening,";
      greeting.textContent = words;
    }
    var header = document.querySelector(".site-header");
    var sentinel = document.querySelector(".header-sentinel");
    if (header && sentinel && "IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        header.classList.toggle("is-floating", !entries[0].isIntersecting);
      }).observe(sentinel);
    }
    var marquee = document.querySelector("[data-marquee]");
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (marquee && !reduce) {
      var track = marquee.querySelector(".tools-track");
      var originals = Array.prototype.slice.call(track.children);
      marquee.classList.add("is-animated");
      var loopWidth = track.scrollWidth;
      var widest = Math.max(marquee.clientWidth, screen.width, screen.height);
      var copies = Math.ceil(widest / loopWidth) + 1;
      var frag = document.createDocumentFragment();
      for (var c = 0; c < copies; c++) {
        originals.forEach(function (item) {
          var copy = item.cloneNode(true);
          copy.setAttribute("aria-hidden", "true");
          frag.appendChild(copy);
        });
      }
      track.appendChild(frag);
      track.style.setProperty("--loop-width", loopWidth + "px");
      track.style.setProperty("--loop-duration", loopWidth / 30 + "s");
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (entries) {
          marquee.classList.toggle("is-offscreen", !entries[0].isIntersecting);
        }).observe(marquee);
      }
    }
    var nav = document.querySelector(".site-nav");
    if (nav) {
      var links = Array.prototype.slice.call(nav.querySelectorAll(".nav-link"));
      var pill = document.createElement("span");
      var active = links[0];
      var drag = null;
      var target = null;
      var idle = 0;
      var suppress = 0;
      pill.className = "nav-ind";
      nav.insertBefore(pill, nav.firstChild);
      var section = function (link) {
        return document.getElementById(link.getAttribute("href").slice(1));
      };
      var place = function () {
        pill.style.left = active.offsetLeft + "px";
        pill.style.width = active.offsetWidth + "px";
      };
      var placeNow = function () {
        pill.style.transition = "none";
        place();
        pill.getBoundingClientRect();
        pill.style.transition = "";
      };
      var mark = function (link) {
        active.classList.remove("is-active");
        active = link;
        active.classList.add("is-active");
        if (!nav.classList.contains("dragging")) place();
      };
      var atEnd = function () {
        return window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
      };
      var spy = function () {
        var current = links[0];
        links.forEach(function (link) {
          if (section(link).getBoundingClientRect().top <= window.innerHeight * 0.45) current = link;
        });
        if (atEnd() && window.scrollY > 0) current = links[links.length - 1];
        if (current !== active) mark(current);
      };
      var settle = function () {
        clearTimeout(idle);
        idle = setTimeout(function () {
          var gap = Math.abs(section(target).getBoundingClientRect().top - parseFloat(getComputedStyle(root).scrollPaddingTop));
          target = null;
          if (gap > 4 && !atEnd()) spy();
        }, 180);
      };
      active.classList.add("is-active");
      placeNow();
      spy();
      window.addEventListener("resize", placeNow);
      window.addEventListener(
        "scroll",
        function () {
          if (target) settle();
          else spy();
        },
        { passive: true }
      );
      nav.addEventListener("dragstart", function (ev) {
        ev.preventDefault();
      });
      nav.addEventListener("click", function (ev) {
        var link = ev.target.closest(".nav-link");
        if (ev.isTrusted && performance.now() < suppress) {
          ev.preventDefault();
          return;
        }
        if (!link) return;
        target = link;
        mark(link);
        settle();
      });
      nav.addEventListener("pointerdown", function (ev) {
        drag = null;
        if (ev.button > 0 || getComputedStyle(pill).display === "none") return;
        drag = { id: ev.pointerId, start: ev.clientX, x: ev.clientX, time: performance.now(), speed: 0, on: false, box: nav.getBoundingClientRect(), hot: null };
      });
      nav.addEventListener("pointermove", function (ev) {
        if (!drag || ev.pointerId !== drag.id) return;
        var now = performance.now();
        drag.speed = drag.speed * 0.6 + ((ev.clientX - drag.x) / Math.max(1, now - drag.time)) * 0.4;
        drag.x = ev.clientX;
        drag.time = now;
        if (!drag.on) {
          if (Math.abs(ev.clientX - drag.start) < 6) return;
          drag.on = true;
          try {
            nav.setPointerCapture(ev.pointerId);
          } catch (e) {}
          nav.classList.add("dragging");
        }
        var width = active.offsetWidth;
        var left = Math.min(links[links.length - 1].offsetLeft, Math.max(links[0].offsetLeft, ev.clientX - drag.box.left - width / 2));
        pill.style.left = left + "px";
        pill.style.width = width + "px";
        pill.style.transform = "scale(" + (1.12 + Math.min(0.22, Math.abs(drag.speed) * 0.12)) + ",1.14)";
        var near = links.reduce(function (a, b) {
          return Math.abs(b.offsetLeft - left) < Math.abs(a.offsetLeft - left) ? b : a;
        });
        if (near === drag.hot) return;
        if (drag.hot) drag.hot.classList.remove("is-hot");
        near.classList.add("is-hot");
        drag.hot = near;
        if (navigator.vibrate) navigator.vibrate(6);
      });
      var drop = function () {
        var done = drag;
        drag = null;
        if (!done || !done.on) return;
        nav.classList.remove("dragging");
        pill.style.transform = "";
        done.hot.classList.remove("is-hot");
        suppress = performance.now() + 400;
        if (done.hot === active) place();
        else done.hot.click();
      };
      nav.addEventListener("pointerup", drop);
      nav.addEventListener("pointercancel", drop);
    }
    if ("IntersectionObserver" in window) {
      var revObs = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (en) {
            if (en.isIntersecting) {
              en.target.classList.add("is-visible");
              revObs.unobserve(en.target);
            }
          });
        },
        { rootMargin: "0px 0px -8% 0px" }
      );
      document.querySelectorAll(".reveal").forEach(function (el) {
        revObs.observe(el);
      });
    } else {
      document.querySelectorAll(".reveal").forEach(function (el) {
        el.classList.add("is-visible");
      });
    }
    var mail = document.querySelector("[data-copy-email]");
    if (mail) {
      var label = mail.querySelector(".contact-email-label");
      var original = label.textContent;
      mail.addEventListener("click", function () {
        var address = mail.getAttribute("data-copy-email");
        var done = function () {
          label.textContent = lang === "pt" ? "E-mail copiado!" : "Email copied!";
          setTimeout(function () {
            label.textContent = original;
          }, 2200);
        };
        if (navigator.clipboard) {
          navigator.clipboard.writeText(address).then(done, function () {
            window.location.href = "mailto:" + address;
          });
        } else {
          window.location.href = "mailto:" + address;
        }
      });
    }
  })();
});
