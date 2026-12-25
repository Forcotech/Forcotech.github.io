#!/usr/bin/env python3
"""Tool-Leiste: schmale Zeile ganz oben auf forcotech.com, esilent-schallhauben.com und silent-mode.com mit Links zu
TGA-Planungstool, BESS-Planung (eSilent) und Schallschutz-App, in fünf Sprachen. Auf dem Handy ein aufklappbarer Knopf.

Setzt Verweis auf die CSS-Datei und Leiste zwischen Marken in alle fertigen Seiten (wiederholbar, ersetzt den alten Stand)
und schreibt die CSS-Datei. Texte, Ziele und Gestaltung nur hier ändern.

    python3 tools/toolleiste.py ORDNER              # Website erkennt das Skript an der Datei CNAME
    python3 tools/toolleiste.py ORDNER --pruefen    # nur prüfen, Exitcode 1 bei Abweichung

Diese Datei liegt gleichlautend in Forcotech/konfigurator (tools/) und Forcotech/forcotech.github.io (tools/).
Nicht gesetzt: Planungstools selbst (/konfigurator/, tools/bess-planung/), Weiterleitungen, 404 und 3D-Ansichten.
"""
import re
import sys
from pathlib import Path

F, S = "https://www.forcotech.com", "https://esilent-schallhauben.com"
T = {
    "de": ("Unsere Tools", ("TGA-Planungstool", F + "/konfigurator/"),
           ("Batteriespeicher-Planung (BESS)", S + "/de/bess-planung.html"),
           ("Schallschutz-App in 3D", F + "/schallschutz/")),
    "en": ("Our tools", ("HVAC planning tool", F + "/konfigurator/en/"),
           ("Battery storage planning (BESS)", S + "/en/bess-planning.html"),
           ("Noise control app in 3D", F + "/en/noise-control/")),
    "fr": ("Nos outils", ("Outil de planification CVC", F + "/konfigurator/fr/"),
           ("Planification des batteries (BESS)", S + "/fr/bess-planning.html"),
           ("Appli acoustique en 3D", F + "/fr/protection-acoustique/")),
    "it": ("I nostri strumenti", ("Tool di progettazione HVAC", F + "/konfigurator/it/"),
           ("Progettazione accumuli (BESS)", S + "/it/bess-planning.html"),
           ("App acustica in 3D", F + "/it/protezione-acustica/")),
    "es": ("Nuestras herramientas", ("Herramienta de diseño HVAC", F + "/konfigurator/es/"),
           ("Planificación de baterías (BESS)", S + "/es/bess-planning.html"),
           ("App acústica en 3D", F + "/es/proteccion-acustica/")),
}
# Website (CNAME) → CSS-Datei
SEITEN = {"www.forcotech.com": "toolleiste.css", "esilent-schallhauben.com": "assets/css/toolleiste.css",
          "silent-mode.com": "assets/css/toolleiste.css"}
# Inhaltsbreite der Website, damit die Leiste bündig mit dem Seitenkopf steht
BREITE = {"www.forcotech.com": "1160", "esilent-schallhauben.com": "1280", "silent-mode.com": "1280"}
AUS = {".git", ".github", "tools", "_src", "konfigurator", "_site"}
A, Z = "<!-- TOOLLEISTE:START -->", "<!-- TOOLLEISTE:END -->"
CA, CZ = "<!-- TOOLLEISTE-CSS:START -->", "<!-- TOOLLEISTE-CSS:END -->"

CSS = """/* Tool-Leiste – erzeugt von tools/toolleiste.py, nicht von Hand ändern */
.tb{container-type:inline-size;position:relative;z-index:60;background:#2E353C;color:#C9CDD2;border-bottom:1px solid #5B6168;font:500 14px/1.3 Inter,system-ui,-apple-system,"Segoe UI",Arial,sans-serif}
.tb *{box-sizing:border-box}
.tb-in{max-width:@@W@@px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:4px;min-height:38px}
.tb-r{margin-left:auto}
.tb+.brandbar,.tb~.brandbar{display:none}
.tb-l{margin-right:14px;color:#B8BEC4}
.tb a{color:#F5F4F1;text-decoration:none;padding:10px 12px;border-radius:4px}
.tb a:hover{background:#4A525A;color:#fff}
.tb a[aria-current]{background:#F5F4F1;color:#14171A;padding-block:5px}
.tb a:focus-visible,.tb summary:focus-visible{outline:3px solid #fff;outline-offset:-3px}
.tb details{display:none}
@container (max-width:1000px){
.tb-in{display:none}
.tb details{display:block}
.tb summary{min-height:44px;padding:0 20px;display:flex;align-items:center;justify-content:space-between;color:#F5F4F1;cursor:pointer;list-style:none}
.tb summary::-webkit-details-marker{display:none}
.tb summary::after{content:"";width:8px;height:8px;border:solid;border-width:0 2px 2px 0;transform:translateY(-2px) rotate(45deg)}
.tb details[open] summary::after{transform:translateY(2px) rotate(225deg)}
.tb-m{position:absolute;left:0;right:0;top:100%;background:#2E353C;padding:4px 8px 12px;box-shadow:0 14px 24px rgba(0,0,0,.3)}
.tb-m a{display:flex;align-items:center;min-height:48px;font-size:16px}
}
@media print{.tb{display:none}}
"""


