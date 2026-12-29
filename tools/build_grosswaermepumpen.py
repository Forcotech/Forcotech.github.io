#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Baut die interaktive Seite Großwärmepumpen in fünf Sprachen.

Quelle: grosswaermepumpen/_src/de.html, Übersetzungen (HTML und Skript): grosswaermepumpen/_src/texte.txt.
Erzeugt je Sprache die Seite und für EN/FR/IT/ES grosswaermepumpen/texte-<sprache>.js. Bricht ab, wenn eine Übersetzung fehlt.
Stil: grosswaermepumpen.css, Verhalten: grosswaermepumpen.js, Daten: grosswaermepumpen/daten.json (ohne Hersteller).
    python3 tools/build_grosswaermepumpen.py
"""
import json
import re
from pathlib import Path
import build_news as bn
import leitfaden_gwp as lg

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "grosswaermepumpen/_src"
URL = lg.SEITE
META = {
    "de": ("Schallschutz für Großwärmepumpen: 710 Geräte im Vergleich, Pegel und Luft berechnen | ForCoTech",
           "Interaktive Auswertung von 710 Luft/Wasser-Wärmepumpen ab 20.000 m³/h: eigenes Gerät einordnen, Heizen und Kühlen vergleichen, "
           "Pegel am Nachbarfenster nach TA Lärm vorbemessen, Öffnungsflächen und Kältemittel nach F-Gase-Verordnung prüfen."),
    "en": ("Noise control for large heat pumps: compare 710 units, calculate level and airflow | ForCoTech",
           "Interactive analysis of 710 air-to-water heat pumps from 20,000 m³/h: rank your own unit, compare heating and cooling, estimate the level "
           "at the neighbour’s window, check opening areas and refrigerants under the F-gas Regulation."),
    "fr": ("Protection acoustique des grandes pompes à chaleur : 710 appareils comparés | ForCoTech",
           "Analyse interactive de 710 pompes à chaleur air/eau à partir de 20 000 m³/h : situer votre appareil, comparer chauffage et refroidissement, "
           "estimer le niveau à la fenêtre voisine, vérifier surfaces d’ouverture et fluides selon le règlement F-Gaz."),
    "it": ("Protezione acustica delle grandi pompe di calore: 710 unità a confronto | ForCoTech",
           "Analisi interattiva di 710 pompe di calore aria/acqua da 20.000 m³/h: collocare la propria unità, confrontare riscaldamento e raffrescamento, "
           "stimare il livello alla finestra del vicino, verificare aperture e refrigeranti secondo il regolamento F-gas."),
    "es": ("Protección acústica de grandes bombas de calor: 710 equipos comparados | ForCoTech",
           "Análisis interactivo de 710 bombas de calor aire/agua a partir de 20.000 m³/h: sitúe su equipo, compare calefacción y refrigeración, "
           "estime el nivel en la ventana del vecino, compruebe aberturas y refrigerantes según el Reglamento de gases fluorados."),
}
LANGS = ("de", "en", "fr", "it", "es")
LINKS = {  # Verweise der deutschen Seite → Sprachfassung
    "https://www.forcotech.com/konfigurator/grossanlagen/": {k: f"https://www.forcotech.com/konfigurator/{k}/grossanlagen/" for k in LANGS[1:]},
    "/atex-r290/": {k: f"/{k}/atex-r290/" for k in LANGS[1:]},
    "/loesungen/chiller-grosswaermepumpen/": {"en": "/en/solutions/chillers-large-heat-pumps/", "fr": "/fr/technique/",
                                              "it": "/it/soluzioni/refrigeratori-grandi-pompe-di-calore/",
                                              "es": "/es/soluciones/enfriadoras-grandes-bombas-de-calor/"},
}


def texte():
    t = {}
    for z in (SRC / "texte.txt").read_text(encoding="utf-8").splitlines():
        if z and not z.startswith("#"):
            c = z.split("|")
            assert len(c) == 5, z
            t[c[0]] = dict(zip(LANGS, c))
    return t


def uebersetzen(s, lang, t):
    def fr(x):
        return re.sub(r" ([:;?!%])", "\u00a0\\1", x) if lang == "fr" else x
    offen = []

    def seg(m):
        x = m[2].strip()
        if not re.search(r"[A-Za-zÄÖÜäöü]{3}", x) or x.startswith("R2") or x in ("m³/h", "dB(A)"):
            return m[0]
        if x not in t:
            offen.append(x)
            return m[0]
        return m[1] + m[2].replace(x, fr(t[x][lang])) + m[3]
    for k in [k for k in t if k.startswith("<")]:
        assert k in s, k
        s = s.replace(k, fr(t[k][lang]).replace("<label ", "<label data-x "))
    fertig = re.findall(r"<label data-x .*?</label>", s)
    for i, f in enumerate(fertig):
        s = s.replace(f, f"@@{i}@@")
    s = re.sub(r'((?:alt|aria-label)=")([^"]+)(")', seg, s)
    s = re.sub(r"(>)([^<>]+)(<)", seg, s)
    for i, f in enumerate(fertig):
        s = s.replace(f"@@{i}@@", f.replace("<label data-x ", "<label "))
    assert not offen, (lang, offen)
    for a, b in LINKS.items():
        s = s.replace(f'"{a}"', f'"{b[lang]}"')
    return s


def main():
    t = texte()
    js = (ROOT / "grosswaermepumpen.js").read_text(encoding="utf-8")
    keys = re.findall(r'\b_\("((?:[^"\\]|\\.)*)"', js)
    fehlt = [k for k in keys if k not in t]
    assert not fehlt, fehlt
    src = (SRC / "de.html").read_text(encoding="utf-8")
    for lang in LANGS:
        frag = src if lang == "de" else uebersetzen(src.replace("<!-- LEITFADEN -->\n", "@@LF@@"), lang, t).replace("@@LF@@", "<!-- LEITFADEN -->\n")
        frag = frag.replace("<!-- LEITFADEN -->\n", lg.band(lang, mit_seite=False))
        head = '<link rel="stylesheet" href="/grosswaermepumpen.css">\n'
        if lang != "de":
            tx = {k: t[k][lang] for k in dict.fromkeys(keys)}
            if lang == "fr":
                tx = {k: re.sub(r" ([:;?!%])", "\u00a0\\1", v) for k, v in tx.items()}
            (ROOT / f"grosswaermepumpen/texte-{lang}.js").write_text(
                "/* Erzeugt mit tools/build_grosswaermepumpen.py */\nwindow.GW_TX = " + json.dumps(tx, ensure_ascii=False, indent=0) + ";\n", encoding="utf-8")
            head += f'<script src="/grosswaermepumpen/texte-{lang}.js" defer></script>\n'
        head += '<script src="/grosswaermepumpen.js" defer></script>'
        out = bn.page(lang, *META[lang], URL, frag, og_image="img/grosswaermepumpen/grosshaube-flachdach-visualisierung.webp", extra_head=head, typ="gross")
        bn.write(URL[lang][1:] + "index.html", out.replace('<main id="main">', '<main id="main" class="gw-page">'))
        print(URL[lang])


if __name__ == "__main__":
    main()
