/* Pausa Antes do Pix — message risk checker. 100% local: this file only
   reads the textarea on this page. Nothing is sent anywhere.
   Mirrors the tested Python reference implementation (src/pausa_pix/risk.py).
   It reports SIGNS of a scam — never a definitive verdict. */
(function () {
  var PATTERNS = [
    { id: "security_transfer", weight: 30, re: [/pix de segurança/i, /conta segura/i, /transferir (o|seu) dinheiro para (proteger|seguran)/i, /devolvemos (o valor|depois|em seguida)/i, /safe account/i, /security pix/i, /cuenta segura/i, /proteger tu dinero/i] },
    { id: "relative_new_number", weight: 25, re: [/troquei de número/i, /(esse|este) é meu novo número/i, /novo número/i, /preciso (de )?(um )?pix/i, /paga (isso|esse boleto) (pra|para) mim/i, /new number/i, /this is my new number/i, /cambié de número/i, /nuevo número/i] },
    { id: "code_request", weight: 25, re: [/(me )?(passa|passar|envia|manda|informe|digite) o código/i, /código (que chegou|de verifica|do sms|por sms)/i, /seu token/i, /share the code/i, /code (that|you received)/i, /pásame el código/i, /código que (te )?llegó/i] },
    { id: "authority_impersonation", weight: 20, re: [/central de segurança/i, /departamento de fraude/i, /banco central/i, /central do (seu )?banco/i, /gerente do seu banco/i, /fraud department/i, /security department/i, /central de seguridad/i] },
    { id: "urgency", weight: 20, re: [/\burgente\b/i, /agora mesmo/i, /imediatamente/i, /não desligue/i, /em \d+ minutos/i, /urgent/i, /right now/i, /immediately/i, /do not hang up/i, /ahora mismo/i, /no cuelgues/i] },
    { id: "secrecy", weight: 18, re: [/não conte/i, /não fale (para|pra) ninguém/i, /em sigilo/i, /entre nós/i, /don'?t tell/i, /tell no one/i, /keep (this|it) secret/i, /no (le )?digas/i, /no cuentes/i, /en secreto/i] },
    { id: "threat_block", weight: 15, re: [/conta será (bloqueada|cancelada|encerrada)/i, /vai perder (o|seu) dinheiro/i, /seu dinheiro vai sumir/i, /account will be (blocked|cancelled|closed)/i, /you will lose your money/i, /cuenta será (bloqueada|cancelada)/i, /vas a perder tu dinero/i] },
    { id: "prize_or_fee", weight: 15, re: [/você ganhou/i, /prêmio (de|no valor)/i, /taxa para liberar/i, /pague (a )?taxa/i, /you (have )?won/i, /prize/i, /fee to release/i, /ganaste/i, /premio/i, /tarifa para liberar/i] },
    { id: "suspicious_link", weight: 12, re: [/https?:\/\/\S+/i, /\b(bit\.ly|tinyurl|encurtador|t\.co|rb\.gy)\/\S*/i, /(clique|acesse) (no|o) link/i, /click (the )?link/i, /haz clic en el enlace/i] },
    { id: "deposit_before_visit", weight: 15, re: [/sem fiador/i, /chaves mediante/i, /(sinal|deposito|depósito) (antes|para) (visitar|ver o imóvel)/i, /no guarantor/i, /deposit before (visiting|viewing)/i, /sin fiador/i, /seña antes de visitar/i] }
  ];
  function band(score) { return score >= 55 ? "high" : score >= 25 ? "medium" : "low"; }
  window.PausaChecker = {
    check: function (text, why, guidance) {
      var t = (text || "").toLowerCase(), flags = [], score = 0, i, j;
      for (i = 0; i < PATTERNS.length; i++) {
        for (j = 0; j < PATTERNS[i].re.length; j++) {
          if (PATTERNS[i].re[j].test(t)) {
            flags.push({ id: PATTERNS[i].id, weight: PATTERNS[i].weight, why: why[PATTERNS[i].id] || "" });
            score += PATTERNS[i].weight; break;
          }
        }
      }
      score = Math.min(score, 100);
      var b = band(score);
      return { score: score, band: b, flags: flags, guidance: guidance[b] };
    }
  };
})();
