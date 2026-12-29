#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Download „Leitfaden Schallschutz für Großwärmepumpen“ (PDF) und Verweise auf /grosswaermepumpen/ (bisher nur Deutsch).

Setzt das Band zwischen <!-- LEITFADEN-GWP:START --> und <!-- LEITFADEN-GWP:END --> oben in
loesungen/_src/grossanlagen.de.html, die Links auf der Startseite (p.linkrow) und auf /leitfaden/.
Auf /grosswaermepumpen/ setzt tools/build_grosswaermepumpen.py dasselbe Band ein.

    python3 tools/leitfaden_gwp.py     # wiederholbar; danach build_loesungen.py, build_grosswaermepumpen.py, build_news.py
"""
import re
from pathlib import Path

from leitfaden_rz import ICON

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- LEITFADEN-GWP:START -->", "<!-- LEITFADEN-GWP:END -->"
PDF = "/downloads/forcotech-leitfaden-schallschutz-grosswaermepumpen-de.pdf"
SEITE = "/grosswaermepumpen/"


def band(mit_seite=True):
    link = f'      <p class="gb-alt"><a href="{SEITE}">Eigenes Gerät mit 710 Wärmepumpen vergleichen →</a></p>\n' if mit_seite else ""
    return (f'{START}\n<section class="guide-band" id="leitfaden-grosswaermepumpen">\n  <div class="wrap gb">\n'
            f'    <a class="gb-cover" href="{PDF}" download tabindex="-1" aria-hidden="true"><img src="/img/leitfaden-gwp-de.webp" width="360" height="509" alt="Titelseite des Leitfadens Schallschutz für Großwärmepumpen" loading="lazy"></a>\n'
            '    <div class="gb-txt">\n      <p class="gb-eyebrow">Kostenloser Praxisleitfaden · PDF</p>\n      <h2>Schallschutz für Großwärmepumpen</h2>\n'
            '      <p class="gb-p">Auswertung von 710 Luft/Wasser-Wärmepumpen, Heiz- und Kühlbetrieb, Musterauslegung mit Rechenbeispiel, Druckverlust und externe Pressung, '
            'Abtauung in Kaskaden, R290 in der Einhausung, Servicezugang und Checkliste.</p>\n'
            f'      <p class="gb-btn"><a class="btn-dl" href="{PDF}" download>{ICON}<span>Leitfaden herunterladen</span></a></p>\n'
            f'      <p class="gb-meta">PDF · 35 Seiten · 3,1 MB</p>\n{link}    </div>\n  </div>\n</section>\n{END}\n')


def main():
    p = ROOT / "loesungen/_src/grossanlagen.de.html"
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n*", "", p.read_text(encoding="utf-8"), flags=re.S)
    p.write_text(band() + "\n" + s, encoding="utf-8")
    for f, neu in (("index.html", f'<a href="{SEITE}">Großwärmepumpen im Vergleich →</a>'),
                   ("leitfaden/index.html", f'<a href="{PDF}" download>Schallschutz für Großwärmepumpen (PDF, 35 Seiten) →</a>')):
        p = ROOT / f
        s = p.read_text(encoding="utf-8").replace(neu, "")
        s, n = re.subn(r'(<p class="linkrow">.*?)</p>', lambda m: m.group(1) + neu + "</p>", s, count=1, flags=re.S)
        assert n == 1, f
        p.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    main()
