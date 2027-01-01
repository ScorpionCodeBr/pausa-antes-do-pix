#!/usr/bin/env python3
"""Build the trilingual GitHub Pages site for Pausa Antes do Pix.

Reads docs/design.<lang>.md + MANIFESTO.<lang>.md + assets/scenarios.<lang>.json
and writes pt/index.html, en/index.html, es/index.html. Each page embeds:
the branching scam simulator, the 100%-local message checker and the MED
action card — all client-side. Elderly-first: large type, big buttons.
"""

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

WHY = {
    "pt": {
        "security_transfer": "Pede para você mover o dinheiro para uma 'conta segura'. Banco nenhum pede isso: dinheiro protegido não se transfere.",
        "relative_new_number": "Um 'parente' com número novo pedindo dinheiro é o golpe mais comum no WhatsApp. Ligue para o número antigo antes de qualquer pagamento.",
        "code_request": "Pede um código que chegou no seu celular. Esse código é a sua senha do momento: quem o tem, entra na sua conta.",
        "authority_impersonation": "Diz ser da central de segurança ou do Banco Central. O Banco Central não liga para clientes, e banco não resolve fraude por WhatsApp.",
        "urgency": "Pressa fabricada: 'agora', 'urgente', 'não desligue'. Golpe precisa de pressa; banco de verdade espera você conferir.",
        "secrecy": "Pede segredo. Quem pede sigilo sobre dinheiro quer impedir que alguém de fora perceba o golpe.",
        "threat_block": "Ameaça bloquear a conta ou fazer o dinheiro sumir. Ameaça é pressão, não procedimento bancário.",
        "prize_or_fee": "Prêmio que exige pagamento de taxa para ser liberado não existe: prêmio de verdade não cobra para ser entregue.",
        "suspicious_link": "Traz um link, ainda mais se encurtado. Banco não manda link para resolver problema de conta; abra o aplicativo oficial você mesmo.",
        "deposit_before_visit": "Imóvel barato que exige sinal antes de visitar é o golpe clássico do falso aluguel: o imóvel, em geral, nem é de quem anuncia.",
    },
    "en": {
        "security_transfer": "It asks you to move money to a 'safe account'. No bank ever asks that: protected money is never transferred.",
        "relative_new_number": "A 'relative' on a new number asking for money is the most common WhatsApp scam. Call the old number before paying anything.",
        "code_request": "It asks for a code sent to your phone. That code is your password of the moment: whoever has it, enters your account.",
        "authority_impersonation": "It claims to be the security desk or the central bank. Central banks do not call customers, and banks do not fix fraud over WhatsApp.",
        "urgency": "Manufactured hurry: 'now', 'urgent', 'do not hang up'. Scams need hurry; a real bank lets you check.",
        "secrecy": "It asks for secrecy. Whoever demands secrecy about money wants to stop an outsider from spotting the scam.",
        "threat_block": "It threatens to block the account or make the money vanish. A threat is pressure, not a banking procedure.",
        "prize_or_fee": "A prize that demands a fee to be released does not exist: a real prize never charges to be delivered.",
        "suspicious_link": "It carries a link, especially a shortened one. Banks do not send links to fix account problems; open the official app yourself.",
        "deposit_before_visit": "A cheap rental demanding a deposit before a visit is the classic fake-rental scam: the property usually is not the advertiser's.",
    },
    "es": {
        "security_transfer": "Pide que muevas el dinero a una 'cuenta segura'. Ningún banco pide eso: el dinero protegido no se transfiere.",
        "relative_new_number": "Un 'familiar' con número nuevo pidiendo dinero es la estafa más común en WhatsApp. Llama al número antiguo antes de pagar.",
        "code_request": "Pide un código que llegó a tu celular. Ese código es tu contraseña del momento: quien lo tiene, entra en tu cuenta.",
        "authority_impersonation": "Dice ser de la central de seguridad o del banco central. El banco central no llama a clientes, y el banco no resuelve fraudes por WhatsApp.",
        "urgency": "Prisa fabricada: 'ahora', 'urgente', 'no cuelgues'. La estafa necesita prisa; un banco real te deja verificar.",
        "secrecy": "Pide secreto. Quien exige secreto sobre dinero quiere impedir que alguien de fuera note la estafa.",
        "threat_block": "Amenaza con bloquear la cuenta o hacer desaparecer el dinero. Una amenaza es presión, no un procedimiento bancario.",
        "prize_or_fee": "Un premio que exige pagar una tarifa para liberarse no existe: un premio real nunca cobra para entregarse.",
        "suspicious_link": "Trae un enlace, más si es acortado. El banco no envía enlaces para resolver problemas de cuenta; abre tú mismo la app oficial.",
        "deposit_before_visit": "Un alquiler barato que exige seña antes de visitar es la clásica estafa del falso alquiler: el inmueble, en general, ni es del anunciante.",
    },
}

