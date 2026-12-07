#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Baut die Seite „Unsere Marken“ (/marken/, /en/brands/, /fr/marques/).

Vier Marken von Silent Engineering: Silent-Mode, ForCoTech, eSilent, Crossfield Lab – je eine Karte mit Bild,
Schwerpunkt und Link auf die Website. Gestaltung nach dem Entwurf „Silent Engineering Einstiegsseite“,
umgesetzt im ForCoTech-Look (Rot als Akzent, Schrift Schwarz, Kopf/Fuß aus tools/build_news.py).
Texte in der Tabelle TXT. Danach  python3 tools/build_news.py  (Sitemap).
Verlinkt im Fuß aller Unterseiten (page() in build_news.py) und der Startseiten.
Keine Kundennamen, keine Projektstandorte; Kennzahlen nur bereits veröffentlichte („500+ Projekte“).
"""
from pathlib import Path
import build_news as bn

ROOT = Path(__file__).resolve().parent.parent
URL = {"de": "/marken/", "en": "/en/brands/", "fr": "/fr/marques/"}
HOME = {"de": "/", "en": "/en/", "fr": "/fr/"}

STYLE = """<style>
.mk-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:24px;margin:8px 0 8px}
.mk-tile{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-top:6px solid var(--b);border-radius:var(--r);overflow:hidden;text-decoration:none;color:var(--ink);transition:transform .2s ease,box-shadow .2s ease}
.mk-tile:hover{transform:translateY(-4px);box-shadow:0 18px 40px -18px rgba(19,35,43,.35)}
.mk-tile:focus-visible{outline:3px solid var(--ink);outline-offset:4px}
.mk-tile img.mk-pic,.mk-tile .mk-pic{width:100%;height:240px;object-fit:cover}
.mk-body{padding:24px 26px 26px;display:flex;flex-direction:column;gap:10px;flex-grow:1}
.mk-k{margin:0;font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--bk)}
.mk-name{margin:0;font-size:30px;font-weight:800;letter-spacing:-.02em;line-height:1.05}
.mk-t{margin:0;color:var(--muted)}
.mk-n{margin:0;font-size:13.5px;color:var(--muted)}
.mk-grow{flex-grow:1}
.mk-foot{display:flex;justify-content:space-between;align-items:center;gap:12px;padding-top:14px;border-top:1px solid var(--line);font-weight:700}
.mk-go{flex:0 0 44px;width:44px;height:44px;border-radius:50%;background:var(--b);color:#fff;display:flex;align-items:center;justify-content:center;transition:transform .2s ease}
.mk-tile:hover .mk-go{transform:translateX(4px)}
.mk-here{font-size:12.5px;font-weight:700;color:var(--accent-d);background:var(--accent-l);border-radius:999px;padding:3px 10px}
.mk-intro{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:12px;margin:0 0 24px}
.mk-intro h2{margin:0;font-size:clamp(26px,3.2vw,36px);letter-spacing:-.02em;line-height:1.1}
.mk-intro p{margin:0;max-width:52ch;color:var(--muted)}
.mk-sec{padding:48px 0 56px}
@media (prefers-reduced-motion:reduce){.mk-tile,.mk-go{transition:none}.mk-tile:hover{transform:none}}
</style>"""

ARROW = '<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M3 9 H14 M9.5 4.5 L14 9 L9.5 13.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
RADAR = """<svg class="mk-pic" viewBox="-160 -120 320 240" preserveAspectRatio="xMidYMid meet" style="background:#0E1A17" aria-hidden="true">
<circle r="110" fill="none" stroke="#2C3934" stroke-width="1.5"/><circle r="74" fill="none" stroke="#2C3934" stroke-width="1.5"/><circle r="38" fill="none" stroke="#3A4943" stroke-width="1.5"/>
<path d="M0 0 L0 -110 A110 110 0 0 1 110 0 Z" fill="#B7AAFF" fill-opacity=".1"/><path d="M0 0 L110 0 A110 110 0 0 1 0 110 Z" fill="#FF8FA3" fill-opacity=".1"/><path d="M0 0 L0 110 A110 110 0 0 1 -110 0 Z" fill="#7FCDF5" fill-opacity=".1"/><path d="M0 0 L-110 0 A110 110 0 0 1 0 -110 Z" fill="#FFA875" fill-opacity=".1"/>
<line x1="0" y1="-110" x2="0" y2="110" stroke="#3A4943" stroke-width="1.5"/><line x1="-110" y1="0" x2="110" y2="0" stroke="#3A4943" stroke-width="1.5"/>
<g fill="#B7AAFF"><circle cx="30" cy="-70" r="5"/><circle cx="62" cy="-40" r="5"/><circle cx="18" cy="-28" r="5"/><circle cx="80" cy="-78" r="5"/></g>
<g fill="#FF8FA3"><circle cx="50" cy="30" r="5"/><circle cx="24" cy="70" r="5"/><circle cx="78" cy="58" r="5"/></g>
<g fill="#7FCDF5"><circle cx="-40" cy="44" r="5"/><circle cx="-72" cy="20" r="5"/><circle cx="-22" cy="88" r="5"/><circle cx="-60" cy="70" r="5"/></g>
<g fill="#FFA875"><circle cx="-34" cy="-52" r="5"/><circle cx="-80" cy="-30" r="5"/><circle cx="-56" cy="-80" r="5"/></g>
<line x1="62" y1="-40" x2="-40" y2="44" stroke="#F3F4EF" stroke-width="2" stroke-dasharray="4 5"/>
<circle cx="62" cy="-40" r="10" fill="none" stroke="#F3F4EF" stroke-width="2"/><circle cx="-40" cy="44" r="10" fill="none" stroke="#F3F4EF" stroke-width="2"/><circle r="4" fill="#E8EBE4"/>
</svg>"""
CF_MARK = '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true" style="flex:0 0 auto"><path d="M6 6 L28 28 M28 6 L6 28" stroke="#0E1A17" stroke-width="3" stroke-linecap="round"/><circle cx="6" cy="6" r="4.3" fill="#6A4BE8"/><circle cx="28" cy="6" r="4.3" fill="#0B76B5"/><circle cx="28" cy="28" r="4.3" fill="#C2410C"/><circle cx="6" cy="28" r="4.3" fill="#9F1239"/><circle cx="17" cy="17" r="5.2" fill="#0E1A17" stroke="#fff" stroke-width="2"/></svg>'

TXT = {
    "de": {
        "title": "Unsere Marken – Silent-Mode, ForCoTech, eSilent, Crossfield Lab | Silent Engineering",
        "desc": "Vier Marken, ein Engineering: Silent-Mode (Ursprungsmarke seit 2015), ForCoTech (TGA-Schallhauben mit Konfigurator), eSilent (Schallschutz für Energieanlagen) und Crossfield Lab (Pilotprojekte und Förderung).",
        "kicker": "Silent Engineering · seit 2015",
        "h1": "Unsere Marken – Stille, wo Lärm war.",
        "lead": "Silent Engineering entwickelt Schallschutz für laute Technik – von der Wärmepumpe bis zum Batteriespeicher. Ausgelegt mit KI, BIM und CFD, modular gebaut und sortenrein rückbaubar. Vier Marken, ein Engineering.",
        "b1": "Zu den Marken", "b2": "Projekt anfragen",
        "hero_alt": "Schallhaube um eine Wärmepumpe auf einem begrünten Dach vor Bergkulisse",
        "facts": [("500+", "Schallhauben-Projekte seit 2015"), ("KI · BIM · CFD", "Auslegung jeder Haube"),
                  ("Modular", "gebaut und sortenrein rückbaubar"), ("Europa bis Australien", "Projekte in Europa, den USA und Australien")],
        "h2": "Wählen Sie Ihren Einstieg",
        "h2sub": "Jede Marke hat ihren Schwerpunkt. Ein Klick führt Sie direkt zur passenden Website.",
        "here": "Sie sind hier",
        "sm": ("Seit 2015 · Die Ursprungsmarke", "Modularer Schallschutz für HVACR-Anlagen – über 500 Schallhauben-Projekte seit 2015, dazu der Fachblog Tech Talk.",
               "Große Schallhaube auf einem Flachdach vor Bürogebäuden"),
        "fc": ("TGA-Schallhauben · Konfigurator", "Schallhauben für Wärmepumpen, Kälteanlagen, VRF, Wechselrichter und BESS – mit Online-Konfigurator zur Vordimensionierung.",
               "Zwei Schallhauben auf einem Gründach"),
        "fcn": "Ein Produkt der ABSORA GmbH, ausgelegt von Silent Engineering di Romolo Vicari.",
        "es": ("Energie & Industrie", "Schallschutz für Batteriespeicher, PV-Wechselrichter, Ladestationen, Trafos, Notstrom, Kraftwerke, Motoren und Recycling.",
               "Edelstahl-Schalleinhausung neben einer PV-Anlage"),
        "cf": ("Pilotprojekte · Förderung", "Projektplattform für Pilotprojekte und Förderkonsortien in Schall, Abwärme, Kühlung und CO₂ – mit Innovationsradar."),
    },
    "en": {
        "title": "Our brands – Silent-Mode, ForCoTech, eSilent, Crossfield Lab | Silent Engineering",
        "desc": "Four brands, one engineering team: Silent-Mode (the original brand since 2015), ForCoTech (HVAC noise enclosures with configurator), eSilent (noise protection for energy plants) and Crossfield Lab (pilot projects and funding).",
        "kicker": "Silent Engineering · since 2015",
        "h1": "Our brands – quiet where there was noise.",
        "lead": "Silent Engineering designs noise protection for loud equipment – from heat pumps to battery storage. Designed with AI, BIM and CFD, built in modules and dismantled by material type. Four brands, one engineering team.",
        "b1": "Explore the brands", "b2": "Request a project",
        "hero_alt": "Noise enclosure around a heat pump on a green roof with mountains behind",
        "facts": [("500+", "noise enclosure projects since 2015"), ("AI · BIM · CFD", "behind every enclosure design"),
                  ("Modular", "built and dismantled by material type"), ("Europe to Australia", "projects in Europe, the USA and Australia")],
        "h2": "Choose your entry point",
        "h2sub": "Each brand has its own focus. One click takes you straight to the right website.",
        "here": "You are here",
        "sm": ("Since 2015 · The original brand", "Modular noise protection for HVACR plants – more than 500 enclosure projects since 2015, plus the Tech Talk blog.",
               "Large noise enclosure on a flat roof in front of office buildings"),
        "fc": ("HVAC noise enclosures · Configurator", "Noise enclosures for heat pumps, chillers, VRF, inverters and BESS – with an online configurator for preliminary sizing.",
               "Two noise enclosures on a green roof"),
        "fcn": "A product of ABSORA GmbH, engineered by Silent Engineering di Romolo Vicari.",
        "es": ("Energy & industry", "Noise protection for battery storage, PV inverters, charging stations, transformers, backup power, power plants, engines and recycling.",
               "Stainless-steel noise enclosure next to a PV array"),
        "cf": ("Pilot projects · Funding", "Project platform for pilot projects and funding consortia in noise, waste heat, cooling and CO₂ – with an innovation radar."),
    },
    "fr": {
        "title": "Nos marques – Silent-Mode, ForCoTech, eSilent, Crossfield Lab | Silent Engineering",
        "desc": "Quatre marques, une ingénierie : Silent-Mode (marque d’origine depuis 2015), ForCoTech (capotages acoustiques CVC avec configurateur), eSilent (protection acoustique des installations énergétiques) et Crossfield Lab (projets pilotes et financement).",
        "kicker": "Silent Engineering · depuis 2015",
        "h1": "Nos marques – le silence là où il y avait du bruit.",
        "lead": "Silent Engineering conçoit la protection acoustique des équipements bruyants – de la pompe à chaleur au stockage par batteries. Dimensionnée avec l’IA, le BIM et la CFD, construite en modules et démontable par matériau. Quatre marques, une ingénierie.",
        "b1": "Voir les marques", "b2": "Demander un projet",
        "hero_alt": "Capotage acoustique d’une pompe à chaleur sur une toiture végétalisée, montagnes en arrière-plan",
        "facts": [("500+", "projets de capotages depuis 2015"), ("IA · BIM · CFD", "pour dimensionner chaque capotage"),
                  ("Modulaire", "construit et démontable par matériau"), ("De l’Europe à l’Australie", "projets en Europe, aux États-Unis et en Australie")],
        "h2": "Choisissez votre point d’entrée",
        "h2sub": "Chaque marque a sa spécialité. Un clic vous mène directement au bon site.",
        "here": "Vous êtes ici",
        "sm": ("Depuis 2015 · La marque d’origine", "Protection acoustique modulaire pour installations CVC-R – plus de 500 projets de capotages depuis 2015, et le blog Tech Talk.",
               "Grand capotage acoustique sur une toiture-terrasse devant des immeubles de bureaux"),
        "fc": ("Capotages CVC · Configurateur", "Capotages acoustiques pour pompes à chaleur, groupes froids, DRV, onduleurs et BESS – avec configurateur en ligne pour le prédimensionnement.",
               "Deux capotages acoustiques sur une toiture végétalisée"),
        "fcn": "Un produit d’ABSORA GmbH, conçu par Silent Engineering di Romolo Vicari.",
        "es": ("Énergie & industrie", "Protection acoustique pour stockage par batteries, onduleurs PV, bornes de recharge, transformateurs, groupes de secours, centrales, moteurs et recyclage.",
               "Capotage acoustique en inox à côté d’une centrale PV"),
        "cf": ("Projets pilotes · Financement", "Plateforme de projets pilotes et de consortiums de financement dans le bruit, la chaleur fatale, le froid et le CO₂ – avec radar d’innovation."),
    },
}


def tile(href, color, kcolor, pic, kicker, name_html, text, note="", ext=True, here=None, label=""):
    target = ' target="_blank" rel="noopener"' if ext else ""
    note_html = f'\n      <p class="mk-n mk-grow">{bn.e(note)}</p>' if note else ""
    grow = "" if note else " mk-grow"
    badge = f'<span class="mk-here">{bn.e(here)}</span>' if here else ""
    return f"""<a class="mk-tile" href="{href}"{target} style="--b:{color};--bk:{kcolor}">
    {pic}
    <div class="mk-body">
      <p class="mk-k">{bn.e(kicker)}</p>
      {name_html}
      <p class="mk-t{grow}">{bn.e(text)}</p>{note_html}
      <div class="mk-foot"><span>{label} {badge}</span><span class="mk-go">{ARROW}</span></div>
    </div>
  </a>"""


def img(name, alt):
    return (f'<img class="mk-pic" src="/img/{name}-700.webp" srcset="/img/{name}-700.webp 700w, /img/{name}.webp 1400w" '
            f'sizes="(max-width:980px) 100vw, 560px" width="700" height="420" alt="{bn.e(alt)}" loading="lazy">')


def build():
    for lang in URL:
        t = TXT[lang]
        facts = "".join(f"<div><b>{bn.e(b)}</b><span>{bn.e(s)}</span></div>" for b, s in t["facts"])
        tiles = "\n  ".join([
            tile("https://silent-mode.com", "#3D5A80", "#3D5A80", img("dach-grosshaube-braun", t["sm"][2]), t["sm"][0],
                 '<p class="mk-name">Silent<span style="color:#3D5A80">-</span>Mode</p>', t["sm"][1], label="silent-mode.com"),
            tile(HOME[lang], "#c8202f", "#9e1724", img("dach-gruen-doppelhaube", t["fc"][2]), t["fc"][0],
                 '<img src="/img/forcotech-logo-kompakt.png" width="285" height="120" alt="ForCoTech" style="height:52px;width:auto;align-self:flex-start">',
                 t["fc"][1], note=t["fcn"], ext=False, here=t["here"], label="forcotech.com"),
            tile("https://esilent-schallhauben.com", "#0A7F58", "#08664A", img("marken/bess-pv-einhausung", t["es"][2]), t["es"][0],
                 '<img src="/img/marken/esilent-logo.svg" width="332" height="64" alt="eSilent" style="height:40px;width:auto;margin:6px 0;align-self:flex-start">',
                 t["es"][1], label="esilent-schallhauben.com"),
            tile("https://crossfield-labs.com", "#0E1A17", "#1F6B57", RADAR, t["cf"][0],
                 f'<p class="mk-name" style="display:flex;align-items:center;gap:12px">{CF_MARK}Crossfield Lab</p>', t["cf"][1],
                 label="crossfield-labs.com"),
        ])
        main = f"""<div class="hero">
  <div class="wrap hg">
    <div>
      <span class="kicker">{bn.e(t["kicker"])}</span>
      <h1>{bn.e(t["h1"])}</h1>
      <p class="lead">{bn.e(t["lead"])}</p>
      <div class="btns"><a class="btn" href="#marken">{t["b1"]}</a><a class="btn ghost" href="#anfrage">{t["b2"]}</a></div>
    </div>
    <figure><img src="/img/dach-alpen-gruen.webp" width="1252" height="767" alt="{bn.e(t["hero_alt"])}" fetchpriority="high"></figure>
  </div>
  <div class="wrap"><div class="facts">{facts}</div></div>
</div>

<section class="mk-sec" id="marken">
  <div class="wrap">
    <div class="mk-intro"><h2>{bn.e(t["h2"])}</h2><p>{bn.e(t["h2sub"])}</p></div>
    <div class="mk-grid">
  {tiles}
    </div>
  </div>
</section>"""
        bn.write(URL[lang][1:] + "index.html",
                 bn.page(lang, t["title"], t["desc"], URL, main, extra_head=STYLE))
    print("Seite „Unsere Marken“ gebaut (de, en, fr)")


if __name__ == "__main__":
    build()
