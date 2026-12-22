#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Download-Band „Leitfaden Schallschutz für Rechenzentren“ (PDF) – Startseiten und Rechenzentren-Seiten.

Das Band steht zwischen <!-- LEITFADEN-RZ:START --> und <!-- LEITFADEN-RZ:END -->:
- Startseiten DE/EN/FR (Handseiten): direkt unter dem Hero, vor dem Abschnitt „Hörprobe“,
- Rechenzentren-Seiten: oben in rechenzentren/_src/<de|en|fr>.html (danach tools/build_rechenzentren.py),
- IT/ES: tools/build_sprachen.py ersetzt das Band der EN-Vorlage mit band("it"/"es").

    python3 tools/leitfaden_rz.py     # Band in DE/EN/FR einsetzen oder aktualisieren (wiederholbar)

PDFs in downloads/, Titelbilder img/leitfaden-rz-<sprache>.webp. Texte und Seitenzahlen unten in T.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- LEITFADEN-RZ:START -->", "<!-- LEITFADEN-RZ:END -->"

PDF = {
    "de": "/downloads/forcotech-leitfaden-schallschutz-rechenzentren-de.pdf",
    "en": "/downloads/forcotech-guide-noise-control-data-centres-en.pdf",
    "fr": "/downloads/forcotech-guide-protection-acoustique-centres-de-donnees-fr.pdf",
    "it": "/downloads/forcotech-guida-protezione-acustica-data-center-it.pdf",
    "es": "/downloads/forcotech-guia-proteccion-acustica-centros-de-datos-es.pdf",
}
NAME = {"de": "Deutsch", "en": "English", "fr": "Français", "it": "Italiano", "es": "Español"}
T = {
    "de": ("Kostenloser Praxisleitfaden · PDF", "Schallschutz für Rechenzentren",
           "Leistungsklassen von Edge bis KI-Campus, Luft-, Direct-to-Chip- und Immersionskühlung, TA Lärm und internationale Normen, "
           "Acoustic Packs, Abluft-Schalldämpfer RK-200 mit Trichtern, Notstrom, Brandschutz, Kreislaufwirtschaft und Dämmstoffvergleich mit HSA3 – "
           "mit Skizzen, Isometrien und Messwerten.",
           "Leitfaden herunterladen", "PDF · 39 Seiten · 3,9 MB", "Auch auf:",
           "Titelseite des Leitfadens Schallschutz für Rechenzentren"),
    "en": ("Free practical guide · PDF", "Noise Control for Data Centres",
           "Power classes from edge to AI campus, air, direct-to-chip and immersion cooling, noise limits (German TA Lärm) and international standards, "
           "Acoustic Packs, RK-200 exhaust silencer with fan funnels, standby power, fire safety, circular economy and insulation comparison with HSA3 – "
           "with sketches, isometric drawings and test data.",
           "Download the guide", "PDF · 40 pages · 3.9 MB", "Also in:",
           "Cover of the guide Noise Control for Data Centres"),
    "fr": ("Guide pratique gratuit · PDF", "Protection acoustique des centres de données",
           "Classes de puissance de l'edge au campus IA, refroidissement par air, direct-to-chip et immersion, valeurs limites (TA Lärm allemande) et normes internationales, "
           "Acoustic Packs, silencieux de sortie RK-200 avec entonnoirs, groupes électrogènes, sécurité incendie, économie circulaire et comparaison des isolants avec HSA3 – "
           "avec croquis, vues isométriques et mesures.",
           "Télécharger le guide", "PDF · 41 pages · 4,0 Mo", "Également en :",
           "Couverture du guide Protection acoustique des centres de données"),
    "it": ("Guida pratica gratuita · PDF", "Protezione acustica dei data center",
           "Classi di potenza dall'edge al campus IA, raffreddamento ad aria, direct-to-chip e a immersione, valori limite (TA Lärm tedesca, Legge 447/1995) e norme internazionali, "
           "Acoustic Pack, silenziatore di espulsione RK-200 con imbuti, gruppi elettrogeni, antincendio, economia circolare e confronto degli isolanti con HSA3 – "
           "con schizzi, viste isometriche e misure.",
           "Scarica la guida", "PDF · 40 pagine · 3,9 MB", "Disponibile anche in:",
           "Copertina della guida Protezione acustica dei data center"),
    "es": ("Guía práctica gratuita · PDF", "Protección acústica de centros de datos",
           "Clases de potencia del edge al campus de IA, refrigeración por aire, direct-to-chip e inmersión, valores límite (TA Lärm alemana, Ley 37/2003) y normas internacionales, "
           "Acoustic Packs, silenciador de expulsión RK-200 con embudos, grupos electrógenos, protección contra incendios, economía circular y comparación de aislantes con HSA3 – "
           "con croquis, vistas isométricas y mediciones.",
           "Descargar la guía", "PDF · 40 páginas · 4,0 MB", "También en:",
           "Portada de la guía Protección acústica de centros de datos"),
}
ICON = ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M5 21h14"/></svg>')


def band(lang):
    eb, h, p, btn, meta, also, alt = T[lang]
    others = " · ".join(f'<a href="{PDF[o]}" download hreflang="{o}" lang="{o}">{NAME[o]}</a>' for o in PDF if o != lang)
    return (f'{START}\n<section class="guide-band" id="leitfaden-rechenzentren">\n  <div class="wrap gb">\n'
            f'    <a class="gb-cover" href="{PDF[lang]}" download tabindex="-1" aria-hidden="true"><img src="/img/leitfaden-rz-{lang}.webp" width="360" height="509" alt="{alt}" loading="lazy"></a>\n'
            f'    <div class="gb-txt">\n      <p class="gb-eyebrow">{eb}</p>\n      <h2>{h}</h2>\n      <p class="gb-p">{p}</p>\n'
            f'      <p class="gb-btn"><a class="btn-dl" href="{PDF[lang]}" download>{ICON}<span>{btn}</span></a></p>\n'
            f'      <p class="gb-meta">{meta}</p>\n      <p class="gb-alt">{also} {others}</p>\n    </div>\n  </div>\n</section>\n{END}\n')


def put(path, lang, anchor):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", band(lang), s, flags=re.S)
    else:
        i = s.index(anchor)
        s = s[:i] + band(lang) + "\n" + s[i:]
    p.write_text(s, encoding="utf-8")
    print(path)


def main():
    for f, lang in (("index.html", "de"), ("en/index.html", "en"), ("fr/index.html", "fr")):
        put(f, lang, '<section class="dark" id="hoerprobe">')
    for lang in ("de", "en", "fr"):
        put(f"rechenzentren/_src/{lang}.html", lang, "<section")


if __name__ == "__main__":
    main()
