// Abertura com o nome: uma vez por aba, e só para quem não pediu menos movimento no sistema.
// Roda no <head> sem defer, para a página não piscar antes da abertura.
(function () {
  var KEY = "intro-seen";
  var NAME = "Eduardo Levy";
  var root = document.documentElement;
  var seen = true;
  try { seen = sessionStorage.getItem(KEY) === "1"; } catch (e) {}
  if (seen || (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches)) return;

  var screen = document.createElement("div");
  root.classList.add("intro");
  // Se algo falhar no meio, a página nunca fica escondida.
  var safety = setTimeout(function () { root.classList.remove("intro"); if (screen.parentNode) screen.remove(); }, 4000);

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
    try { sessionStorage.setItem(KEY, "1"); } catch (e) {}
  });
})();
