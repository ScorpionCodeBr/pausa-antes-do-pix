"""Tests for the audio narration (F1).

Narration is on-device only: the page speaks with the voice already on the
visitor's device (Web Speech API). Nothing is recorded, sent or downloaded —
these tests pin that guarantee, the trilingual listen/stop labels, and that
every scenario step and the MED card are reachable by the narration code.
"""

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NARRATION = (ROOT / "assets" / "narration.js").read_text(encoding="utf-8")
SIMULATOR = (ROOT / "assets" / "simulator.js").read_text(encoding="utf-8")

spec = importlib.util.spec_from_file_location("build_site", ROOT / "tools" / "build_site.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


def test_narration_is_fully_local():
    # The hard rule of this project: nothing leaves the device.
    for forbidden in ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket", "http://", "https://"):
        assert forbidden not in NARRATION, f"narration must stay local, found {forbidden}"
    assert "speechSynthesis" in NARRATION
    assert "SpeechSynthesisUtterance" in NARRATION
    assert "cancel" in NARRATION  # stop button must be able to stop the voice


def test_narration_uses_page_language_and_slow_rate():
    assert "document.documentElement.lang" in NARRATION
    assert "0.95" in NARRATION  # elderly-first: slightly slower than default


def test_simulator_speaks_steps_feedback_and_lesson():
    # Step text, choice feedback and the final lesson are all narrated:
    # one speak() helper, called from the step, feedback and end screens.
    assert SIMULATOR.count("PausaNarration.speak") >= 1
    assert SIMULATOR.count("addNarration(") >= 3
    assert "step.text" in SIMULATOR
    assert "c.feedback" in SIMULATOR
    assert "state.scenario.lesson" in SIMULATOR
    # Changing step/screen stops the previous reading.
    assert "PausaNarration.stop" in SIMULATOR


def test_labels_and_med_buttons_exist_per_language():
    for lang in ("pt", "en", "es"):
        labels = site.SIM_LABELS[lang]
        for key in ("listen", "stop", "options"):
            assert labels[key], f"{lang}: missing SIM label {key}"
        cfg = site.LANGS[lang]
        assert cfg["med_listen"] and cfg["med_stop"], f"{lang}: missing MED narration labels"
        page = (ROOT / cfg["folder"] / "index.html").read_text(encoding="utf-8")
        assert 'id="med-listen"' in page and 'id="med-stop"' in page, f"{lang}: MED buttons missing"
        assert "assets/narration.js" in page, f"{lang}: narration script not loaded"
        assert cfg["med_listen"] in page


def test_every_scenario_has_speakable_text_per_language():
    for lang in ("pt", "en", "es"):
        scenarios = json.loads((ROOT / f"assets/scenarios.{lang}.json").read_text(encoding="utf-8"))
        assert scenarios, f"{lang}: no scenarios"
        for s in scenarios:
            assert s["title"] and s["lesson"]
            for step in s["steps"]:
                assert step["from"] and step["text"]
                assert all(c["label"] and c["feedback"] for c in step["choices"])
