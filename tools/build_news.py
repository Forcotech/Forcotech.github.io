#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Baut den News-Bereich der Visitenkarte aus news/posts.json.

Neuer Beitrag:
  1. Bild nach img/news/<name>.webp legen
  2. Eintrag in news/posts.json ergänzen (slug, date, image, de/en/fr: title, alt, teaser);
     optional image_full + image_full_size [Breite, Höhe] für das große Bild auf der Beitragsseite;
     Grafiken mit Text: image / image_full / image_full_size auch je Sprache unter de/en möglich;
     bei Kopien von silent-mode.com "original": <URL> setzen
     (DE-Seite verweist per canonical auf das Original, EN bleibt eigenständig)
  3. Text als HTML-Fragment in news/_src/<slug>.de.html, .en.html und .fr.html
     (fehlt der fr-Block in posts.json, erscheint der Beitrag auf Französisch nicht)
  4. status auf "online" setzen und  python3 tools/build_news.py  ausführen

Erzeugt bzw. aktualisiert:
  - Vorschau der 3 neuesten Beiträge auf index.html, en/index.html und fr/index.html (zwischen NEWS-Markern)
  - Übersichten news/, en/news/ und fr/actualites/
  - Beitragsseiten news/<slug>/, en/news/<slug>/ und fr/actualites/<slug>/
  - sitemap.xml und den News-Abschnitt in llms.txt

