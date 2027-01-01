/* Pausa Antes do Pix — audio narration (F1).
   Narration uses the voice already on the visitor's device (Web Speech API):
   the text is spoken locally, nothing is recorded, nothing is sent anywhere,
   and no audio file is downloaded. If the device has no voice, the listen
   buttons simply do not appear and everything else keeps working. */
(function () {
  var supported = "speechSynthesis" in window && "SpeechSynthesisUtterance" in window;

  function speak(text) {
    if (!supported || !text) return false;
    window.speechSynthesis.cancel();
    var u = new SpeechSynthesisUtterance(text);
    u.lang = document.documentElement.lang || "pt-BR";
    u.rate = 0.95; /* a little slower: elderly-first */
    u.pitch = 1;
    window.speechSynthesis.speak(u);
    return true;
  }
  function stop() {
    if (supported) window.speechSynthesis.cancel();
  }

  window.PausaNarration = { speak: speak, stop: stop, supported: supported };

  function wireMedCard() {
    var listen = document.getElementById("med-listen");
    var stopBtn = document.getElementById("med-stop");
    if (!listen && !stopBtn) return;
    if (!supported) {
      if (listen) listen.style.display = "none";
      if (stopBtn) stopBtn.style.display = "none";
      return;
    }
    if (listen) {
      listen.addEventListener("click", function () {
        var title = document.querySelector(".med-card h2");
        var parts = [];
        if (title) parts.push(title.textContent);
        document.querySelectorAll(".med-card li").forEach(function (li) {
          parts.push(li.textContent);
        });
        speak(parts.join(" "));
      });
    }
    if (stopBtn) stopBtn.addEventListener("click", stop);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", wireMedCard);
  } else {
    wireMedCard();
  }
  window.addEventListener("beforeunload", stop);
})();
