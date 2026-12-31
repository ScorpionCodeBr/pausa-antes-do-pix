"""Reference implementation of the Pausa Antes do Pix message risk checker.

The same documented red-flag patterns run in the browser (assets/checker.js)
so that nothing ever leaves the user's device. This Python implementation is
the reference: it is the one covered by tests, and the JavaScript mirrors it.

The checker reports SIGNS of a scam. It never issues a definitive verdict:
a high score means "stop and verify through an official channel", not
"this is certainly a scam", and a low score never means "this is safe".
"""

import re

VERSION = "0.1.0"

# Each pattern: id, weight (points), regexes, plain-language explanation
# per language. Weights are documented in docs/design.*.md.
PATTERNS = [
    {
        "id": "security_transfer",
        "weight": 30,
        "regexes": [
            r"pix de seguran[çc]a", r"conta segura", r"transferir (o|seu) dinheiro para (proteger|seguran)",
            r"devolvemos (o valor|depois|em seguida)", r"safe account", r"security pix",
            r"cuenta segura", r"proteger tu dinero",
        ],
        "why": {
            "pt": "Pede para você mover o dinheiro para uma 'conta segura'. Banco nenhum pede isso: dinheiro protegido não se transfere.",
            "en": "It asks you to move money to a 'safe account'. No bank ever asks that: protected money is never transferred.",
            "es": "Pide que muevas el dinero a una 'cuenta segura'. Ningún banco pide eso: el dinero protegido no se transfiere.",
        },
    },
    {
        "id": "relative_new_number",
        "weight": 25,
        "regexes": [
            r"troquei de n[úu]mero", r"(esse|este) [ée] meu novo n[úu]mero", r"novo n[úu]mero",
            r"preciso (de )?(um )?pix", r"paga (isso|esse boleto) (pra|para) mim",
            r"new number", r"this is my new number", r"cambi[ée] de n[úu]mero", r"nuevo n[úu]mero",
        ],
        "why": {
            "pt": "Um 'parente' com número novo pedindo dinheiro é o golpe mais comum no WhatsApp. Ligue para o número antigo antes de qualquer pagamento.",
            "en": "A 'relative' on a new number asking for money is the most common WhatsApp scam. Call the old number before paying anything.",
            "es": "Un 'familiar' con número nuevo pidiendo dinero es la estafa más común en WhatsApp. Llama al número antiguo antes de pagar.",
        },
    },
    {
        "id": "code_request",
        "weight": 25,
        "regexes": [
            r"(me )?(passa|passar|envia|manda|informe|digite) o c[óo]digo", r"c[óo]digo (que chegou|de verifica|do sms|por sms)",
            r"seu token", r"share the code", r"code (that|you received)", r"p[áa]same el c[óo]digo", r"c[óo]digo que (te )?lleg[óo]",
        ],
        "why": {
            "pt": "Pede um código que chegou no seu celular. Esse código é a sua senha do momento: quem o tem, entra na sua conta.",
            "en": "It asks for a code sent to your phone. That code is your password of the moment: whoever has it, enters your account.",
            "es": "Pide un código que llegó a tu celular. Ese código es tu contraseña del momento: quien lo tiene, entra en tu cuenta.",
        },
    },
    {
        "id": "authority_impersonation",
        "weight": 20,
        "regexes": [
            r"central de seguran[çc]a", r"departamento de fraude", r"banco central", r"central do (seu )?banco",
            r"gerente do seu banco", r"fraud department", r"security department", r"central de seguridad", r"departamento de fraude",
        ],
        "why": {
            "pt": "Diz ser da central de segurança ou do Banco Central. O Banco Central não liga para clientes, e banco não resolve fraude por WhatsApp.",
            "en": "It claims to be the security desk or the central bank. Central banks do not call customers, and banks do not fix fraud over WhatsApp.",
            "es": "Dice ser de la central de seguridad o del banco central. El banco central no llama a clientes, y el banco no resuelve fraudes por WhatsApp.",
        },
    },
    {
        "id": "urgency",
        "weight": 20,
        "regexes": [
            r"\burgente\b", r"agora mesmo", r"imediatamente", r"n[ãa]o desligue", r"em \d+ minutos",
            r"urgent", r"right now", r"immediately", r"do not hang up", r"urgente", r"ahora mismo", r"no cuelgues",
        ],
        "why": {
            "pt": "Pressa fabricada: 'agora', 'urgente', 'não desligue'. Golpe precisa de pressa; banco de verdade espera você conferir.",
            "en": "Manufactured hurry: 'now', 'urgent', 'do not hang up'. Scams need hurry; a real bank lets you check.",
            "es": "Prisa fabricada: 'ahora', 'urgente', 'no cuelgues'. La estafa necesita prisa; un banco real te deja verificar.",
        },
    },
    {
        "id": "secrecy",
        "weight": 18,
        "regexes": [
            r"n[ãa]o conte", r"n[ãa]o fale (para|pra) ningu[ée]m", r"em sigilo", r"entre n[óo]s",
            r"don'?t tell", r"tell no one", r"keep (this|it) secret", r"no (le )?digas", r"no cuentes", r"en secreto",
        ],
        "why": {
            "pt": "Pede segredo. Quem pede sigilo sobre dinheiro quer impedir que alguém de fora perceba o golpe.",
            "en": "It asks for secrecy. Whoever demands secrecy about money wants to stop an outsider from spotting the scam.",
            "es": "Pide secreto. Quien exige secreto sobre dinero quiere impedir que alguien de fuera note la estafa.",
        },
    },
    {
        "id": "threat_block",
        "weight": 15,
        "regexes": [
            r"conta ser[áa] (bloqueada|cancelada|encerrada)", r"vai perder (o|seu) dinheiro", r"seu dinheiro vai sumir",
            r"account will be (blocked|cancelled|closed)", r"you will lose your money",
            r"cuenta ser[áa] (bloqueada|cancelada)", r"vas a perder tu dinero",
        ],
        "why": {
            "pt": "Ameaça bloquear a conta ou fazer o dinheiro sumir. Ameaça é pressão, não procedimento bancário.",
            "en": "It threatens to block the account or make the money vanish. A threat is pressure, not a banking procedure.",
            "es": "Amenaza con bloquear la cuenta o hacer desaparecer el dinero. Una amenaza es presión, no un procedimiento bancario.",
        },
    },
    {
        "id": "prize_or_fee",
        "weight": 15,
        "regexes": [
            r"voc[êe] ganhou", r"pr[êe]mio (de|no valor)", r"taxa para liberar", r"pague (a )?taxa",
            r"you (have )?won", r"prize", r"fee to release", r"ganaste", r"premio", r"tarifa para liberar",
        ],
        "why": {
            "pt": "Prêmio que exige pagamento de taxa para ser liberado não existe: prêmio de verdade não cobra para ser entregue.",
            "en": "A prize that demands a fee to be released does not exist: a real prize never charges to be delivered.",
            "es": "Un premio que exige pagar una tarifa para liberarse no existe: un premio real nunca cobra para entregarse.",
        },
    },
    {
        "id": "suspicious_link",
        "weight": 12,
        "regexes": [
            r"https?://\S+", r"\b(bit\.ly|tinyurl|encurtador|t\.co|rb\.gy)/\S*",
            r"(clique|acesse) (no|o) link", r"click (the )?link", r"haz clic en el enlace",
        ],
        "why": {
            "pt": "Traz um link, ainda mais se encurtado. Banco não manda link para resolver problema de conta; abra o aplicativo oficial você mesmo.",
            "en": "It carries a link, especially a shortened one. Banks do not send links to fix account problems; open the official app yourself.",
            "es": "Trae un enlace, más si es acortado. El banco no envía enlaces para resolver problemas de cuenta; abre tú mismo la app oficial.",
        },
    },
    {
        "id": "deposit_before_visit",
        "weight": 15,
        "regexes": [
            r"sem fiador", r"chaves mediante", r"(sinal|deposito|dep[óo]sito) (antes|para) (visitar|ver o im[óo]vel)",
            r"no guarantor", r"deposit before (visiting|viewing)", r"sin fiador", r"se[ñn]a antes de visitar",
        ],
        "why": {
            "pt": "Imóvel barato que exige sinal antes de visitar é o golpe clássico do falso aluguel: o imóvel, em geral, nem é de quem anuncia.",
            "en": "A cheap rental demanding a deposit before a visit is the classic fake-rental scam: the property usually is not the advertiser's.",
            "es": "Un alquiler barato que exige seña antes de visitar es la clásica estafa del falso alquiler: el inmueble, en general, ni es del anunciante.",
        },
    },
]