Option --alle nimmt auch Entwürfe mit (nur für lokale Vorschau, nicht veröffentlichen).
"""
from startseite_anfrage import form_section  # Anfrageformular (gleich wie Startseite)
import html, json, re, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.forcotech.com"
ALLE = "--alle" in sys.argv

T = {
    "de": {
        "lang": "de", "brands": ("/marken/", "Unsere Marken"), "home": "/", "news": "/news/", "other": "en",
        "h_pre": "News und", "h_acc": "Analysen",
        "sub": "Projekte, Messungen und Hintergründe aus der Auslegung unserer Schallhauben.",
        "all": "Alle Beiträge", "back": "Alle Beiträge", "skip": "Zum Inhalt",
        "nav": [("/loesungen/", "Lösungen"), ("#methode", "Methode"), ("#beispiele", "Beispiele"), ("/schallschutz/", "Wissen"), ("/projekte-im-aufbau/", "Im Aufbau"),
                ("/news/", "News"), ("#kontakt", "Kontakt")],
        "cfg": ("https://www.forcotech.com/konfigurator/", "Planungstool"),
        "nav_label": "Hauptnavigation", "home_label": "ForCoTech Startseite",
        "title_list": "News und Analysen – ForCoTech Schallhauben",
        "desc_list": "News und Analysen von ForCoTech: Projekte, Messungen und Hintergründe zu Schallhauben für Wärmepumpen, Kälteanlagen, VRF und PV-Wechselrichter.",
        "cta_h": "Projekt anfragen",
        "cta_p": "Schicken Sie uns Gerätetyp, Anzahl und Aufstellort – oder dimensionieren Sie Ihre Haube direkt im Planungstool vor.",
        "cta_b": "Zum Planungstool", "privacy": "Datenschutz", "privacy_url": "/datenschutz/", "imprint": "Impressum", "imprint_url": "/impressum/", "other_name": "English",
        "empty": "Hier erscheinen in Kürze unsere ersten Beiträge.",
        "months": None, "locale": "de_DE", "zoom": "Grafik in voller Größe öffnen",
    },
    "en": {
        "lang": "en", "brands": ("/en/brands/", "Our brands"), "home": "/en/", "news": "/en/news/", "other": "de",
        "h_pre": "News and", "h_acc": "analyses",
        "sub": "Projects, measurements and background from the design of our acoustic enclosures.",
        "all": "All posts", "back": "All posts", "skip": "Skip to content",
        "nav": [("/en/solutions/", "Solutions"), ("#method", "Method"), ("#examples", "Examples"), ("/en/noise-control/", "Know-how"), ("/en/projects-in-progress/", "In progress"),
                ("/en/news/", "News"), ("#contact", "Contact")],
        "cfg": ("https://www.forcotech.com/konfigurator/en/", "Planning tool"),
        "nav_label": "Main navigation", "home_label": "ForCoTech home",
        "title_list": "News and analyses – ForCoTech acoustic enclosures",
        "desc_list": "News and analyses from ForCoTech: projects, measurements and background on acoustic enclosures for heat pumps, chillers, VRF and PV inverters.",
        "cta_h": "Request a project",
        "cta_p": "Send us the unit type, quantity and location – or size your enclosure straight away in the planning tool.",
        "cta_b": "Open the planning tool", "privacy": "Privacy", "privacy_url": "/en/privacy/", "imprint": "Legal notice", "imprint_url": "/en/legal-notice/", "other_name": "Deutsch",
        "empty": "Our first posts will appear here shortly.",
        "months": None, "locale": "en_GB", "zoom": "Open graphic in full size",
    },
    "fr": {
        "lang": "fr", "brands": ("/fr/marques/", "Nos marques"), "home": "/fr/", "news": "/fr/actualites/", "other": "de",
        "h_pre": "Actualités et", "h_acc": "analyses",
        "sub": "Projets, mesures et contexte issus de la conception de nos caissons acoustiques.",
        "all": "Toutes les publications", "back": "Toutes les publications", "skip": "Aller au contenu",
        "nav": [("#applications", "Applications"), ("#methode", "Méthode"), ("#exemples", "Exemples"), ("/fr/protection-acoustique/", "Guide"), ("/fr/projets-en-cours/", "En cours"),
                ("/fr/actualites/", "Actualités"), ("#contact", "Contact")],
        "cfg": ("https://www.forcotech.com/konfigurator/fr/", "Outil de planification"),
        "nav_label": "Navigation principale", "home_label": "ForCoTech – accueil",
        "title_list": "Actualités et analyses – caissons acoustiques ForCoTech",
        "desc_list": "Actualités et analyses de ForCoTech : projets, mesures et contexte sur les caissons acoustiques pour pompes à chaleur, groupes froids, VRF et onduleurs PV.",
        "cta_h": "Demander un projet",
        "cta_p": "Envoyez-nous le type d’appareil, le nombre et le lieu d’implantation – ou prédimensionnez votre caisson directement dans l’outil de planification.",
        "cta_b": "Ouvrir l’outil de planification", "privacy": "Confidentialité", "privacy_url": "/fr/confidentialite/", "imprint": "Mentions légales", "imprint_url": "/fr/mentions-legales/", "other_name": "Deutsch",
        "empty": "Nos premières publications apparaîtront ici prochainement.",
        "months": None, "locale": "fr_FR", "zoom": "Ouvrir le graphique en taille réelle",
    },
    "it": {
        "lang": "it", "brands": ("/en/brands/", "I nostri marchi"), "home": "/it/", "news": "/en/news/", "other": "en",
        "h_pre": "News e", "h_acc": "analisi",
        "sub": "", "all": "Tutti gli articoli (EN)", "back": "Tutti gli articoli", "skip": "Vai al contenuto",
        "nav": [("/it/soluzioni/", "Soluzioni"), ("#method", "Metodo"), ("#examples", "Esempi"), ("/it/protezione-acustica/", "Guida"), ("/it/tecnologia/", "Tecnologia"),
                ("/it/iot/", "IoT"), ("/en/news/", "News"), ("#contact", "Contatto")],
        "cfg": ("https://www.forcotech.com/konfigurator/it/", "Tool di progettazione"),
        "nav_label": "Navigazione principale", "home_label": "ForCoTech – home",
        "title_list": "", "desc_list": "",
        "cta_h": "Richiedete un progetto",
        "cta_p": "Inviateci tipo di apparecchio, numero e luogo di installazione – oppure predimensionate subito la cabina nel tool di progettazione.",
        "cta_b": "Apri il tool di progettazione", "privacy": "Privacy", "privacy_url": "/it/privacy/", "imprint": "Note legali", "imprint_url": "/it/note-legali/", "other_name": "English",
        "empty": "", "months": None, "locale": "it_IT", "zoom": "Apri l’immagine a grandezza intera",
    },
    "es": {
        "lang": "es", "brands": ("/en/brands/", "Nuestras marcas"), "home": "/es/", "news": "/en/news/", "other": "en",
        "h_pre": "Noticias y", "h_acc": "análisis",
        "sub": "", "all": "Todas las publicaciones (EN)", "back": "Todas las publicaciones", "skip": "Ir al contenido",
        "nav": [("/es/soluciones/", "Soluciones"), ("#method", "Método"), ("#examples", "Ejemplos"), ("/es/proteccion-acustica/", "Guía"), ("/es/tecnologia/", "Tecnología"),
                ("/es/iot/", "IoT"), ("/en/news/", "News"), ("#contact", "Contacto")],
        "cfg": ("https://www.forcotech.com/konfigurator/es/", "Herramienta de diseño"),
        "nav_label": "Navegación principal", "home_label": "ForCoTech – inicio",
        "title_list": "", "desc_list": "",
        "cta_h": "Solicite un proyecto",
        "cta_p": "Envíenos el tipo de equipo, la cantidad y la ubicación – o predimensione su cabina directamente en la herramienta de diseño.",
        "cta_b": "Abrir la herramienta de diseño", "privacy": "Privacidad", "privacy_url": "/es/privacidad/", "imprint": "Aviso legal", "imprint_url": "/es/aviso-legal/", "other_name": "English",
        "empty": "", "months": None, "locale": "es_ES", "zoom": "Abrir la imagen a tamaño completo",
    },
}
LANGS = ("de", "en", "fr", "it", "es")
NEWS_LANGS = ("de", "en", "fr")  # News-Beiträge gibt es (noch) nicht auf IT/ES
# Seiten mit italienischer/spanischer Fassung (tools/build_sprachen.py): EN-Pfad → Pfad je Sprache
IT_ES = {
    "/en/": {"it": "/it/", "es": "/es/"},
    "/en/technology/": {"it": "/it/tecnologia/", "es": "/es/tecnologia/"},
    "/en/iot/": {"it": "/it/iot/", "es": "/es/iot/"},
    "/en/legal-notice/": {"it": "/it/note-legali/", "es": "/es/aviso-legal/"},
    "/en/privacy/": {"it": "/it/privacy/", "es": "/es/privacidad/"},
    # Stufe 2 (22.11.2026)
    "/en/solutions/": {"it": "/it/soluzioni/", "es": "/es/soluciones/"},
    "/en/solutions/heat-pumps-air-conditioning/": {"it": "/it/soluzioni/pompe-di-calore-climatizzazione/",
                                                   "es": "/es/soluciones/bombas-de-calor-climatizacion/"},
    "/en/solutions/chillers-large-heat-pumps/": {"it": "/it/soluzioni/refrigeratori-grandi-pompe-di-calore/",
                                                 "es": "/es/soluciones/enfriadoras-grandes-bombas-de-calor/"},
    "/en/solutions/vrf-vrv/": {"it": "/it/soluzioni/vrf-vrv/", "es": "/es/soluciones/vrf-vrv/"},
    "/en/solutions/inverters-bess/": {"it": "/it/soluzioni/inverter-bess/", "es": "/es/soluciones/inversores-bess/"},
    "/en/solutions/noise-barriers/": {"it": "/it/soluzioni/barriere-acustiche/", "es": "/es/soluciones/pantallas-acusticas/"},
    "/en/solutions/noise-barrier-and-silencer/": {"it": "/it/soluzioni/barriera-acustica-e-silenziatore/",
                                                  "es": "/es/soluciones/pantalla-acustica-y-silenciador/"},
    "/en/hsa3/": {"it": "/it/hsa3/", "es": "/es/hsa3/"},
    "/en/data-centres/": {"it": "/it/data-center/", "es": "/es/centros-de-datos/"},
    "/en/sustainability/": {"it": "/it/sostenibilita/", "es": "/es/sostenibilidad/"},
}
LANG_NAME = {"de": "Deutsch", "en": "English", "fr": "Français", "it": "Italiano", "es": "Español"}
COUNTRY = {"de": ("Italien", "in Allianz mit"), "en": ("Italy", "in alliance with"), "fr": ("Italie", "en alliance avec"),
           "it": ("Italia", "in alleanza con"), "es": ("Italia", "en alianza con")}
LOGO_ALT = "ForCoTech – Stop Noise · Enjoy Silence · Improve Efficiency – Engineered with Absora Technology"
FOOT = "© {y} Silent Engineering di Romolo Vicari · Via Trento 22 · 23875 Osnago (LC) · {it} · P.IVA IT03833150133 · {al} ABSORA GmbH, Berlin"

CTA = """<section>
  <div class="wrap">
    <div class="contact">
      <div>
        <h2>{L[cta_h]}</h2>
        <p>{L[cta_p]}</p>
        <div class="btns" style="margin-top:18px"><a class="btn" href="{L[cfg][0]}">{L[cta_b]}</a><a class="btn" href="mailto:info@forcotech.com">info@forcotech.com</a></div>
      </div>
      <address><b>Silent Engineering di Romolo Vicari</b><br>ForCoTech · Silent-Mode<br>Via Trento 22 · 23875 Osnago (LC) · {it}<br>{mail}: <a href="mailto:info@forcotech.com">info@forcotech.com</a></address>
    </div>
  </div>
