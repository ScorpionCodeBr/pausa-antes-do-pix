"""Tests for the message risk checker reference implementation.

Fixtures: scam messages (fictional training texts) must be flagged;
ordinary legitimate messages must NOT reach the high band.
"""

from pausa_pix import check_message

# --- Scam fixtures (fictional) ---

FAKE_BANK = (
    "Aqui é da central de segurança do seu banco. Detectamos uma compra suspeita. "
    "Não desligue, é urgente: faça agora mesmo um Pix de segurança para a conta segura "
    "que vou informar, senão sua conta será bloqueada e você vai perder seu dinheiro. "
    "Não conte para ninguém, é sigilo bancário."
)

CLONED_RELATIVE = (
    "Oi mãe, troquei de número, esse é meu novo número. Preciso de um Pix urgente, "
    "paga esse boleto pra mim? Depois te explico, não liga no número antigo."
)

PRIZE_FEE = (
    "Parabéns, você ganhou um prêmio de R$ 50.000! Para liberar, pague a taxa para "
    "liberar de R$ 199 neste link: https://bit.ly/premio-agora — clique no link agora mesmo."
)

CODE_REQUEST = "Sou do departamento de fraude. Me passa o código que chegou por SMS agora para cancelarmos a compra."

FAKE_RENTAL = (
    "Apartamento 2 quartos, R$ 900, sem fiador, direto comigo. Para segurar, faça o "
    "depósito antes de visitar, as chaves mediante Pix. Muita gente interessada!"
)

# --- Legitimate fixtures ---

FAMILY_LUNCH = (
    "Oi pessoal! Domingo tem almoço aqui em casa, tragam uma sobremesa. "
    "Quem puder confirma até sábado, por favor. Beijos!"
)

WORK_MEETING = (
    "Bom dia, equipe. A reunião de amanhã foi remarcada para as 14h na sala 3. "
    "A pauta é o relatório do mês. Até lá."
)

SCHOOL_NOTE = (
    "Senhores pais, na sexta-feira não haverá aula por causa do conselho de classe. "
    "As atividades voltam na segunda. A direção agradece a compreensão."
)

DELIVERY_NOTICE = (
    "Sua encomenda saiu para entrega e deve chegar até quinta-feira. "
    "O código de rastreio está no aplicativo da loja onde você comprou."
)


def test_fake_bank_call_is_high_risk():
    r = check_message(FAKE_BANK)
    assert r["band"] == "high"
    ids = {f["id"] for f in r["flags"]}
    assert {"security_transfer", "authority_impersonation", "urgency", "secrecy", "threat_block"} <= ids


def test_cloned_relative_is_flagged():
    r = check_message(CLONED_RELATIVE)
    assert r["band"] in ("medium", "high")
    assert "relative_new_number" in {f["id"] for f in r["flags"]}


def test_prize_fee_is_flagged():
    r = check_message(PRIZE_FEE)
    assert "prize_or_fee" in {f["id"] for f in r["flags"]}
    assert "suspicious_link" in {f["id"] for f in r["flags"]}
    assert r["band"] in ("medium", "high")


def test_code_request_is_flagged():
    r = check_message(CODE_REQUEST)
    assert "code_request" in {f["id"] for f in r["flags"]}
    assert r["band"] in ("medium", "high")


def test_fake_rental_is_flagged():
    r = check_message(FAKE_RENTAL)
    assert "deposit_before_visit" in {f["id"] for f in r["flags"]}


def test_family_lunch_is_low():
    r = check_message(FAMILY_LUNCH)
    assert r["band"] == "low" and r["score"] < 25


def test_work_meeting_is_low():
    r = check_message(WORK_MEETING)
    assert r["band"] == "low" and r["score"] < 25


def test_school_note_is_low():
    r = check_message(SCHOOL_NOTE)
    assert r["band"] == "low" and r["score"] < 25


def test_delivery_notice_is_low():
    r = check_message(DELIVERY_NOTICE)
    assert r["band"] == "low" and r["score"] < 25


def test_never_definitive_and_score_capped():
    r = check_message(FAKE_BANK + " " + PRIZE_FEE + " " + CODE_REQUEST)
    assert r["score"] <= 100
    assert r["verdict_is_definitive"] is False
    assert "NÃO garante" in check_message(FAMILY_LUNCH)["guidance"]


def test_languages():
    for lang in ("pt", "en", "es"):
        r = check_message(FAKE_BANK, lang=lang)
        assert r["flags"] and all(f["why"] for f in r["flags"])
    r_en = check_message(
        "This is the fraud department. Do not hang up, it is urgent: make a security pix "
        "to the safe account right now and don't tell anyone.", lang="en")
    assert r_en["band"] == "high"
    r_es = check_message(
        "Soy de la central de seguridad. Es urgente, no cuelgues: transfiere a la cuenta "
        "segura ahora mismo y no le digas a nadie.", lang="es")
    assert r_es["band"] == "high"


def test_empty_message():
    r = check_message("")
    assert r["score"] == 0 and r["band"] == "low" and r["flags"] == []
