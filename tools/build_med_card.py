#!/usr/bin/env python3
"""Build the printable fridge-door MED card (PDF) for Pausa Antes do Pix.

One A4 page per language (PT/EN/ES), large type, plain language, blank
fields to fill in by hand (bank, phone number on the card, dispute
protocol). Pure standard library: a minimal PDF writer with the base-14
Helvetica family, so CI needs no extra dependencies.

MED facts are the ones verified against Banco Central do Brasil sources
(Regulamento do Pix, Resolucao BCB n. 1/2020, art. 41-B; MED 2.0,
Resolucao BCB n. 493/2025, mandatory since 2026-02-02) and re-verified
on 2026-12-31: 80-day request window, analysis in up to 7 days, return
in up to 11 days when fraud is confirmed and balance exists, MED 2.0
tracking beyond the first receiving account. MED never guarantees a
return. Keep this text in sync with the MED card in build_site.py.
"""

import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

# Helvetica advance widths (per 1000 em) for printable ASCII, regular/bold.
W_REG = {32: 278, 33: 278, 34: 355, 35: 556, 36: 556, 37: 889, 38: 667, 39: 222, 40: 333, 41: 333, 42: 389, 43: 584, 44: 278, 45: 333, 46: 278, 47: 278, 48: 556, 49: 556, 50: 556, 51: 556, 52: 556, 53: 556, 54: 556, 55: 556, 56: 556, 57: 556, 58: 278, 59: 278, 60: 584, 61: 584, 62: 584, 63: 556, 64: 1015, 65: 667, 66: 667, 67: 722, 68: 722, 69: 667, 70: 611, 71: 778, 72: 722, 73: 278, 74: 500, 75: 667, 76: 556, 77: 833, 78: 722, 79: 778, 80: 667, 81: 778, 82: 722, 83: 667, 84: 611, 85: 722, 86: 667, 87: 944, 88: 667, 89: 667, 90: 611, 91: 278, 92: 278, 93: 278, 94: 469, 95: 556, 96: 222, 97: 556, 98: 556, 99: 500, 100: 556, 101: 556, 102: 278, 103: 556, 104: 556, 105: 222, 106: 222, 107: 500, 108: 222, 109: 833, 110: 556, 111: 556, 112: 556, 113: 556, 114: 333, 115: 500, 116: 278, 117: 556, 118: 500, 119: 722, 120: 500, 121: 500, 122: 500, 123: 334, 124: 260, 125: 334, 126: 584}
W_BOLD = {32: 278, 33: 333, 34: 474, 35: 556, 36: 556, 37: 889, 38: 722, 39: 278, 40: 333, 41: 333, 42: 389, 43: 584, 44: 278, 45: 333, 46: 278, 47: 278, 48: 556, 49: 556, 50: 556, 51: 556, 52: 556, 53: 556, 54: 556, 55: 556, 56: 556, 57: 556, 58: 333, 59: 333, 60: 584, 61: 584, 62: 584, 63: 611, 64: 975, 65: 722, 66: 722, 67: 722, 68: 722, 69: 667, 70: 611, 71: 778, 72: 722, 73: 278, 74: 556, 75: 722, 76: 611, 77: 833, 78: 722, 79: 778, 80: 667, 81: 778, 82: 722, 83: 667, 84: 611, 85: 722, 86: 667, 87: 944, 88: 667, 89: 667, 90: 611, 91: 333, 92: 278, 93: 333, 94: 584, 95: 556, 96: 278, 97: 556, 98: 611, 99: 556, 100: 611, 101: 556, 102: 333, 103: 611, 104: 611, 105: 278, 106: 278, 107: 556, 108: 278, 109: 889, 110: 611, 111: 611, 112: 611, 113: 611, 114: 389, 115: 556, 116: 333, 117: 611, 118: 556, 119: 778, 120: 556, 121: 556, 122: 500, 123: 389, 124: 280, 125: 389, 126: 584}


def text_width(text, size, bold=False):
    table = W_BOLD if bold else W_REG
    total = 0
    for ch in text:
        base = unicodedata.normalize("NFD", ch)[0]
        total += table.get(ord(base), 556)
    return total * size / 1000.0


def wrap(text, size, max_width, bold=False):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and text_width(trial, size, bold) > max_width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def esc(text):
    raw = text.encode("cp1252", errors="replace")
    return raw.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")