</section>
"""

e = html.escape


def fmt(d):
    y, m, dd = d.split("-")
    return f"{dd}.{m}.{y}"


def url(lang, slug=None):
    base = T[lang]["news"]
    return base + (slug + "/" if slug else "")


def load():
    posts = json.loads((ROOT / "news/posts.json").read_text(encoding="utf-8"))
    posts = [p for p in posts if ALLE or p.get("status") == "online"]
    return sorted(posts, key=lambda p: p["date"], reverse=True)


def body(slug, lang):
    f = ROOT / f"news/_src/{slug}.{lang}.html"
    return f.read_text(encoding="utf-8").strip() if f.exists() else ""


def card(p, lang, h="h3", lazy=True):
    t = p[lang]
    teaser = ""  # Kurztext nur als Meta-Beschreibung, Karten zeigen wie im Vorbild Datum + Titel
    return (f'<article class="ncard"><a href="{url(lang, p["slug"])}">'
            f'<img src="/{t.get("image", p["image"])}" width="522" height="313" alt="{e(t["alt"])}"{' loading="lazy"' if lazy else ""}>'
            f'<time datetime="{p["date"]}">{fmt(p["date"])}</time>'
            f'<{h}>{e(t["title"])}</{h}>{teaser}</a></article>')


def teaser_section(posts, lang):
    L = T[lang]
    if not posts:
        return ""
    cards = "\n      ".join(card(p, lang) for p in posts[:3])
    more = f'<p class="nmore"><a href="{L["news"]}">{L["all"]} →</a></p>'
    return f"""<section id="news">
  <div class="wrap">
    <h2 class="nh">{L["h_pre"]} <span>{L["h_acc"]}</span></h2>
    <div class="ngrid">
      {cards}
    </div>
    {more}
  </div>
