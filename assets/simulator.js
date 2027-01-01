/* Pausa Antes do Pix — branching scam simulator engine.
   Scenarios are fictional training stories (window.SCENARIOS, per language).
   Everything runs on this page; no answer leaves the device. */
(function () {
  var root = document.getElementById("sim-root");
  if (!root || !window.SCENARIOS) return;
  var L = window.SIM_LABELS;
  var state = { scenario: null, step: 0, safe: 0, total: 0 };

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }
  function clear() {
    if (window.PausaNarration) window.PausaNarration.stop();
    root.innerHTML = "";
  }

  /* Audio narration (F1): a big listen button that speaks the given text
     with the device's own voice, plus a stop button. Absent when the
     device has no voice — the training works the same without audio. */
  function addNarration(text) {
    if (!window.PausaNarration || !window.PausaNarration.supported) return;
    var b = el("button", "sim-choice narrate-btn", L.listen);
    b.type = "button";
    b.addEventListener("click", function () { window.PausaNarration.speak(text); });
    root.appendChild(b);
    var s = el("button", "sim-choice narrate-stop", L.stop);
    s.type = "button";
    s.addEventListener("click", function () { window.PausaNarration.stop(); });
    root.appendChild(s);
  }

  function menu() {
    clear(); state.scenario = null;
    root.appendChild(el("p", "sim-note", L.training));
    window.SCENARIOS.forEach(function (s, i) {
      var b = el("button", "sim-choice sim-scenario", s.title);
      b.type = "button";
      b.addEventListener("click", function () { start(i); });
      root.appendChild(b);
    });
  }
  function start(i) {
    state = { scenario: window.SCENARIOS[i], step: 0, safe: 0, total: 0 };
    show();
  }
  function show() {
    clear();
    var s = state.scenario, step = s.steps[state.step];
    root.appendChild(el("h3", null, s.title));
    root.appendChild(el("p", "sim-from", step.from));
    root.appendChild(el("p", "sim-msg", step.text));
    addNarration(s.title + ". " + step.from + ". " + step.text + " " +
      L.options + " " + step.choices.map(function (c) { return c.label; }).join(". "));
    step.choices.forEach(function (c) {
      var b = el("button", "sim-choice", c.label);
      b.type = "button";
      b.addEventListener("click", function () { choose(c); });
      root.appendChild(b);
    });
  }
  function choose(c) {
    state.total++;
    if (c.safe) state.safe++;
    clear();
    var s = state.scenario;
    root.appendChild(el("p", c.safe ? "sim-good" : "sim-bad", c.safe ? L.good : L.bad));
    root.appendChild(el("p", "sim-feedback", c.feedback));
    addNarration((c.safe ? L.good : L.bad) + " " + c.feedback);
    var last = state.step >= s.steps.length - 1;
    var b = el("button", "sim-choice", last ? L.finish : L.next);
    b.type = "button";
    b.addEventListener("click", function () {
      if (last) { end(); } else { state.step++; show(); }
    });
    root.appendChild(b);
  }
  function end() {
    clear();
    root.appendChild(el("h3", null, state.scenario.title));
    root.appendChild(el("p", "sim-score",
      L.score.replace("{safe}", state.safe).replace("{total}", state.total)));
    root.appendChild(el("p", "sim-feedback", state.scenario.lesson));
    addNarration(state.scenario.title + ". " +
      L.score.replace("{safe}", state.safe).replace("{total}", state.total) +
      " " + state.scenario.lesson);
    var b = el("button", "sim-choice", L.again);
    b.type = "button";
    b.addEventListener("click", menu);
    root.appendChild(b);
  }
  menu();
})();