CARDS = {
    "pt": dict(
        file="med-card-pt.pdf",
        brand="PAUSA ANTES DO PIX",
        title="CAIU NO GOLPE DO PIX?",
        subtitle="Cole este cartão na geladeira. Se acontecer, siga os passos na ordem — sem pressa e sem pagar nada a ninguém.",
        steps=[
            ("1. AGORA, no aplicativo do SEU banco:",
             "abra o Pix no extrato, conteste e peça a abertura do MED (Mecanismo Especial de Devolução). Não espere amanhecer: o bloqueio depende das primeiras horas."),
            ("2. Prazo limite: 80 dias",
             "da data do Pix para pedir o MED (Regulamento do Pix, Resolução BCB nº 1/2020). Depois disso, o mecanismo não se aplica mais."),
            ("3. Guarde as provas:",
             "capturas da conversa, o número que ligou ou escreveu, o comprovante do Pix e o protocolo da contestação."),
            ("4. Acompanhe:",
             "a análise leva até 7 dias; com saldo bloqueado e fraude confirmada, a devolução ocorre em até 11 dias da contestação. Desde fev/2026, o MED 2.0 rastreia também as contas seguintes."),
            ("5. Se o banco negar ou não responder:",
             "reclame na ouvidoria do banco e, depois, no Banco Central (bcb.gov.br). Faça também boletim de ocorrência."),
            ("6. Sem promessa falsa:",
             "o MED não garante devolução — ela depende de haver saldo nas contas rastreadas. Desconfie de quem cobrar para 'recuperar seu Pix': é o segundo golpe."),
        ],
        fields=["Meu banco:", "Telefone no verso do meu cartão:", "Protocolo da contestação:"],
        source="Fontes: Regulamento do Pix (Resolução BCB nº 1/2020, art. 41-B) e MED 2.0 (Resolução BCB nº 493/2025) — fatos reverificados em 31/12/2026. Pausa Antes do Pix · AGPLv3.",
    ),
    "en": dict(
        file="med-card-en.pdf",
        brand="PAUSA ANTES DO PIX",
        title="FELL FOR A PIX SCAM?",
        subtitle="Stick this card on the fridge. If it happens, follow the steps in order — no hurry, and pay nothing to anyone.",
        steps=[
            ("1. NOW, in YOUR bank's app:",
             "open the Pix in your statement, dispute it and ask for the MED (Special Return Mechanism) to be opened. Do not wait for tomorrow: blocking depends on the first hours."),
            ("2. Deadline: 80 days",
             "from the Pix date to request MED (Pix Regulation, BCB Resolution No. 1/2020). After that, the mechanism no longer applies."),
            ("3. Save the evidence:",
             "screenshots of the chat, the number that called or wrote, the Pix receipt and the dispute protocol."),
            ("4. Follow up:",
             "the analysis takes up to 7 days; with blocked balance and confirmed fraud, the return happens within 11 days of the dispute. Since Feb/2026, MED 2.0 also tracks the following accounts."),
            ("5. If the bank denies or does not answer:",
             "complain to the bank's ombudsman and then to the Central Bank (bcb.gov.br). Also file a police report."),
            ("6. No false promise:",
             "MED does not guarantee a return — it depends on balance existing in the tracked accounts. Distrust anyone charging to 'recover your Pix': that is the second scam."),
        ],
        fields=["My bank:", "Phone number on the back of my card:", "Dispute protocol:"],
        source="Sources: Pix Regulation (BCB Resolution No. 1/2020, art. 41-B) and MED 2.0 (BCB Resolution No. 493/2025) — facts re-verified on 2026-12-31. Pausa Antes do Pix · AGPLv3.",
    ),
    "es": dict(
        file="med-card-es.pdf",
        brand="PAUSA ANTES DO PIX",
        title="¿CAÍSTE EN LA ESTAFA DEL PIX?",
        subtitle="Pega esta tarjeta en la nevera. Si ocurre, sigue los pasos en orden — sin prisa y sin pagar nada a nadie.",
        steps=[
            ("1. AHORA, en la app de TU banco:",
             "abre el Pix en el extracto, impugna y pide la apertura del MED (Mecanismo Especial de Devolución). No esperes a mañana: el bloqueo depende de las primeras horas."),
            ("2. Plazo límite: 80 días",
             "desde la fecha del Pix para pedir el MED (Reglamento del Pix, Resolución BCB nº 1/2020). Después, el mecanismo ya no se aplica."),
            ("3. Guarda las pruebas:",
             "capturas de la conversación, el número que llamó o escribió, el comprobante del Pix y el protocolo de la impugnación."),
            ("4. Haz seguimiento:",
             "el análisis lleva hasta 7 días; con saldo bloqueado y fraude confirmado, la devolución ocurre en hasta 11 días desde la impugnación. Desde feb/2026, el MED 2.0 rastrea también las cuentas siguientes."),
            ("5. Si el banco niega o no responde:",
             "reclama a la defensoría del banco y, después, al Banco Central (bcb.gov.br). Haz también la denuncia policial."),
            ("6. Sin promesa falsa:",
             "el MED no garantiza devolución — depende de que haya saldo en las cuentas rastreadas. Desconfía de quien cobre por 'recuperar tu Pix': es la segunda estafa."),
        ],
        fields=["Mi banco:", "Teléfono al reverso de mi tarjeta:", "Protocolo de la impugnación:"],
        source="Fuentes: Reglamento del Pix (Resolución BCB nº 1/2020, art. 41-B) y MED 2.0 (Resolución BCB nº 493/2025) — hechos reverificados el 31/12/2026. Pausa Antes do Pix · AGPLv3.",
    ),
}

