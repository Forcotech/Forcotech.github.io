#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Baut /grosswaermepumpen/ (interaktive Auswertung, bisher nur Deutsch) aus grosswaermepumpen/_src/de.html.

Stil: grosswaermepumpen.css, Verhalten: grosswaermepumpen.js, Daten: grosswaermepumpen/daten.json (ohne Hersteller).
    python3 tools/build_grosswaermepumpen.py
"""
from pathlib import Path
import build_news as bn
import leitfaden_gwp as lg

ROOT = Path(__file__).resolve().parent.parent
URL = {"de": "/grosswaermepumpen/"}
TITLE = "Schallschutz für Großwärmepumpen: 710 Geräte im Vergleich, Pegel und Luft berechnen | ForCoTech"
DESC = ("Interaktive Auswertung von 710 Luft/Wasser-Wärmepumpen ab 20.000 m³/h: eigenes Gerät einordnen, Heizen und Kühlen vergleichen, "
        "Pegel am Nachbarfenster nach TA Lärm vorbemessen, Öffnungsflächen und Kältemittel nach F-Gase-Verordnung prüfen.")


def main():
    frag = (ROOT / "grosswaermepumpen/_src/de.html").read_text(encoding="utf-8").replace("<!-- LEITFADEN -->\n", lg.band(mit_seite=False))
    out = bn.page("de", TITLE, DESC, URL, frag, og_image="img/grosswaermepumpen/grosshaube-flachdach-visualisierung.webp",
                  extra_head='<link rel="stylesheet" href="/grosswaermepumpen.css">\n<script src="/grosswaermepumpen.js" defer></script>', typ="gross")
    out = out.replace('<main id="main">', '<main id="main" class="gw-page">')
    bn.write("grosswaermepumpen/index.html", out)


if __name__ == "__main__":
    main()
