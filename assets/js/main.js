(function () {
  var root = document.documentElement;
  var lang = root.lang.indexOf("pt") === 0 ? "pt" : "en";

  // Tema claro e escuro: guarda a escolha da pessoa neste navegador.
  var toggle = document.querySelector("[data-theme-toggle]");
  function setTheme(theme) {
    root.setAttribute("data-theme", theme);
    if (toggle) toggle.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    try { localStorage.setItem("theme", theme); } catch (e) {}
  }
  if (toggle) {
    toggle.setAttribute("aria-pressed", root.getAttribute("data-theme") === "dark" ? "true" : "false");
    toggle.addEventListener("click", function () {
      setTheme(root.getAttribute("data-theme") === "dark" ? "light" : "dark");
    });
  }

  // Saudação conforme a hora do dia.
  var greeting = document.querySelector("[data-greeting]");
  if (greeting) {
    var h = new Date().getHours();
    var words = lang === "pt"
      ? (h < 5 ? "Boa noite," : h < 12 ? "Bom dia," : h < 18 ? "Boa tarde," : "Boa noite,")
      : (h < 5 ? "Good evening," : h < 12 ? "Good morning," : h < 18 ? "Good afternoon," : "Good evening,");
    greeting.textContent = words;
  }

  // Linha embaixo do cabeçalho depois que a página rola.
  var header = document.querySelector(".site-header");
  function onScroll() { if (header) header.classList.toggle("is-scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Faixa de ferramentas: duplica a lista para o giro não ter emenda.
  var track = document.querySelector(".tools-track");
  if (track) {
    Array.prototype.slice.call(track.children).forEach(function (li) {
      var copy = li.cloneNode(true);
      copy.setAttribute("aria-hidden", "true");
      track.appendChild(copy);
    });
  }

  if ("IntersectionObserver" in window) {
    // Marca no menu a seção que está na tela.
    var links = {};
    document.querySelectorAll(".nav-link").forEach(function (a) { links[a.getAttribute("href").slice(1)] = a; });
    var navObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && links[en.target.id]) {
          Object.keys(links).forEach(function (k) { links[k].classList.remove("is-active"); });
          links[en.target.id].classList.add("is-active");
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    document.querySelectorAll("main section[id]").forEach(function (s) { navObs.observe(s); });

    // Blocos aparecem com suavidade ao entrar na tela.
    var revObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); revObs.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    document.querySelectorAll(".reveal").forEach(function (el) { revObs.observe(el); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("is-visible"); });
  }

  // Botão do e-mail: copia o endereço e avisa.
  var mail = document.querySelector("[data-copy-email]");
  if (mail) {
    var label = mail.querySelector(".contact-email-label");
    var original = label.textContent;
    mail.addEventListener("click", function () {
      var address = mail.getAttribute("data-copy-email");
      var done = function () {
        label.textContent = lang === "pt" ? "E-mail copiado!" : "Email copied!";
        setTimeout(function () { label.textContent = original; }, 2200);
      };
      if (navigator.clipboard) {
        navigator.clipboard.writeText(address).then(done, function () { window.location.href = "mailto:" + address; });
      } else {
        window.location.href = "mailto:" + address;
      }
    });
  }
})();