GUIDANCE = {
    "pt": {
        "high": "Muitos sinais de golpe. Pare, não pague e não clique: confira pelo canal oficial (número do verso do cartão ou aplicativo do banco aberto por você).",
        "medium": "Alguns sinais de atenção. Não tenha pressa: confirme por outro canal antes de qualquer pagamento ou clique.",
        "low": "Poucos sinais conhecidos nesta mensagem. Isso NÃO garante que ela seja verdadeira: na dúvida, confirme por um canal oficial.",
    },
    "en": {
        "high": "Many signs of a scam. Stop, do not pay and do not click: check through the official channel (number on the back of your card, or the bank app opened by you).",
        "medium": "Some warning signs. Do not hurry: confirm through another channel before any payment or click.",
        "low": "Few known signs in this message. That does NOT guarantee it is genuine: when in doubt, confirm through an official channel.",
    },
    "es": {
        "high": "Muchas señales de estafa. Detente, no pagues ni hagas clic: verifica por el canal oficial (número del reverso de la tarjeta o la app del banco abierta por ti).",
        "medium": "Algunas señales de atención. Sin prisa: confirma por otro canal antes de cualquier pago o clic.",
        "low": "Pocas señales conocidas en este mensaje. Eso NO garantiza que sea verdadera: ante la duda, confirma por un canal oficial.",
    },
}

SIM_LABELS = {
    "pt": {"training": "Histórias de treino, 100% inventadas. Erre aqui para não errar de verdade.",
           "good": "Boa escolha.", "bad": "Cuidado — era o golpe.",
           "next": "Continuar", "finish": "Ver o resultado", "again": "Voltar aos treinos",
           "listen": "Ouvir esta parte", "stop": "Parar a leitura", "options": "Suas opções:",
           "score": "Você fez as escolhas seguras em {safe} de {total} passos."},
    "en": {"training": "Training stories, 100% invented. Err here so you do not err for real.",
           "good": "Good choice.", "bad": "Careful — that was the scam.",
           "next": "Continue", "finish": "See the result", "again": "Back to the training stories",
           "listen": "Listen to this part", "stop": "Stop the reading", "options": "Your options:",
           "score": "You made the safe choices in {safe} of {total} steps."},
    "es": {"training": "Historias de entrenamiento, 100% inventadas. Equivócate aquí para no equivocarte de verdad.",
           "good": "Buena elección.", "bad": "Cuidado — era la estafa.",
           "next": "Continuar", "finish": "Ver el resultado", "again": "Volver a los entrenamientos",
           "listen": "Escuchar esta parte", "stop": "Detener la lectura", "options": "Tus opciones:",
           "score": "Hiciste las elecciones seguras en {safe} de {total} pasos."},
}