BANDS = [(55, "high"), (25, "medium"), (0, "low")]

BAND_TEXT = {
    "high": {
        "pt": "Muitos sinais de golpe. Pare, não pague e não clique: confira pelo canal oficial (número do verso do cartão ou aplicativo do banco aberto por você).",
        "en": "Many signs of a scam. Stop, do not pay and do not click: check through the official channel (number on the back of your card, or the bank app opened by you).",
        "es": "Muchas señales de estafa. Detente, no pagues ni hagas clic: verifica por el canal oficial (número del reverso de la tarjeta o la app del banco abierta por ti).",
    },
    "medium": {
        "pt": "Alguns sinais de atenção. Não tenha pressa: confirme por outro canal antes de qualquer pagamento ou clique.",
        "en": "Some warning signs. Do not hurry: confirm through another channel before any payment or click.",
        "es": "Algunas señales de atención. Sin prisa: confirma por otro canal antes de cualquier pago o clic.",
    },
    "low": {
        "pt": "Poucos sinais conhecidos nesta mensagem. Isso NÃO garante que ela seja verdadeira: na dúvida, confirme por um canal oficial.",
        "en": "Few known signs in this message. That does NOT guarantee it is genuine: when in doubt, confirm through an official channel.",
        "es": "Pocas señales conocidas en este mensaje. Eso NO garantiza que sea verdadera: ante la duda, confirma por un canal oficial.",
    },
}


def check_message(text, lang="pt"):
    """Score a message against the documented red-flag patterns.

    Returns dict with score (0-100), band (low/medium/high), flags
    (pattern id, weight, plain-language explanation) and band guidance.
    This is a signs indicator, never a definitive verdict.
    """
    if lang not in ("pt", "en", "es"):
        lang = "pt"
    low_text = (text or "").lower()
    flags = []
    score = 0
    for pat in PATTERNS:
        if any(re.search(rx, low_text) for rx in pat["regexes"]):
            flags.append({"id": pat["id"], "weight": pat["weight"], "why": pat["why"][lang]})
            score += pat["weight"]
    score = min(score, 100)
    band = next(name for limit, name in BANDS if score >= limit)
    return {
        "score": score,
        "band": band,
        "flags": flags,
        "guidance": BAND_TEXT[band][lang],
        "verdict_is_definitive": False,
    }
