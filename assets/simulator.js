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
  function clear() { root.innerHTML = ""; }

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
    var b = el("button", "sim-choice", L.again);
    b.type = "button";
    b.addEventListener("click", menu);
    root.appendChild(b);
  }
  menu();
})();