MED = {
    "pt": {
        "title": "Caiu no golpe? Cartão de ação do MED — faça já",
        "steps": [
            "<strong>Agora, no aplicativo do SEU banco:</strong> abra o Pix no extrato, conteste a transação e peça a abertura do <strong>MED</strong> (Mecanismo Especial de Devolução). Não espere amanhecer: o bloqueio depende das primeiras horas.",
            "<strong>Prazo limite: 80 dias</strong> da data do Pix para pedir o MED (Regulamento do Pix, Resolução BCB nº 1/2020). Depois disso, o mecanismo não se aplica mais.",
            "<strong>Guarde as provas:</strong> capturas da conversa, o número que ligou ou escreveu, o comprovante do Pix e o protocolo da contestação.",
            "<strong>Acompanhe:</strong> a análise das instituições leva até 7 dias; havendo saldo bloqueado e fraude confirmada, a devolução ocorre em até 11 dias da contestação. Desde fev/2026, o MED 2.0 rastreia também as contas seguintes.",
            "<strong>Se o banco negar ou não responder:</strong> reclame na ouvidoria do banco e, depois, no Banco Central (bcb.gov.br). Faça também boletim de ocorrência.",
            "<strong>Sem promessa falsa:</strong> o MED não garante devolução — ela depende de haver saldo nas contas rastreadas. Desconfie de quem cobrar para 'recuperar seu Pix': é o segundo golpe.",
        ],
    },
    "en": {
        "title": "Fell for it? MED action card — act now",
        "steps": [
            "<strong>Now, in YOUR bank's app:</strong> open the Pix in your statement, dispute the transaction and ask for the <strong>MED</strong> (Special Return Mechanism) to be opened. Do not wait for tomorrow: blocking depends on the first hours.",
            "<strong>Deadline: 80 days</strong> from the Pix date to request MED (Pix Regulation, BCB Resolution No. 1/2020). After that, the mechanism no longer applies.",
            "<strong>Save the evidence:</strong> screenshots of the chat, the number that called or wrote, the Pix receipt and the dispute protocol.",
            "<strong>Follow up:</strong> the institutions' analysis takes up to 7 days; with blocked balance and confirmed fraud, the return happens within 11 days of the dispute. Since Feb/2026, MED 2.0 also tracks the following accounts.",
            "<strong>If the bank denies or does not answer:</strong> complain to the bank's ombudsman and then to the Central Bank (bcb.gov.br). Also file a police report.",
            "<strong>No false promise:</strong> MED does not guarantee a return — it depends on balance existing in the tracked accounts. Distrust anyone charging to 'recover your Pix': that is the second scam.",
        ],
    },
    "es": {
        "title": "¿Caíste? Tarjeta de acción del MED — actúa ya",
        "steps": [
            "<strong>Ahora, en la app de TU banco:</strong> abre el Pix en el extracto, impugna la transacción y pide la apertura del <strong>MED</strong> (Mecanismo Especial de Devolución). No esperes a mañana: el bloqueo depende de las primeras horas.",
            "<strong>Plazo límite: 80 días</strong> desde la fecha del Pix para pedir el MED (Reglamento del Pix, Resolución BCB nº 1/2020). Después, el mecanismo ya no se aplica.",
            "<strong>Guarda las pruebas:</strong> capturas de la conversación, el número que llamó o escribió, el comprobante del Pix y el protocolo de la impugnación.",
            "<strong>Haz seguimiento:</strong> el análisis de las instituciones lleva hasta 7 días; habiendo saldo bloqueado y fraude confirmado, la devolución ocurre en hasta 11 días desde la impugnación. Desde feb/2026, el MED 2.0 rastrea también las cuentas siguientes.",
            "<strong>Si el banco niega o no responde:</strong> reclama a la defensoría del banco y, después, al Banco Central (bcb.gov.br). Haz también la denuncia policial.",
            "<strong>Sin promesa falsa:</strong> el MED no garantiza devolución — depende de que haya saldo en las cuentas rastreadas. Desconfía de quien cobre por 'recuperar tu Pix': es la segunda estafa.",
        ],
    },
}

