#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Download „Leitfaden Schallschutz für Großwärmepumpen“ (PDF) und Verweise auf die interaktive Seite, fünf Sprachen.

- Band zwischen <!-- LEITFADEN-GWP:START --> und <!-- LEITFADEN-GWP:END --> oben in loesungen/_src/grossanlagen.<de|en>.html;
  IT/ES setzt tools/build_sprachen.py ein. Eine französische Lösungsseite gibt es nicht.
- Startseiten: Link zur interaktiven Seite in der Linkzeile (p.linkrow); DE/EN/FR hier, IT/ES über tools/build_sprachen.py.
- /leitfaden/: Link zum PDF (nur Deutsch). Auf der interaktiven Seite setzt tools/build_grosswaermepumpen.py das Band ein.

    python3 tools/leitfaden_gwp.py     # wiederholbar; danach build_loesungen, build_grosswaermepumpen, build_sprachen, build_news
"""
import re
from pathlib import Path

from leitfaden_rz import ICON, NAME

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- LEITFADEN-GWP:START -->", "<!-- LEITFADEN-GWP:END -->"
PDF = {
    "de": "/downloads/forcotech-leitfaden-schallschutz-grosswaermepumpen-de.pdf",
    "en": "/downloads/forcotech-guide-noise-control-large-heat-pumps-en.pdf",
    "fr": "/downloads/forcotech-guide-protection-acoustique-grandes-pompes-a-chaleur-fr.pdf",
    "it": "/downloads/forcotech-guida-protezione-acustica-grandi-pompe-di-calore-it.pdf",
    "es": "/downloads/forcotech-guia-proteccion-acustica-grandes-bombas-de-calor-es.pdf",
}
SEITE = {"de": "/grosswaermepumpen/", "en": "/en/large-heat-pumps/", "fr": "/fr/grandes-pompes-a-chaleur/",
         "it": "/it/grandi-pompe-di-calore/", "es": "/es/grandes-bombas-de-calor/"}
T = {
    "de": ("Kostenloser Praxisleitfaden · PDF", "Schallschutz für Großwärmepumpen",
           "Auswertung von 710 Luft/Wasser-Wärmepumpen, Heiz- und Kühlbetrieb, Musterauslegung mit Rechenbeispiel, Druckverlust und externe Pressung, "
           "Abtauung in Kaskaden, R290 in der Einhausung, Servicezugang und Checkliste.",
           "Leitfaden herunterladen", "PDF · 35 Seiten · 3,1 MB", "Auch auf:", "Titelseite des Leitfadens Schallschutz für Großwärmepumpen",
           "Eigenes Gerät mit 710 Wärmepumpen vergleichen →", "Großwärmepumpen im Vergleich →"),
    "en": ("Free practical guide · PDF", "Noise Control for Large Heat Pumps",
           "Analysis of 710 air-to-water heat pumps, heating and cooling mode, sample design with worked example, pressure drop and external static pressure, "
           "defrosting in cascades, R290 in the enclosure, service access and checklist.",
           "Download the guide", "PDF · 35 pages · 3.2 MB", "Also in:", "Cover of the guide Noise Control for Large Heat Pumps",
           "Compare your own unit with 710 heat pumps →", "Large heat pumps compared →"),
    "fr": ("Guide pratique gratuit · PDF", "Protection acoustique des grandes pompes à chaleur",
           "Analyse de 710 pompes à chaleur air/eau, chauffage et refroidissement, conception type avec exemple de calcul, perte de charge et pression externe, "
           "dégivrage en cascade, R290 dans le caisson, accès de service et liste de contrôle.",
           "Télécharger le guide", "PDF · 35 pages · 3,2 Mo", "Également en\u00a0:", "Couverture du guide Protection acoustique des grandes pompes à chaleur",
           "Comparer votre appareil à 710 pompes à chaleur →", "Comparatif grandes pompes à chaleur →"),
    "it": ("Guida pratica gratuita · PDF", "Protezione acustica delle grandi pompe di calore",
           "Analisi di 710 pompe di calore aria/acqua, riscaldamento e raffrescamento, progetto tipo con esempio di calcolo, perdita di carico e prevalenza esterna, "
           "sbrinamento in cascata, R290 nella cabina, accesso per la manutenzione e lista di controllo.",
           "Scarica la guida", "PDF · 35 pagine · 3,2 MB", "Disponibile anche in:", "Copertina della guida Protezione acustica delle grandi pompe di calore",
           "Confrontare la propria unità con 710 pompe di calore →", "Grandi pompe di calore a confronto →"),
    "es": ("Guía práctica gratuita · PDF", "Protección acústica de grandes bombas de calor",
           "Análisis de 710 bombas de calor aire/agua, calefacción y refrigeración, diseño tipo con ejemplo de cálculo, pérdida de carga y presión externa, "
           "desescarche en cascadas, R290 en el cerramiento, acceso de servicio y lista de comprobación.",
           "Descargar la guía", "PDF · 35 páginas · 3,2 MB", "También en:", "Portada de la guía Protección acústica de grandes bombas de calor",
           "Comparar su equipo con 710 bombas de calor →", "Grandes bombas de calor comparadas →"),
}


def band(lang, mit_seite=True):
    eb, h, p, btn, meta, also, alt, seite, _ = T[lang]
    others = " · ".join(f'<a href="{PDF[o]}" download hreflang="{o}" lang="{o}">{NAME[o]}</a>' for o in PDF if o != lang)
    link = f'      <p class="gb-alt"><a href="{SEITE[lang]}">{seite}</a></p>\n' if mit_seite else ""
    return (f'{START}\n<section class="guide-band" id="leitfaden-grosswaermepumpen">\n  <div class="wrap gb">\n'
            f'    <a class="gb-cover" href="{PDF[lang]}" download tabindex="-1" aria-hidden="true"><img src="/img/leitfaden-gwp-{lang}.webp" width="360" height="509" alt="{alt}" loading="lazy"></a>\n'
            f'    <div class="gb-txt">\n      <p class="gb-eyebrow">{eb}</p>\n      <h2>{h}</h2>\n      <p class="gb-p">{p}</p>\n'
            f'      <p class="gb-btn"><a class="btn-dl" href="{PDF[lang]}" download>{ICON}<span>{btn}</span></a></p>\n'
            f'      <p class="gb-meta">{meta}</p>\n{link}      <p class="gb-alt">{also} {others}</p>\n    </div>\n  </div>\n</section>\n{END}\n')


def ersetzen(s, lang):
    """Vorhandenes Band durch das Band der Sprache ersetzen."""
    return re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", lambda m: band(lang), s, flags=re.S)


def ohne_link(s):
    return re.sub(r'<a href="(?:' + "|".join(map(re.escape, SEITE.values())) + r')">[^<]*→</a>', "", s)


def ans_ende(s, neu):
    s, n = re.subn(r'(<p class="linkrow">.*?)</p>', lambda m: m.group(1) + neu + "</p>", s, count=1, flags=re.S)
    assert n == 1, "Linkzeile nicht gefunden"
    return s


def mit_link(s, lang):
    """Link zur interaktiven Seite ans Ende der Linkzeile der Startseite setzen."""
    return ans_ende(ohne_link(s), f'<a href="{SEITE[lang]}">{T[lang][8]}</a>')


def main():
    for lang in ("de", "en"):
        p = ROOT / f"loesungen/_src/grossanlagen.{lang}.html"
        s = p.read_text(encoding="utf-8")
        p.write_text(ersetzen(s, lang) if START in s else band(lang) + "\n" + s, encoding="utf-8")
    for f, lang in (("index.html", "de"), ("en/index.html", "en"), ("fr/index.html", "fr")):
        p = ROOT / f
        p.write_text(mit_link(p.read_text(encoding="utf-8"), lang), encoding="utf-8")
    p = ROOT / "leitfaden/index.html"
    neu = f'<a href="{PDF["de"]}" download>Schallschutz für Großwärmepumpen (PDF, 35 Seiten) →</a>'
    p.write_text(ans_ende(p.read_text(encoding="utf-8").replace(neu, ""), neu), encoding="utf-8")


if __name__ == "__main__":
    main()