</section>"""


def page(lang, title, desc, alts, main, og_image=None, extra_head="", cta=True, canon_abs=None, typ=None):
    """alts: {Sprache: Pfad} aller Fassungen dieser Seite, inkl. der eigenen."""
    L = T[lang]
    alts = dict(alts)
    if alts.get("en") in IT_ES:  # IT/ES-Fassung dieser Seite vorhanden
        for k, v in IT_ES[alts["en"]].items():
            alts.setdefault(k, v)
    canon = alts[lang]
    others = [k for k in LANGS if k != lang]
    hreflang = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{alts[k]}">' for k in LANGS if k in alts)
    # Sprachen ohne eigene Fassung dieser Seite verlinken auf ihre Startseite (ohne hreflang),
    # damit z. B. FR im Menü nie fehlt.
    target = {k: alts.get(k, T[k]["home"]) for k in others}
    switch = "\n      ".join(
        f'<a class="lang" href="{target[k]}" lang="{k}"' + (f' hreflang="{k}"' if k in alts else "") + f'>{k.upper()}</a>'
        for k in others)
    foot_lang = " · ".join(f'<a href="{target[k]}" lang="{k}">{LANG_NAME[k]}</a>' for k in others)
    nav = "\n      ".join(
        f'<a class="opt" href="{h if h.startswith("/") else L["home"] + h}">{n}</a>' for h, n in L["nav"])
    og = f'<meta property="og:image" content="{SITE}/{og_image}">' if og_image else ""
    it, al = COUNTRY[lang]
    cta_html = (form_section(lang, typ=typ) + "\n" if cta else "")
    body_typ = f' data-anfrage-typ="{typ}"' if typ else ""
    form_js = '<script src="/anfrage.js" defer></script>\n' if cta else ""
    return f"""<!doctype html>