LANGS = {
    "pt": dict(
        folder="pt", html_lang="pt-BR", paper="docs/design.pt-BR.md", manifesto="MANIFESTO.pt-BR.md",
        brand="PAUSA ANTES DO PIX",
        title="Pausa Antes do Pix — treine reconhecer o golpe, confira a mensagem, saiba agir",
        subtitle="Simulador de golpes, verificador de mensagens 100% no seu aparelho e o cartão de ação do MED — em letra grande e linguagem simples",
        open_note=("As ideias, a arquitetura e os métodos aqui publicados são abertos: "
                   "<strong>qualquer país, governo, órgão público ou regulador, instituição ou empresa pode "
                   "aplicá-los e implementá-los — no todo ou em parte, no que couber à sua competência e ao seu "
                   "ordenamento jurídico — adaptando-os à sua realidade, sem necessidade de autorização.</strong>"),
        sim_title="1 · Treine no simulador de golpes",
        checker_title="2 · Confira uma mensagem suspeita",
        checker_intro="Cole a mensagem que você recebeu. A análise acontece <strong>só nesta página, no seu aparelho</strong>: nada é enviado, nada fica gravado. O resultado mostra <strong>sinais</strong> de golpe — nunca um veredicto definitivo.",
        checker_placeholder="Cole aqui a mensagem suspeita…",
        checker_button="Conferir os sinais",
        checker_score="Sinais encontrados: {score} de 100 — faixa: {band}",
        bands={"high": "MUITOS SINAIS DE GOLPE", "medium": "ATENÇÃO", "low": "POUCOS SINAIS"},
        paper_label="O desenho completo — evidências, pesos, limites",
        med_pdf_file="med-card-pt.pdf",
        med_listen="Ouvir o cartão do MED", med_stop="Parar a leitura",
        med_pdf_label="Baixar o cartão do MED para a geladeira (PDF para imprimir)",
        footer="Pausa Antes do Pix · Código aberto sob AGPLv3 · Banco não pede Pix para proteger dinheiro.",
    ),
    "en": dict(
        folder="en", html_lang="en", paper="docs/design.md", manifesto="MANIFESTO.md",
        brand="PAUSA ANTES DO PIX",
        title="Pause Before the Pix — train to spot the scam, check the message, know how to act",
        subtitle="Scam simulator, a message checker that runs 100% on your device and the MED action card — in large type and plain language",
        open_note=("The ideas, architecture and methods published here are open: "
                   "<strong>any country, government, public body or regulator, institution or company may apply "
                   "and implement them — in whole or in part, as applicable to its competence and legal order — "
                   "adapting them to its own reality, without any need for authorization.</strong>"),
        sim_title="1 · Train in the scam simulator",
        checker_title="2 · Check a suspicious message",
        checker_intro="Paste the message you received. The analysis happens <strong>only on this page, on your device</strong>: nothing is sent, nothing is stored. The result shows <strong>signs</strong> of a scam — never a definitive verdict.",
        checker_placeholder="Paste the suspicious message here…",
        checker_button="Check the signs",
        checker_score="Signs found: {score} of 100 — band: {band}",
        bands={"high": "MANY SIGNS OF A SCAM", "medium": "ATTENTION", "low": "FEW SIGNS"},
        paper_label="The full design — evidence, weights, limits",
        med_pdf_file="med-card-en.pdf",
        med_listen="Listen to the MED card", med_stop="Stop the reading",
        med_pdf_label="Download the fridge-door MED card (printable PDF)",
        footer="Pausa Antes do Pix · Open source under AGPLv3 · Banks do not ask for a Pix to protect money.",
    ),
    "es": dict(
        folder="es", html_lang="es", paper="docs/design.es.md", manifesto="MANIFESTO.es.md",
        brand="PAUSA ANTES DO PIX",
        title="Pausa Antes del Pix — entrena reconocer la estafa, verifica el mensaje, sabe actuar",
        subtitle="Simulador de estafas, verificador de mensajes 100% en tu dispositivo y la tarjeta de acción del MED — en letra grande y lenguaje simple",
        open_note=("Las ideas, la arquitectura y los métodos aquí publicados son abiertos: "
                   "<strong>cualquier país, gobierno, órgano público o regulador, institución o empresa puede "
                   "aplicarlos e implementarlos — en todo o en parte, en lo que corresponda a su competencia y a "
                   "su ordenamiento jurídico — adaptándolos a su realidad, sin necesidad de autorización.</strong>"),
        sim_title="1 · Entrena en el simulador de estafas",
        checker_title="2 · Verifica un mensaje sospechoso",
        checker_intro="Pega el mensaje que recibiste. El análisis ocurre <strong>solo en esta página, en tu dispositivo</strong>: nada se envía, nada queda grabado. El resultado muestra <strong>señales</strong> de estafa — nunca un veredicto definitivo.",
        checker_placeholder="Pega aquí el mensaje sospechoso…",
        checker_button="Verificar las señales",
        checker_score="Señales encontradas: {score} de 100 — banda: {band}",
        bands={"high": "MUCHAS SEÑALES DE ESTAFA", "medium": "ATENCIÓN", "low": "POCAS SEÑALES"},
        paper_label="El diseño completo — evidencias, pesos, límites",
        med_pdf_file="med-card-es.pdf",
        med_listen="Escuchar la tarjeta del MED", med_stop="Detener la lectura",
        med_pdf_label="Descargar la tarjeta del MED para la nevera (PDF para imprimir)",
        footer="Pausa Antes do Pix · Código abierto bajo AGPLv3 · El banco no pide un Pix para proteger dinero.",
    ),
}


