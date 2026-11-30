"""Static checks of presentation/index.html (text parsing only; this is NOT a browser test).

It cannot show that the controls work on screen. Open the file in a browser to check that.
"""
from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "presentation" / "index.html").read_text(encoding="utf-8")


class Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.stack: list[tuple[str, dict]] = []
        self.slides: list[dict] = []
        self.refs: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("src", "href"):
            if key in a:
                self.refs.append(a[key] or "")
        if tag == "section" and "slide" in (a.get("class") or ""):
            self.slides.append({"en": 0, "pt": 0, "notes_en": 0, "notes_pt": 0, "in_notes": False})
        if self.slides and tag == "aside":
            self.slides[-1]["in_notes"] = True
        if self.slides and tag == "div" and a.get("lang") in ("en", "pt"):
            key = ("notes_" if self.slides[-1]["in_notes"] else "") + a["lang"]
            self.slides[-1][key] += 1


def parsed() -> Collector:
    collector = Collector()
    collector.feed(HTML)
    return collector


def test_has_fifteen_slides_each_with_both_languages_and_notes():
    slides = parsed().slides
    assert len(slides) == 15
    for number, slide in enumerate(slides, start=1):
        assert slide["en"] == 1 and slide["pt"] == 1, f"slide {number} lacks a language block"
        assert slide["notes_en"] >= 1 and slide["notes_pt"] >= 1, f"slide {number} lacks speaker notes"


def test_no_external_resources_or_audio():
    refs = [r for r in parsed().refs if r]
    assert not [r for r in refs if re.match(r"(https?:)?//", r)], refs
    for forbidden in ("<audio", "<video", "<iframe", "speechSynthesis", "translate.google", "fonts.googleapis", "<script src"):
        assert forbidden not in HTML


def test_english_is_the_default_language():
    assert '<html lang="en" data-lang="en"' in HTML
    assert "setLang(saved === 'pt' ? 'pt' : 'en')" in HTML


def test_required_controls_and_keys_exist():
    for control in ('id="prev"', 'id="next"', 'id="lang"', 'id="notes"', 'id="print"', 'id="help"'):
        assert control in HTML
    for key in ("ArrowRight", "ArrowLeft", "'n'", "'l'"):
        assert key in HTML


def test_private_notes_limitation_is_stated():
    assert "If you share this window with an audience, they will see them" in HTML
    assert "Se você compartilhar a janela, a plateia as verá" in HTML


def test_required_notices_and_pending_statements_are_present():
    for text in (
        "does not replace field assessment", "nem substitui diagnóstico de campo",
        "Local reproduction on the Mac is pending", "Reprodução local no Mac pendente",
        "No legal-compliance claim is made", "Nenhuma afirmação de conformidade legal",
    ):
        assert text in HTML


def test_no_invented_results_or_chosen_parameters():
    visible = re.sub(r"<script.*?</script>|<style.*?</style>", "", HTML, flags=re.S)
    assert "No minutes are shown" in visible and "Nenhum minuto é exibido" in visible
    for pattern in (r"\bwalk(?:ing)? time of \d", r"\b\d+ ?min(?:utes)? (?:walk|to the nearest)", r"km/h"):
        assert not re.search(pattern, visible), pattern
    assert not re.search(r"threshold (?:is|of) \d", visible)


def test_professor_questions_are_explicit_with_status_labels():
    # The seven guiding questions must be on the purpose slide, each with a status label.
    for label in ("st-v", "st-x", "st-p"):
        assert f'class="st {label}"' in HTML
    for text in ("Why was the neighborhood chosen?", "Por que o bairro foi escolhido?",
                 "Sé, Pinheiros and Barra Funda", "Sé, Pinheiros e Barra Funda",
                 "Not a real trip time", "Não é tempo real de viagem",
                 "Hypotheses, effect unknown", "Hipóteses, efeito desconhecido"):
        assert text in HTML


def test_no_invented_area_results_on_slides():
    # No population or minutes for the case-study areas may appear: they are pending.
    for forbidden in ("Grajaú has", "Parelheiros has", "minutes to Sé", "minutos até a Sé"):
        assert forbidden not in HTML


def test_insight_panel_has_full_speech_per_slide_in_both_languages():
    # Every slide carries a full spoken text (not stage directions) in an aside.fala block.
    blocks = re.findall(r'<aside class="notes fala">(.*?)</aside>', HTML, re.S)
    assert len(blocks) == 15
    for number, block in enumerate(blocks, start=1):
        for lang in ("en", "pt"):
            m = re.search(rf'<div lang="{lang}">(.*?)</div>', block, re.S)
            assert m and len(re.sub(r"<[^>]+>", "", m.group(1))) > 250, f"slide {number} {lang}: speech too short"
    assert "Say plainly" not in HTML and "Diga com clareza" not in HTML  # no stage directions


def test_prev_next_buttons_sit_beside_the_insight_button():
    order = [HTML.index(f'id="{i}"') for i in ("prev", "next", "notes")]
    assert order == sorted(order)
    between = HTML[order[0]:order[2]]
    assert between.count("<button") == 2  # the slice starts inside prev: next and insight follow, nothing else


def test_speech_expands_acronyms_in_parentheses():
    for text in ("GTFS (General Transit Feed Specification", "IBGE (Instituto Brasileiro de Geografia e Estatística",
                 "LGPD (Lei Geral de Proteção de Dados", "CRISP-DM (Cross-Industry Standard Process for Data Mining"):
        assert text in HTML
    assert 'class="ov" id="m-glo"' in HTML and 'class="ov" id="m-faq"' in HTML and 'class="ov" id="m-chk"' in HTML