<!-- © Silent Engineering di Romolo Vicari, Osnago (LC), Italien – Alle Rechte vorbehalten. -->
<!-- Automatisch erzeugt mit tools/build_news.py – Änderungen in news/posts.json bzw. news/_src/ vornehmen. -->
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{canon_abs or SITE + canon}">
{hreflang}
<meta property="og:type" content="{'article' if og_image else 'website'}">
<meta property="og:site_name" content="ForCoTech">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{canon}">
{og}
<meta property="og:locale" content="{L['locale']}">
<link rel="icon" href="/img/forcotech-logo.png">
<link rel="stylesheet" href="/style.css">
{extra_head}
</head>
<body{body_typ}>
<a class="skip" href="#main">{L["skip"]}</a>
<header class="top">
  <div class="wrap">
    <a class="logo" href="{L['home']}" aria-label="{L['home_label']}"><img src="/img/forcotech-logo-kompakt.png" width="285" height="120" alt="{LOGO_ALT}"></a>
    <nav class="nav" aria-label="{L['nav_label']}">
      {nav}
      <a class="cta" href="{L['cfg'][0]}">{L['cfg'][1]}</a>
      {switch}
    </nav>
  </div>
</header>

<main id="main">
{main}
{cta_html}</main>

<footer>
  <div class="wrap">
    <div class="fbrand"><img src="/img/forcotech-logo.png" width="415" height="231" alt="ForCoTech – Stop Noise · Enjoy Silence · Improve Efficiency – Engineered with Absora Technology" loading="lazy"><a href="mailto:info@forcotech.com">info@forcotech.com</a></div>
    <span>{FOOT.format(y=date.today().year, it=it, al=al)}</span>
    <span><a href="{L['brands'][0]}">{L['brands'][1]}</a> · <a href="{L['imprint_url']}">{L["imprint"]}</a> · <a href="{L['privacy_url']}">{L["privacy"]}</a> · {foot_lang}</span>
  </div>
</footer>
{form_js}</body>
</html>
"""


def write(rel, text):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def build():
    posts = load()
    for lang in NEWS_LANGS:
        L = T[lang]
        lposts = [p for p in posts if lang in p]  # Beiträge ohne Übersetzung fehlen in dieser Sprache
        # Übersicht
        if lposts:
            grid = "\n      ".join(card(p, lang, "h2", lazy=i > 2) for i, p in enumerate(lposts))
            grid = f'<div class="ngrid">\n      {grid}\n    </div>'
        else:
            grid = f'<p class="sub">{L["empty"]}</p>'
        main = f"""<section class="nlist">
  <div class="wrap">
    <h1 class="nh">{L["h_pre"]} <span>{L["h_acc"]}</span></h1>
    <p class="sub">{L["sub"]}</p>
    {grid}
  </div>