def inline(text):
    text = html.escape(text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\w)\*([^* \n][^*]*)\*(?!\w)", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def md_to_html(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i]); i += 1
            i += 1
            out.append("<pre>" + html.escape("\n".join(block)) + "</pre>")
            continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            thead = "".join(f"<th>{inline(c)}</th>" for c in header)
            tbody = "".join(
                "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f"<table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue
        if line.strip() == "---":
            out.append("<hr>"); i += 1; continue
        if line.startswith("> "):
            out.append(f"<blockquote><p>{inline(line[2:])}</p></blockquote>"); i += 1; continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.\s+", line))
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i])); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if line.strip():
            para = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(
                    r"^(#{1,4}\s|[-*]\s|\d+\.\s|>|```)", lines[i]):
                para.append(lines[i]); i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
            continue
        i += 1
    return "\n".join(out)


TEMPLATE = """<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{subtitle}">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <div class="brand">{brand}</div>
    <nav class="lang-switch" aria-label="Language">
      <a href="../pt/"{a_pt}>Português</a>
      <a href="../en/"{a_en}>English</a>
      <a href="../es/"{a_es}>Español</a>
    </nav>
  </div>
</header>
<section class="hero">
  <div class="hero-inner">
    <h1>{title}</h1>
    <p class="subtitle">{subtitle}</p>
    <div class="open-note"><p>{open_note}</p></div>
  </div>
</section>
<main>
<section class="tool">
  <h2>{sim_title}</h2>
  <div id="sim-root"></div>
</section>
<section class="tool">
  <h2>{checker_title}</h2>
  <p>{checker_intro}</p>
  <label class="big-label" for="checker-text">{checker_placeholder}</label>
  <textarea id="checker-text" rows="6"></textarea>
  <button id="checker-btn" type="button" class="big-btn">{checker_button}</button>
  <div id="checker-result" aria-live="polite"></div>
</section>
<section class="tool med-card">
  <h2>{med_title}</h2>
  <ol>{med_steps}</ol>
  <button id="med-listen" type="button" class="big-btn narrate-btn">{med_listen}</button>
  <button id="med-stop" type="button" class="big-btn narrate-stop">{med_stop}</button>
  <p><a class="big-btn" href="../assets/{med_pdf_file}" download>{med_pdf_label}</a></p>
</section>
<hr>
<p><strong>{paper_label}</strong></p>
{body}
</main>
<footer><div class="footer-inner"><span>{footer}</span><span>AGPLv3</span></div></footer>
<script>window.SCENARIOS = {scenarios_json};</script>
<script>window.SIM_LABELS = {labels_json};</script>
<script>window.CHECKER_WHY = {why_json};</script>
<script>window.CHECKER_GUIDANCE = {guidance_json};</script>
<script>window.CHECKER_BANDS = {bands_json};</script>
<script>window.CHECKER_SCORE_FMT = {score_fmt_json};</script>
<script src="../assets/narration.js"></script>
<script src="../assets/checker.js"></script>
<script src="../assets/simulator.js"></script>
<script>
document.getElementById("checker-btn").addEventListener("click", function () {{
  var text = document.getElementById("checker-text").value;
  var r = window.PausaChecker.check(text, window.CHECKER_WHY, window.CHECKER_GUIDANCE);
  var out = document.getElementById("checker-result");
  var h = "<p class='chk-score chk-" + r.band + "'>" +
    window.CHECKER_SCORE_FMT.replace("{{score}}", r.score)
      .replace("{{band}}", window.CHECKER_BANDS[r.band]) + "</p>";
  if (r.flags.length) {{
    h += "<ul>" + r.flags.map(function (f) {{
      return "<li><strong>+" + f.weight + "</strong> " + f.why + "</li>";
    }}).join("") + "</ul>";
  }}
  h += "<p class='chk-guidance'>" + r.guidance + "</p>";
  out.innerHTML = h;
}});
</script>
</body>
</html>
"""


