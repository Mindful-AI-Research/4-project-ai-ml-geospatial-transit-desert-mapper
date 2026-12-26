"""Static checks of the HTML decks in presentation/ (text parsing only; this is NOT a browser test).

It cannot show that the controls work on screen. Open each deck in a browser to check that.
A deck that is not in the repository yet is skipped, not failed.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DECKS = ("transit_desert_mapper.html", "fabiway_transit_desert_mapper.html")
_CACHE: dict[str, str] = {}


def load(name: str) -> str:
    path = ROOT / "presentation" / name
    if not path.exists():
        pytest.skip(f"presentation/{name} is not in the repository")
    if name not in _CACHE:
        _CACHE[name] = path.read_text(encoding="utf-8")
    return _CACHE[name]


def visible_text(html: str) -> str:
    return re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.DOTALL)


def slides(html: str) -> list[str]:
    parts = re.split(r'(?=<section[^>]*class="[^"]*\bslide\b)', html)
    return [p.split("</section>")[0] for p in parts[1:]]


@pytest.mark.parametrize("name", DECKS)
def test_english_is_the_default_language(name):
    assert '<html lang="en" data-lang="en"' in load(name)


@pytest.mark.parametrize("name", DECKS)
def test_every_slide_has_english_and_portuguese_blocks(name):
    found = slides(load(name))
    assert len(found) >= 10
    for number, block in enumerate(found, start=1):
        assert 'lang="en"' in block and 'lang="pt"' in block, f"slide {number} lacks a language block"


@pytest.mark.parametrize("name", DECKS)
def test_required_controls_exist(name):
    html = load(name)
    for control in ('id="prev"', 'id="next"', 'id="lang"', 'id="notes"', 'id="print"', 'id="help"'):
        assert control in html, control


@pytest.mark.parametrize("name", DECKS)
def test_speaker_notes_exist_for_the_slides(name):
    html = load(name)
    notes = re.findall(r'<aside class="notes fala">', html)
    assert len(notes) >= len(slides(html)) - 2


@pytest.mark.parametrize("name", DECKS)
def test_no_forbidden_embeds_or_services(name):
    html = load(name)
    for forbidden in ("<iframe", "speechSynthesis", "translate.google"):
        assert forbidden not in html, forbidden


@pytest.mark.parametrize("name", DECKS)
def test_banned_wording_is_absent(name):
    text = visible_text(load(name)).lower()
    for pattern in (r"exploratory", r"explorat[óo]rio", r"read-only", r"\bviewer\b", r"somente leitura", r"visualizador"):
        assert not re.search(pattern, text), pattern


@pytest.mark.parametrize("name", DECKS)
def test_analytical_notice_is_present_in_both_languages(name):
    html = load(name)
    assert "subject to error" in html
    assert "sujeito a erros" in html
    assert "field assessment" in html
    assert "avaliação de campo" in html


@pytest.mark.parametrize("name", DECKS)
def test_threshold_scenarios_use_the_verified_numbers(name):
    text = visible_text(load(name))
    for number in ("144,118", "71,956", "18,588", "10,515", "144.118", "71.956", "18.588", "10.515"):
        assert number in text, number
    assert "2026-12-19" in text or "19/12/2026" in text