PAGE_W, PAGE_H = 595.28, 841.89  # A4
MARGIN = 46
CONTENT_W = PAGE_W - 2 * MARGIN


def build_card(card):
    ops = []
    # Outer border (dark) + alert top band
    ops.append("0.043 0.075 0.125 rg 4 w %0.2f %0.2f %0.2f %0.2f re S" % (18, 18, PAGE_W - 36, PAGE_H - 36))
    y = PAGE_H - 62

    def line(text, size, bold, dy, color=(0.043, 0.075, 0.125), align_left=MARGIN):
        nonlocal y
        y -= dy
        font = "F2" if bold else "F1"
        ops.append("%0.3f %0.3f %0.3f rg BT /%s %0.1f Tf %0.2f %0.2f Td (%s) Tj ET"
                   % (*color, font, size, align_left, y, esc(text).decode("latin-1")))
        return y

    def para(segments, size, leading, indent=0):
        """segments: list of (text, bold) forming one paragraph."""
        # Flatten to words with bold flags, then wrap greedily.
        words = []
        for text, bold in segments:
            for w in text.split():
                words.append((w, bold))
        lines, cur, cur_w = [], [], 0.0
        space_w = text_width(" ", size)
        for w, bold in words:
            ww = text_width(w, size, bold)
            add = ww if not cur else ww + space_w
            if cur and cur_w + add > CONTENT_W - indent:
                lines.append(cur)
                cur, cur_w = [(w, bold)], ww
            else:
                cur.append((w, bold))
                cur_w += add
        if cur:
            lines.append(cur)
        for ln in lines:
            nonlocal_y_inc(leading)
            x = MARGIN + indent
            # group consecutive same-bold runs
            runs = []
            for w, bold in ln:
                if runs and runs[-1][1] == bold:
                    runs[-1][0] += " " + w
                else:
                    runs.append([w, bold])
            cx = x
            for text_run, bold in runs:
                font = "F2" if bold else "F1"
                ops.append("0.043 0.075 0.125 rg BT /%s %0.1f Tf %0.2f %0.2f Td (%s) Tj ET"
                           % (font, size, cx, y, esc(text_run).decode("latin-1")))
                cx += text_width(text_run, size, bold) + space_w
        return

    def nonlocal_y_inc(dy):
        nonlocal y
        y -= dy

    # Brand
    line(card["brand"], 13, True, 0, color=(0.059, 0.298, 0.506))
    # Title (wrap at 27pt bold)
    for tl in wrap(card["title"], 29, CONTENT_W, bold=True):
        line(tl, 29, True, 34, color=(0.6, 0.106, 0.106))
    y -= 10
    for sl in wrap(card["subtitle"], 16.5, CONTENT_W):
        line(sl, 16.5, False, 21, color=(0.16, 0.2, 0.24))
    y -= 10
    for lead, rest in card["steps"]:
        para([(lead + " ", True), (rest, False)], 16.5, 22.5)
        y -= 7
    y -= 8
    # Fill-in fields with ruled lines
    for field in card["fields"]:
        line(field, 17, True, 25)
        fw = text_width(field, 17, True)
        x0 = MARGIN + fw + 10
        ops.append("0.35 0.4 0.44 RG 1.2 w %0.2f %0.2f m %0.2f %0.2f l S" % (x0, y + 2, PAGE_W - MARGIN, y + 2))
        y -= 8
    # Source footer, placed after the fields; fail loudly on overflow.
    y -= 2
    for sl in wrap(card["source"], 10.5, CONTENT_W):
        line(sl, 10.5, False, 14, color=(0.36, 0.4, 0.44))
    if y < 26:
        raise SystemExit(f"med card overflow: content ends at y={y:.0f}")
    content = "\n".join(ops).encode("latin-1")
    objects = []
    objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")
    objects.append(b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>")
    objects.append(("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %0.2f %0.2f] "
                      "/Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>"
                      % (PAGE_W, PAGE_H)).encode())
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    objects.append(b"<< /Length " + str(len(content)).encode() + b" >>\nstream\n" + content + b"\nendstream")
    out = bytearray(b"%PDF-1.4\n")
    offsets = []
    for i, obj in enumerate(objects, start=1):
        offsets.append(len(out))
        out += ("%d 0 obj\n" % i).encode() + obj + b"\nendobj\n"
    xref = len(out)
    out += ("xref\n0 %d\n" % (len(objects) + 1)).encode()
    out += b"0000000000 65535 f \n"
    for off in offsets:
        out += ("%010d 00000 n \n" % off).encode()
    out += ("trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n"
            % (len(objects) + 1, xref)).encode()
    return bytes(out)


def build():
    for lang, card in CARDS.items():
        data = build_card(card)
        dest = OUT / card["file"]
        dest.write_bytes(data)
        print(f"built assets/{card['file']} ({len(data)} bytes)")


if __name__ == "__main__":
    build()
