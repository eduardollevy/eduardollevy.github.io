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
    if ("IntersectionObserver" in window) {
      var links = {};
      document.querySelectorAll(".nav-link").forEach(function (a) {
        links[a.getAttribute("href").slice(1)] = a;
      });
      if (links.inicio) links.inicio.classList.add("is-active");
      var navObs = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (en) {
            if (en.isIntersecting && links[en.target.id]) {
              Object.keys(links).forEach(function (k) {
                links[k].classList.remove("is-active");
              });
              links[en.target.id].classList.add("is-active");
            }
          });
        },
        { rootMargin: "-45% 0px -50% 0px" }
      );
      document.querySelectorAll("main section[id]").forEach(function (s) {
        navObs.observe(s);
      });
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