def leiste(lang, url, marken=""):
    label, *ziele = T[lang]
    links = "".join(f'<a href="{u}"' + (' aria-current="page"' if u == url else "") + f">{n}</a>" for n, u in ziele) + marken
    return (f'<nav class="tb" lang="{lang}" aria-label="{label}"><div class="tb-in"><span class="tb-l">{label}</span>{links}</div>'
            f'<details><summary>{label}</summary><div class="tb-m">{links}</div></details></nav>')


def entfernen(s):
    s = re.sub(re.escape(A) + r".*?" + re.escape(Z) + r"\n?", "", s, flags=re.S)
    return re.sub(re.escape(CA) + r".*?" + re.escape(CZ) + r"\n?", "", s, flags=re.S)


def mit_leiste(s, url, css, wurzel):
    """Seite mit Leiste; None, wenn die Seite keine Leiste bekommt."""
    s = entfernen(s)
    if 'http-equiv="refresh"' in s:
        return None
    lang = re.search(r'<html[^>]*\blang="([a-z]{2})', s)
    if not lang or lang.group(1) not in T or "</head>" not in s:
        return None
    kopf = re.search(r'<header class="(?:top|site-header|m-top)">', s)
    if kopf:
        pos = kopf.start()
    elif '<div class="fbar">' in s:  # Schallschutz-App und ATEX-Konzept: eigener Kopf, Leiste ganz oben
        pos = re.search(r"<body[^>]*>\n?", s).end()
    else:
        return None
    # Markenseite von silent-mode.com: alle Sprachen in einer Datei, sichtbar ist nur die gewählte
    sprachen = list(T) if "data-lang=" in s.split("<head>")[0] else [lang.group(1)]
    # Unterseiten von silent-mode.com: „Alle Marken“ rechts in die Leiste, die alte Zeile (brandbar) blendet die CSS aus
    alt = re.search(r'<div class="brandbar">.*?<a href="([^"]*)">.*?· ([^<]+)</a></div></div>', s)
    marken = f'<a class="tb-r" href="{alt.group(1)}">{alt.group(2)}</a>' if alt else ""
    if alt:
        pos = alt.start()
    block = A + "\n" + "\n".join(leiste(l, url, marken) for l in sprachen) + "\n" + Z + "\n"
    s = s[:pos] + block + s[pos:]
    return s.replace("</head>", f'{CA}<link rel="stylesheet" href="{wurzel}{css}">{CZ}\n</head>', 1)


def setzen(ordner, pruefen=False):
    R = Path(ordner).resolve()
    host = (R / "CNAME").read_text(encoding="utf-8").strip()
    if host not in SEITEN:
        raise SystemExit(f"{R}: unbekannte Website {host}")
    css, n, falsch = SEITEN[host], 0, []
    ziele = [(R / css, CSS.replace("@@W@@", BREITE[host]))]
    for p in sorted(R.rglob("*.html")):
        rel = p.relative_to(R)
        if AUS.intersection(rel.parts[:-1]):
            continue
        alt = p.read_text(encoding="utf-8")
        url = f"https://{host}/" + re.sub(r"(^|/)index\.html$", r"\1", rel.as_posix())
        neu = mit_leiste(alt, url, css, "../" * (len(rel.parts) - 1) if host != "www.forcotech.com" else "/")
        if neu is not None:
            n += 1
            ziele.append((p, neu))
    for p, neu in ziele:
        if p.exists() and p.read_text(encoding="utf-8") == neu:
            continue
        if pruefen:
            falsch.append(p.relative_to(R).as_posix())
        else:
            p.write_text(neu, encoding="utf-8")
    print(f"Tool-Leiste: {n} Seiten auf {host}" + (f", {len(falsch)} nicht aktuell" if pruefen else ""))
    return falsch


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 1:
        raise SystemExit(__doc__)
    f = setzen(a[0], "--pruefen" in sys.argv)
    for x in f:
        print("  nicht aktuell:", x)
    sys.exit(1 if f else 0)