</section>"""
        write(url(lang)[1:] + "index.html",
              page(lang, L["title_list"], L["desc_list"], {k: url(k) for k in NEWS_LANGS}, main))

        # Beitragsseiten
        for p in lposts:
            t = p[lang]
            desc = t.get("teaser") or t["title"]
            ld = json.dumps({
                "@context": "https://schema.org", "@type": "BlogPosting", "headline": t["title"],
                "datePublished": p["date"], "dateModified": p.get("updated", p["date"]),
                "inLanguage": lang, "image": f"{SITE}/{t.get('image_full', p.get('image_full', t.get('image', p['image'])))}", "mainEntityOfPage": (p.get("original") if lang == "de" and p.get("original") else SITE + url(lang, p["slug"])),
                "author": {"@type": "Person", "name": "Romolo Vicari"},
                "publisher": {"@id": f"{SITE}/#org", "@type": "Organization", "name": "Silent Engineering di Romolo Vicari",
                              "logo": {"@type": "ImageObject", "url": f"{SITE}/img/forcotech-logo.png"}},
            }, ensure_ascii=False)
            content = body(p["slug"], lang)
            orig = p.get("original") if lang == "de" else None  # DE = Kopie des Originals, EN = eigene Übersetzung
            if p.get("original"):
                note = {"de": "Zuerst erschienen auf", "en": "Originally published in German on",
                        "fr": "Publié initialement en allemand sur"}[lang]
                content += f'\n<p class="norig">{note} <a href="{e(p["original"])}">silent-mode.com</a></p>'
            # optional: eigenes Bild in voller Größe für die Beitragsseite (image_full, image_full_size)
            # je Sprache überschreibbar: de/en.image, de/en.image_full, de/en.image_full_size (Grafiken mit Text)
            full = t.get("image_full", p.get("image_full", t.get("image", p["image"])))
            fw, fh = t.get("image_full_size", p.get("image_full_size", [522, 313]))
            main = f"""<article class="npost">
  <div class="wrap">
    <p class="nback"><a href="{url(lang)}">← {L["back"]}</a></p>
    <time datetime="{p["date"]}">{fmt(p["date"])}</time>
    <h1>{e(t["title"])}</h1>
    <figure><a href="/{full}" title="{L["zoom"]}"><img src="/{full}" width="{fw}" height="{fh}" alt="{e(t["alt"])}" fetchpriority="high"></a></figure>
    <div class="nbody">
{content}
    </div>
  </div>
