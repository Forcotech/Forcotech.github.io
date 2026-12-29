#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Download „Leitfaden Schallschutz für VRF- und VRV-Anlagen“ (PDF) – Lösungsseiten VRF/VRV und Startseiten.

- Lösungsseiten: Band zwischen <!-- LEITFADEN-VRF:START --> und <!-- LEITFADEN-VRF:END --> oben in
  loesungen/_src/vrf.<de|en>.html (danach tools/build_loesungen.py), IT/ES setzt tools/build_sprachen.py ein.
- Startseiten: Textlink in der Linkzeile (p.linkrow); DE/EN/FR hier, IT/ES über tools/build_sprachen.py.
  Eine französische VRF-Lösungsseite gibt es nicht, dort steht nur der Textlink.

    python3 tools/leitfaden_vrf.py     # einsetzen oder aktualisieren (wiederholbar)

PDFs in downloads/, Titelbilder img/leitfaden-vrf-<sprache>.webp. Texte und Seitenzahlen unten in T.
"""
import re
from pathlib import Path

from leitfaden_rz import ICON, NAME

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- LEITFADEN-VRF:START -->", "<!-- LEITFADEN-VRF:END -->"

PDF = {
    "de": "/downloads/forcotech-leitfaden-schallschutz-vrf-vrv-de.pdf",
    "en": "/downloads/forcotech-guide-noise-control-vrf-vrv-en.pdf",
    "fr": "/downloads/forcotech-guide-protection-acoustique-vrf-vrv-fr.pdf",
    "it": "/downloads/forcotech-guida-protezione-acustica-vrf-vrv-it.pdf",
    "es": "/downloads/forcotech-guia-proteccion-acustica-vrf-vrv-es.pdf",
}
T = {
    "de": ("Kostenloser Praxisleitfaden · PDF", "Schallschutz für VRF- und VRV-Anlagen",
           "Datenblätter richtig lesen, Auswertung von mehr als 270 Außengeräten, Nachtbetrieb und Leisestufen, Druckverlust, TA Lärm und "
           "Nachbarländer, Musterauslegung mit Rechenbeispiel, R32 in der Einhausung, Servicezugang und Checkliste.",
           "Leitfaden herunterladen", "PDF · 30 Seiten · 2,3 MB", "Auch auf:",
           "Titelseite des Leitfadens Schallschutz für VRF- und VRV-Anlagen"),
    "en": ("Free practical guide · PDF", "Noise Control for VRF and VRV Systems",
           "Reading data sheets correctly, analysis of more than 270 outdoor units, night operation and quiet modes, pressure drop, noise limits "
           "in Germany and neighbouring countries, sample design with worked example, R32 in the enclosure, service access and checklist.",
           "Download the guide", "PDF · 30 pages · 2.3 MB", "Also in:",
           "Cover of the guide Noise Control for VRF and VRV Systems"),
    "fr": ("Guide pratique gratuit · PDF", "Protection acoustique des installations VRF et VRV",
           "Bien lire les fiches techniques, analyse de plus de 270 unités extérieures, fonctionnement de nuit, perte de charge, valeurs limites, "
           "conception type avec exemple de calcul, R32, accès de service et liste de contrôle.",
           "Télécharger le guide", "PDF · 30 pages · 2,3 Mo", "Également en :",
           "Couverture du guide Protection acoustique des installations VRF et VRV"),
    "it": ("Guida pratica gratuita · PDF", "Protezione acustica degli impianti VRF e VRV",
           "Leggere correttamente le schede tecniche, analisi di oltre 270 unità esterne, funzionamento notturno e modalità silenziose, perdita di "
           "carico, valori limite in Germania e nei Paesi vicini, progetto tipo con esempio di calcolo, R32 nella cabina, accesso per la manutenzione e lista di controllo.",
           "Scarica la guida", "PDF · 30 pagine · 2,3 MB", "Disponibile anche in:",
           "Copertina della guida Protezione acustica degli impianti VRF e VRV"),
    "es": ("Guía práctica gratuita · PDF", "Protección acústica de sistemas VRF y VRV",
           "Leer bien las fichas técnicas, análisis de más de 270 unidades exteriores, funcionamiento nocturno y modos silenciosos, pérdida de "
           "carga, valores límite en Alemania y países vecinos, diseño tipo con ejemplo de cálculo, R32 en el cerramiento, acceso de servicio y lista de comprobación.",
           "Descargar la guía", "PDF · 30 páginas · 2,3 MB", "También en:",
           "Portada de la guía Protección acústica de sistemas VRF y VRV"),
}
LINK = {"de": "Leitfaden VRF/VRV (PDF) →", "en": "VRF/VRV guide (PDF) →", "fr": "Guide VRF/VRV (PDF) →",
        "it": "Guida VRF/VRV (PDF) →", "es": "Guía VRF/VRV (PDF) →"}


def band(lang):
    eb, h, p, btn, meta, also, alt = T[lang]
    others = " · ".join(f'<a href="{PDF[o]}" download hreflang="{o}" lang="{o}">{NAME[o]}</a>' for o in PDF if o != lang)
    return (f'{START}\n<section class="guide-band" id="leitfaden-vrf">\n  <div class="wrap gb">\n'
            f'    <a class="gb-cover" href="{PDF[lang]}" download tabindex="-1" aria-hidden="true"><img src="/img/leitfaden-vrf-{lang}.webp" width="360" height="509" alt="{alt}" loading="lazy"></a>\n'
            f'    <div class="gb-txt">\n      <p class="gb-eyebrow">{eb}</p>\n      <h2>{h}</h2>\n      <p class="gb-p">{p}</p>\n'
            f'      <p class="gb-btn"><a class="btn-dl" href="{PDF[lang]}" download>{ICON}<span>{btn}</span></a></p>\n'
            f'      <p class="gb-meta">{meta}</p>\n      <p class="gb-alt">{also} {others}</p>\n    </div>\n  </div>\n</section>\n{END}\n')


def ersetzen(s, lang):
    """Vorhandenes Band durch das Band der Sprache ersetzen."""
    return re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", lambda m: band(lang), s, flags=re.S)


def ohne_link(s):
    return re.sub(r'<a href="/downloads/[^"]*vrf-vrv[^"]*"[^>]*>[^<]*\(PDF\) →</a>', "", s)


def mit_link(s, lang):
    """Textlink ans Ende der Linkzeile der Startseite setzen."""
    s = ohne_link(s)
    neu, n = re.subn(r'(<p class="linkrow">.*?)</p>', lambda m: f'{m.group(1)}<a href="{PDF[lang]}" download>{LINK[lang]}</a></p>', s, count=1, flags=re.S)
    assert n == 1, "Linkzeile nicht gefunden"
    return neu


def main():
    for lang in ("de", "en"):
        p = ROOT / f"loesungen/_src/vrf.{lang}.html"
        s = p.read_text(encoding="utf-8")
        p.write_text(ersetzen(s, lang) if START in s else band(lang) + "\n" + s, encoding="utf-8")
        print(p.relative_to(ROOT))
    for f, lang in (("index.html", "de"), ("en/index.html", "en"), ("fr/index.html", "fr")):
        p = ROOT / f
        p.write_text(mit_link(p.read_text(encoding="utf-8"), lang), encoding="utf-8")
        print(f)


if __name__ == "__main__":
    main()
