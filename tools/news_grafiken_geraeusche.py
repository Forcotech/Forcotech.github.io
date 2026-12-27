#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Grafiken zum News-Beitrag „geraeuschanalyse-vorausschauende-wartung“ (SVG je Sprache, Prinzipskizzen).

Aufruf: python3 tools/news_grafiken_geraeusche.py  ->  img/news/geraeuschanalyse-<bild>-<sprache>.svg
Pegel im Spektrum sind frei gewählte Beispielwerte, keine Messung.
"""
import html, math
from pathlib import Path

INK, QUIET, EDGE, GREY = "#1a1a1a", "#5c5c5c", "#8d8d8d", "#b9b4b4"
ACC, BAD, CARD = "#c8202f", "#1a1a1a", "#ffffff"
TX = {
 "de": {"pf": "Erst ändert sich der Klang, dann kommen Hitze und Stillstand", "zust": "Zustand", "zeit": "Zeit",
  "plan": "Zeit, um die Reparatur zu planen", "not": "Notfall", "us": "Ultraschall", "us2": "feine Reibung, unhörbar",
  "sw": "Schwingung", "sw2": "Muster im Körperschall", "ge": "Hörbares Geräusch", "ge2": "Mahlen, Pfeifen, Klappern",
  "wa": "Wärme", "wa2": "Lager wird heiß", "aus": "Ausfall",
  "sp": "Unwucht zeigt sich tief, ein Lagerschaden hoch im Spektrum", "ok": "gesunde Anlage", "def": "mit Unwucht und Lagerschaden",
  "ax": "Frequenz (logarithmisch), Balkenhöhe: Pegel", "un": "Unwucht", "un2": "Drehfrequenz 15 Hz", "fl": "Flügelton",
  "fl2": "105 Hz, bleibt fast gleich", "la": "Lagerschaden", "la2": "breites Rauschen",
  "ab": "Jeder Befund vor Ort macht den Vergleich genauer",
  "s": [("Aufnehmen", "Mikrofon und", "Körperschallsensor"), ("Zerlegen", "aus dem Geräusch", "wird ein Spektrum"), ("Vergleichen", "mit dem gelernten", "Normalzustand"),
        ("Melden", "erst bei dauerhafter", "Abweichung"), ("Prüfen", "Fachkraft sieht", "vor Ort nach"), ("Nachlernen", "Befund fließt in", "das Modell zurück")],
  "ha": "Die Haube hält Umgebungslärm vom Mikrofon fern", "abl": "Abluft", "zul": "Zuluft", "um": "Umgebungslärm", "hau": "Schallhaube", "ven": "Ventilator", "ver": "Verdichter",
  "k": ("Mikrofon innen: hört Ventilator, Verdichter und Strömung", "Körperschallsensor: sitzt direkt am Verdichter", "Mikrofon außen: erfasst den Umgebungslärm zum Vergleich")},
 "en": {"pf": "First the sound changes, then come heat and standstill", "zust": "Condition", "zeit": "Time",
  "plan": "Time to plan the repair", "not": "Emergency", "us": "Ultrasound", "us2": "fine friction, inaudible",
  "sw": "Vibration", "sw2": "patterns in the structure", "ge": "Audible noise", "ge2": "grinding, whistling, rattling",
  "wa": "Heat", "wa2": "bearing runs hot", "aus": "Failure",
  "sp": "Imbalance shows up low, bearing damage high in the spectrum", "ok": "healthy unit", "def": "with imbalance and bearing damage",
  "ax": "Frequency (logarithmic), bar height: level", "un": "Imbalance", "un2": "rotation at 15 Hz", "fl": "Blade tone",
  "fl2": "105 Hz, almost unchanged", "la": "Bearing damage", "la2": "broadband noise",
  "ab": "Every finding on site makes the comparison more accurate",
  "s": [("Record", "microphone and", "vibration sensor"), ("Break down", "sound becomes", "a spectrum"), ("Compare", "with the learned", "normal condition"),
        ("Report", "only for lasting", "deviations"), ("Inspect", "a technician", "checks on site"), ("Learn", "the finding feeds", "back into the model")],
  "ha": "The enclosure keeps ambient noise away from the microphone", "abl": "Exhaust air", "zul": "Supply air", "um": "Ambient noise", "hau": "Enclosure", "ven": "Fan", "ver": "Compressor",
  "k": ("Microphone inside: hears fan, compressor and airflow", "Vibration sensor: sits directly on the compressor", "Microphone outside: records ambient noise for comparison")},
 "fr": {"pf": "Le son change d’abord, puis viennent la chaleur et l’arrêt", "zust": "État", "zeit": "Temps",
  "plan": "Temps pour planifier la réparation", "not": "Urgence", "us": "Ultrasons", "us2": "frottement fin, inaudible",
  "sw": "Vibration", "sw2": "motifs dans la structure", "ge": "Bruit audible", "ge2": "grincement, sifflement",
  "wa": "Chaleur", "wa2": "le palier chauffe", "aus": "Panne",
  "sp": "Le balourd se voit en bas du spectre, le palier en haut", "ok": "installation saine", "def": "avec balourd et palier endommagé",
  "ax": "Fréquence (logarithmique), hauteur des barres : niveau", "un": "Balourd", "un2": "rotation à 15 Hz", "fl": "Son des pales",
  "fl2": "105 Hz, presque inchangé", "la": "Palier endommagé", "la2": "bruit à large bande",
  "ab": "Chaque constat sur site affine la comparaison",
  "s": [("Enregistrer", "microphone et", "capteur vibratoire"), ("Décomposer", "le son devient", "un spectre"), ("Comparer", "avec l’état normal", "appris"),
        ("Signaler", "seulement si l’écart", "persiste"), ("Contrôler", "un technicien", "vérifie sur site"), ("Apprendre", "le constat enrichit", "le modèle")],
  "ha": "Le caisson protège le microphone du bruit ambiant", "abl": "Air rejeté", "zul": "Air aspiré", "um": "Bruit ambiant", "hau": "Caisson", "ven": "Ventilateur", "ver": "Compresseur",
  "k": ("Microphone intérieur : ventilateur, compresseur et écoulement", "Capteur vibratoire : monté directement sur le compresseur", "Microphone extérieur : bruit ambiant pour comparaison")},
}
SPEK = [(15, 22, 62), (30, 14, 24), (105, 48, 50), (210, 28, 29), (400, 16, 17), (800, 13, 15), (1600, 10, 22), (2500, 9, 40), (3200, 9, 52), (4000, 8, 44), (6300, 6, 20)]


def t(x, y, s, size=13, w=400, fill=None, a="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill or INK}" text-anchor="{a}">{html.escape(s, quote=False)}</text>'


def svg(h, title, inner, uid, w=760, y0=0, font="Arial, Helvetica, sans-serif"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {w} {h}" role="img" aria-label="{html.escape(title)}" font-family="{font}">'
            f'<defs><marker id="{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{EDGE}"/></marker></defs>'
            f'<rect y="{y0}" width="{w}" height="{h}" fill="{CARD}"/>{inner}</svg>')


def head(s):
    return t(24, 30, s, 16, 700)


def verlauf(L, **k):
    f = lambda x: 100 + 200 * ((x - 60) / 620) ** 3.5
    d = "M" + "L".join(f"{x} {f(x):.1f}" for x in range(60, 681, 10))
    o = head(L["pf"]) + f'<path d="M44 320V64M44 320H724" fill="none" stroke="{EDGE}" stroke-width="1.25"/><path d="M44 70V60" stroke="{EDGE}" marker-end="url(#pfa)"/><path d="M715 320H726" stroke="{EDGE}" marker-end="url(#pfa)"/>'
    o += t(54, 70, L["zust"], 12, fill=QUIET) + t(724, 338, L["zeit"], 12, fill=QUIET, a="end")
    o += f'<rect x="200" y="344" width="390" height="30" fill="{ACC}" fill-opacity=".12" stroke="{ACC}"/><rect x="594" y="344" width="86" height="30" fill="{BAD}"/>'
    o += f'<path d="M200 {f(200):.1f}V344M590 {f(590):.1f}V344" stroke="{EDGE}" stroke-dasharray="4 4"/>'
    o += t(395, 364, L["plan"], 13, 700, a="middle") + t(637, 364, L["not"], 13, 700, "#fff", "middle")
    o += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    o += "".join(f'<circle cx="{x}" cy="{f(x):.1f}" r="6" fill="{ACC if x < 590 else BAD}"/>' for x in (200, 360, 480, 590, 680))
    for x, y, a, b, an in ((200, 70, "us", "us2", "middle"), (360, 80, "sw", "sw2", "middle"), (492, 120, "ge", "ge2", "start"), (606, 196, "wa", "wa2", "start")):
        o += t(x, y, L[a], 13, 700, a=an) + t(x, y + 16, L[b], 12, fill=QUIET, a=an)
    return svg(396, L["pf"], o + t(664, 308, L["aus"], 13, 700, a="end"), "pfa", **k)


def balken(x0=60, w=660, y0=310, s=3.0, b=9):
    X = lambda hz: x0 + (math.log10(hz) - 1) / 3 * w
    return "".join(f'<rect x="{X(h)-b-1:.1f}" y="{y0-g*s:.1f}" width="{b}" height="{g*s:.1f}" fill="{GREY}"/><rect x="{X(h)+1:.1f}" y="{y0-d*s:.1f}" width="{b}" height="{d*s:.1f}" fill="{ACC}"/>' for h, g, d in SPEK)


def spektrum(L, **k):
    o = head(L["sp"]) + f'<rect x="24" y="46" width="12" height="12" fill="{GREY}"/><rect x="194" y="46" width="12" height="12" fill="{ACC}"/>'
    o += t(42, 57, L["ok"], 12, fill=QUIET) + t(212, 57, L["def"], 12, fill=QUIET) + f'<path d="M60 310H720" stroke="{EDGE}"/>'
    for i, n in enumerate(("10 Hz", "100 Hz", "1 kHz", "10 kHz")):
        o += f'<path d="M{60+i*220} 310v6" stroke="{EDGE}"/>' + t(60 + i * 220, 332, n, 12, fill=QUIET, a="middle")
    o += t(390, 354, L["ax"], 12, fill=QUIET, a="middle") + balken()
    for x, y, a, an in ((70, 92, "un", "start"), (285, 128, "fl", "middle"), (611, 122, "la", "middle")):
        o += t(x, y, L[a], 13, 700, a=an) + t(x, y + 16, L[a + "2"], 12, fill=QUIET, a=an)
    return svg(368, L["sp"], o, "spa", **k)


def ablauf(L, **k):
    P = [(102, 100), (287, 100), (472, 100), (657, 100), (657, 224), (472, 224)]
    o = head(L["ab"]) + f'<g fill="none" stroke="{EDGE}" stroke-width="1.5">' + "".join(f'<path d="{d}" marker-end="url(#aba)"/>' for d in
        ("M180 100H209", "M365 100H394", "M550 100H579", "M657 138V186", "M579 224H550", "M472 186V138")) + "</g>"
    for i, ((x, y), (n, a, b)) in enumerate(zip(P, L["s"])):
        m = i == 2
        o += f'<rect x="{x-78}" y="{y-38}" width="156" height="76" fill="{ACC if m else "none"}" fill-opacity="{.12 if m else 1}" stroke="{ACC if m else EDGE}" stroke-width="{2 if m else 1.25}"/>'
        o += t(x, y - 12, n, 13, 700, a="middle") + t(x, y + 6, a, 12, fill=QUIET, a="middle") + t(x, y + 22, b, 12, fill=QUIET, a="middle")
    return svg(286, L["ab"], o, "aba", **k)


def dot(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{ACC}"/>' + t(x, y + 4.5, str(n), 13, 700, "#fff", "middle")


def haube_bild():
    o = f'<path d="M24 370H736" stroke="{EDGE}" stroke-width="2"/><path d="M210 130H610V370H594V146H226V370H210Z" fill="{GREY}" fill-opacity=".5" stroke="{EDGE}"/>'
    o += f'<g stroke="{EDGE}"><rect x="366" y="92" width="88" height="38" fill="{CARD}"/><rect x="166" y="270" width="44" height="80" fill="{CARD}"/><g stroke-width="4">'
    o += "".join(f'<path d="M{x} 96V126"/>' for x in (384, 402, 420, 438)) + "".join(f'<path d="M170 {y}H206"/>' for y in (286, 302, 318, 334))
    o += f'</g><path d="M410 88V62M124 310H162" stroke-width="1.5" fill="none"/><path d="M410 70V61" marker-end="url(#haa)"/><path d="M154 310H163" marker-end="url(#haa)"/></g>'
    o += f'<path d="M60 164q20 28 0 56M84 156q26 36 0 72M108 148q32 44 0 88" fill="none" stroke="{QUIET}" stroke-width="2"/>'
    o += f'<g fill="none" stroke="{INK}" stroke-width="1.5"><rect x="300" y="226" width="220" height="144"/><rect x="350" y="206" width="120" height="20"/><path d="M362 216H458" stroke-width="4"/><circle cx="356" cy="326" r="26"/></g>'
    return o + dot(262, 186, 1) + dot(336, 304, 2) + dot(672, 220, 3)


def haube(L, **k):
    o = head(L["ha"]) + haube_bild() + t(424, 74, L["abl"], 12, fill=QUIET) + t(116, 314, L["zul"], 12, fill=QUIET, a="end") + t(24, 134, L["um"])
    o += t(584, 170, L["hau"], fill=QUIET, a="end") + t(410, 248, L["ven"], a="middle") + t(396, 331, L["ver"])
    for i, s in enumerate(L["k"]):
        o += dot(36, 400 + 30 * i, i + 1) + t(58, 404.5 + 30 * i, s)
    return svg(484, L["ha"], o, "haa", **k)


def titelbild():
    """Titelbild 16:9 ohne Text: Haube mit Messpunkten, daneben das Spektrum."""
    o = f'<g transform="translate(20 112) scale(1.15)">{haube_bild()}</g><path d="M896 537.5H1236" stroke="{EDGE}" stroke-width="2.3"/>'
    for i, (_, g, d) in enumerate(SPEK):  # gleichmäßig verteilt, nur als Bildidee
        x = 902 + i * 30
        o += f'<rect x="{x}" y="{537-g*6.2:.1f}" width="12" height="{g*6.2:.1f}" fill="{GREY}"/><rect x="{x+13}" y="{537-d*6.2:.1f}" width="12" height="{d*6.2:.1f}" fill="{ACC}"/>'
    return svg(720, "", o, "haa", w=1280)


BILDER = {"verlauf": verlauf, "spektrum": spektrum, "ablauf": ablauf, "haube": haube}
if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "img/news"
    for lang, L in TX.items():
        for n, f in BILDER.items():
            (out / f"geraeuschanalyse-{n}-{lang}.svg").write_text(f(L), encoding="utf-8")
    print(len(TX) * len(BILDER), "Grafiken geschrieben")