</article>"""
            write(url(lang, p["slug"])[1:] + "index.html",
                  page(lang, f'{t["title"]} – ForCoTech', desc,
                       {k: url(k, p["slug"]) for k in NEWS_LANGS if k in p}, main, og_image=t.get("image", p["image"]), canon_abs=orig,
                       extra_head=f'<script type="application/ld+json">{ld}</script>'))

        # Startseite
        home = ROOT / ("index.html" if lang == "de" else f"{lang}/index.html")
        s = home.read_text(encoding="utf-8")
        block = "<!-- NEWS:START (automatisch, tools/build_news.py) -->\n" + teaser_section(lposts, lang) + "\n<!-- NEWS:END -->"
        s, n = re.subn(r"<!-- NEWS:START.*?<!-- NEWS:END -->", block, s, flags=re.S)
        if n != 1:
            sys.exit(f"NEWS-Marker in {home} nicht gefunden")
        home.write_text(s, encoding="utf-8")

    # Sitemap: jede URL mit allen Sprachfassungen (hreflang)
    today = date.today().isoformat()
    def group(alts, lm, skip=()):
        out = []
        alts = dict(alts)
        for k, v in IT_ES.get(alts.get("en"), {}).items():  # IT/ES-Fassung vorhanden (tools/build_sprachen.py)
            alts.setdefault(k, v)
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{SITE}{v}"/>' for k, v in alts.items())
        for k, v in alts.items():
            if k not in skip:
                out.append(f'  <url><loc>{SITE}{v}</loc><lastmod>{lm}</lastmod>{links}</url>')
        return out
    lines = []
    lines += group({"de": "/", "en": "/en/", "fr": "/fr/", "it": "/it/", "es": "/es/"}, today)
    lines += group({"de": "/technik/", "en": "/en/technology/", "fr": "/fr/technique/", "it": "/it/tecnologia/", "es": "/es/tecnologia/"}, today)
    lines += group({"de": "/h-serie/", "en": "/en/h-series/"}, today)
    lines += group({"de": "/rechenzentren/", "en": "/en/data-centres/", "fr": "/fr/centres-de-donnees/"}, today)
    lines += group({"de": "/iot/", "en": "/en/iot/", "fr": "/fr/iot/", "it": "/it/iot/", "es": "/es/iot/"}, today)  # tools/build_iot.py
    lines += group({"de": "/grosswaermepumpen/", "en": "/en/large-heat-pumps/", "fr": "/fr/grandes-pompes-a-chaleur/", "it": "/it/grandi-pompe-di-calore/", "es": "/es/grandes-bombas-de-calor/"}, today)  # tools/build_grosswaermepumpen.py
    lines += group({"de": "/adiabatik/", "en": "/en/adiabatic-precooling/", "fr": "/fr/pre-refroidissement-adiabatique/"}, today)
    lines += group({"de": "/nachhaltigkeit/", "en": "/en/sustainability/", "fr": "/fr/durabilite/"}, today)  # tools/build_nachhaltigkeit.py
    lines += group({"de": "/loesungen/schallwand-kulisse/", "en": "/en/solutions/noise-barrier-and-silencer/", "fr": "/fr/ecran-et-silencieux/"}, today)  # tools/build_schallwand_kulisse.py
    lines += group({"de": "/projekte-im-aufbau/", "en": "/en/projects-in-progress/", "fr": "/fr/projets-en-cours/"}, today)  # tools/build_aufbau.py
    lines += group({"de": "/marken/", "en": "/en/brands/", "fr": "/fr/marques/"}, today)  # tools/build_marken.py
    lines += group({"de": "/atex-r290/", "en": "/en/atex-r290/", "fr": "/fr/atex-r290/", "it": "/it/atex-r290/", "es": "/es/atex-r290/"}, today)  # ATEX-Konzept R290 (Handseite atex-r290/index.html, 3D mit /schallschutz/three.min.js)
    lines += group({"de": "/leitfaden/"}, today)  # Praxisleitfaden (Handseite leitfaden/index.html, PDF in downloads/)
    lines += group({"de": "/schallschutz/", "en": "/en/noise-control/", "fr": "/fr/protection-acoustique/", "it": "/it/protezione-acustica/", "es": "/es/proteccion-acustica/"}, today)  # Schallschutz-App (PWA; DE Handseite, EN/FR/IT/ES erzeugt mit Werkzeug app/i18n, siehe README)
    # Lösungsseiten und HSA3 (tools/build_loesungen.py)
    import build_loesungen as bl
    lines += group({"de": "/loesungen/", "en": "/en/solutions/"}, today)
    for p in bl.PAGES.values():
        lines += group(dict(p["url"]), today)
    lines += group(dict(bl.HSA3["url"]), today)
    lines += group({k: url(k) for k in NEWS_LANGS}, today)
    lines += group({"de": "/impressum/", "en": "/en/legal-notice/", "fr": "/fr/mentions-legales/", "it": "/it/note-legali/", "es": "/es/aviso-legal/"}, today)
    lines += group({"de": "/datenschutz/", "en": "/en/privacy/", "fr": "/fr/confidentialite/", "it": "/it/privacy/", "es": "/es/privacidad/"}, today)
    for p in posts:
        # DE-Kopien von silent-mode.com verweisen per canonical auf das Original -> nicht in die Sitemap
        lines += group({k: url(k, p["slug"]) for k in NEWS_LANGS if k in p}, p.get("updated", p["date"]),
                       skip=("de",) if p.get("original") else ())
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(lines) + "\n</urlset>\n")

    # llms.txt
    f = ROOT / "llms.txt"
    s = f.read_text(encoding="utf-8")
    items = "\n".join(
        f'- [{p["en"]["title"]}]({SITE}{url("en", p["slug"])}) ({p["date"]}, Deutsch: {SITE}{url("de", p["slug"])})' if "en" in p
        else f'- [{p["de"]["title"]}]({SITE}{url("de", p["slug"])}) ({p["date"]}, nur Deutsch)' for p in posts)
    block = f"<!-- NEWS:START -->\n## News and analyses\n- [News (Deutsch)]({SITE}/news/) · [News (English)]({SITE}/en/news/) · [Actualités (Français)]({SITE}/fr/actualites/)\n{items}\n<!-- NEWS:END -->"
    if "<!-- NEWS:START -->" in s:
        s = re.sub(r"<!-- NEWS:START -->.*?<!-- NEWS:END -->", block, s, flags=re.S)
    else:
        s = s.rstrip() + "\n\n" + block + "\n"
    f.write_text(s, encoding="utf-8")
    import toolleiste  # Tool-Leiste oben auf allen Seiten – immer zuletzt
    toolleiste.setzen(ROOT)
    print(f"{len(posts)} Beitrag/Beiträge gebaut" + (" (inkl. Entwürfe)" if ALLE else ""))


if __name__ == "__main__":
    build()