def build():
    for key, cfg in LANGS.items():
        paper = (ROOT / cfg["paper"]).read_text(encoding="utf-8")
        manifesto = (ROOT / cfg["manifesto"]).read_text(encoding="utf-8")
        scenarios = (ROOT / f"assets/scenarios.{key}.json").read_text(encoding="utf-8")
        paper_body = paper.split("\n", 6)[-1] if paper.startswith("# ") else paper
        for marker in ("\n---\n\n# Part", "\n---\n\n# Parte"):
            if marker in paper_body:
                paper_body = paper_body.split(marker)[0]
        body = md_to_html(paper_body) + "\n<hr>\n" + md_to_html(manifesto)
        med = MED[key]
        page = TEMPLATE.format(
            html_lang=cfg["html_lang"], title=cfg["title"], subtitle=cfg["subtitle"],
            brand=cfg["brand"], open_note=cfg["open_note"], body=body, footer=cfg["footer"],
            sim_title=cfg["sim_title"], checker_title=cfg["checker_title"],
            checker_intro=cfg["checker_intro"], checker_placeholder=cfg["checker_placeholder"],
            checker_button=cfg["checker_button"],
            med_title=med["title"], med_pdf_file=cfg["med_pdf_file"], med_pdf_label=cfg["med_pdf_label"],
            med_listen=cfg["med_listen"], med_stop=cfg["med_stop"],
            med_steps="".join(f"<li>{s}</li>" for s in med["steps"]),
            paper_label=cfg["paper_label"],
            scenarios_json=scenarios.strip(),
            labels_json=json.dumps(SIM_LABELS[key], ensure_ascii=False),
            why_json=json.dumps(WHY[key], ensure_ascii=False),
            guidance_json=json.dumps(GUIDANCE[key], ensure_ascii=False),
            bands_json=json.dumps(cfg["bands"], ensure_ascii=False),
            score_fmt_json=json.dumps(cfg["checker_score"], ensure_ascii=False),
            a_pt=' class="active"' if key == "pt" else "",
            a_en=' class="active"' if key == "en" else "",
            a_es=' class="active"' if key == "es" else "",
        )
        dest = ROOT / cfg["folder"] / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
        print(f"built {dest.relative_to(ROOT)} ({len(page)} bytes)")
    root_index = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>PAUSA ANTES DO PIX</title>
<meta http-equiv="refresh" content="0; url=pt/">
<link rel="canonical" href="pt/">
</head>
<body>
<p><a href="pt/">Português</a> &middot; <a href="en/">English</a> &middot; <a href="es/">Español</a></p>
</body>
</html>
"""
    (ROOT / "index.html").write_text(root_index, encoding="utf-8")
    print("built index.html (redirect to pt/)")


if __name__ == "__main__":
    build()
