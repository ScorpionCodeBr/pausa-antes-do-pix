"""Tests for the printable fridge-door MED card (F2).

The generator is pure standard library; the PDFs are committed under
assets/. These tests rebuild them in memory and check the verified MED
facts are present in each language, on a single A4 page.
"""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_med_card", ROOT / "tools" / "build_med_card.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

EXPECTED = {
    "pt": ("med-card-pt.pdf", "80 dias", "7 dias", "11 dias", "MED 2.0", "não garante"),
    "en": ("med-card-en.pdf", "80 days", "7 days", "11 days", "MED 2.0", "does not guarantee"),
    "es": ("med-card-es.pdf", "80 días", "7 días", "11 días", "MED 2.0", "no garantiza"),
}


def test_cards_exist_and_match_generator():
    for lang, (fname, *_rest) in EXPECTED.items():
        committed = (ROOT / "assets" / fname).read_bytes()
        assert committed == mod.build_card(mod.CARDS[lang]), f"{fname} is stale: rerun tools/build_med_card.py"


def pdf_text(data):
    """Join the (...) Tj strings in reading order (phrases wrap across lines)."""
    import re
    parts = []
    for raw in re.findall(rb"\((?:\\.|[^\\()])*\) Tj", data):
        s = raw[1:-4]
        s = s.replace(b"\\(", b"(").replace(b"\\)", b")").replace(b"\\\\", b"\\")
        parts.append(s.decode("cp1252"))
    return " ".join(" ".join(parts).split())


def test_card_facts_per_language():
    for lang, (_fname, *phrases) in EXPECTED.items():
        data = mod.build_card(mod.CARDS[lang])
        assert data.startswith(b"%PDF-1.4")
        text = pdf_text(data)
        for phrase in phrases:
            assert phrase in text, f"{lang}: missing {phrase!r}"
        assert "493/2025" in text and "41-B" in text  # sources printed on the card


def test_card_is_single_a4_page():
    for lang in EXPECTED:
        data = mod.build_card(mod.CARDS[lang])
        assert b"/Count 1" in data
        assert b"/MediaBox [0 0 595.28 841.89]" in data
