# www.forcotech.com

**Zuerst lesen:** `CLAUDE.md` (Arbeitsregeln). Vor jeder Veröffentlichung: `python3 tools/check.py`.

Firmenseite (Visitenkarte) von ForCoTech / Silent-Mode – Silent Engineering di Romolo Vicari, Osnago (LC), Italien.
Live (eigene Domain, seit 14.10.2026): https://www.forcotech.com/ – Repository forcotech.github.io mit CNAME-Datei.
Deutsch: https://www.forcotech.com/ · English: https://www.forcotech.com/en/ · Français: https://www.forcotech.com/fr/ ·
Italiano: https://www.forcotech.com/it/ · Español: https://www.forcotech.com/es/
Konfigurator: https://www.forcotech.com/konfigurator/

© Silent Engineering di Romolo Vicari. Alle Rechte vorbehalten. Texte, Bilder und Gestaltung dürfen ohne
schriftliche Genehmigung nicht vervielfältigt oder weiterverwendet werden.

## Alte Adressen der früheren forcotech.com-Website

Weiterleitungsseiten für bekannte alte Adressen (z. B. /contact.html, /blog/…) und die 404-Seite mit
Muster-Weiterleitungen erzeugt `python3 tools/build_redirects.py`. Neue alte Adressen (z. B. aus der Google
Search Console, „Nicht gefunden (404)“) dort in `OLD` eintragen und das Skript erneut ausführen.

## Italienisch und Spanisch (it/, es/)

Seit 22.11.2026 (Stufe 1): Startseite, Technik, IoT, Impressum, Datenschutz – /it/, /it/tecnologia/, /it/iot/,
/it/note-legali/, /it/privacy/ bzw. /es/, /es/tecnologia/, /es/iot/, /es/aviso-legal/, /es/privacidad/.
Stufe 2 (22.11.2026): Lösungen (/it/soluzioni/, /es/soluciones/ mit den sechs Lösungsseiten), HSA3 (/it/hsa3/,
/es/hsa3/) und Rechenzentren (/it/data-center/, /es/centros-de-datos/). Seitenliste mit IT/ES-Pfaden in
`IT_ES` (tools/build_news.py); page() und die Sitemap ergänzen IT/ES daraus automatisch, die DE/EN/FR-Fassungen
bekommen IT/ES in Sprachumschalter und hreflang beim nächsten Lauf ihres Build-Skripts. Reine Zahlen in Tabellen
werden ins Format 1.234,5 umgesetzt; „(EN)“ an Links verschwindet, sobald das Ziel übersetzt ist.
Akustik-Texte nennen bei TA Lärm, Tonhaltigkeit und Wind zusätzlich die Regeln in Italien (Legge 447/1995,
criterio differenziale, DM 16/03/1998, NTC 2018) bzw. Spanien (Ley 37/2003, RD 1367/2007, CTE DB SE-AE).
Erzeugt aus den fertigen EN-Seiten mit `python3 tools/build_sprachen.py` (Wörterbücher `tools/sprachen/it.json`,
`es.json`: englischer Text → Übersetzung). Kopf, Navigation, Formular und Fuß aus tools/build_news.py (`T["it"]`,
`T["es"]`, Seitenliste `IT_ES`), Claim und Formular der Startseiten aus tools/startseite_anfrage.py. Die IT/ES-Seiten
nicht von Hand ändern – Text im Wörterbuch korrigieren, Skript erneut ausführen. Neue englische Texte meldet
`python3 tools/build_sprachen.py --report` (Datei `tools/sprachen/missing-<lang>.json`, nicht einchecken).
News gibt es nicht auf IT/ES (`NEWS_LANGS`); Links auf noch nicht übersetzte Seiten führen mit „(EN)“ auf Englisch.
Noch englisch (Links mit „(EN)“): H-Serie, Adiabatik, Nachhaltigkeit, Projekte im Aufbau, News; Grafiken, Zeichnungen
und Videos mit Text. Reihenfolge: zuerst die EN-Builds, dann `build_sprachen.py`, zuletzt `build_news.py`.

## Startseite und Technik-Seite

Die Startseiten (index.html, en/index.html, fr/index.html) führen kurz durch Nutzen, Einsatzbereiche, Vorteile,
Beispiele und Ablauf. Die technischen Abschnitte (HSA3, Luftführung, Auslegung, Bauweise, R290) stehen auf eigenen
Seiten /technik/, /en/technology/, /fr/technique/: Inhalt in technik/_src/<sprache>.html bearbeiten, dann
`python3 tools/build_technik.py`. Navigation und Sitemap kommen aus tools/build_news.py.
Im Abschnitt Bauweise steht die Montage-Animation einer Modulhaube (#montage-video): je Sprache
`img/schallhaube-aufbau/montage-modulhaube-<de|en|fr>.mp4` (1280 × 720, 53 s, ohne Ton, startet erst auf Klick) mit Poster `.webp`.
Darunter die Animation zur Lufttrennung (#lufttrennung-video): `img/schallhaube-aufbau/lufttrennung-<de|en|fr>.mp4`
(1280 × 720, 36 s, mit illustrativem Ventilatorgeräusch, startet erst auf Klick) mit Poster `.webp`.
Darunter die Strömungssimulation (#stroemung-video): `img/schallhaube-aufbau/stroemung-lufttrennung-<de|en|fr>.mp4`
(1280 × 720, 46 s, ohne Ton, 2D-Simulation mit angenommenen Werten, als Schätzung gekennzeichnet) mit Poster `.webp`.
Darunter das drehbare 3D-Modell (#modell-3d): `3d/schallhaube-luftfuehrung.html` (eigenständige Seite, ca. 2 MB, three.js eingebettet, keine externen Dienste, noindex; Sprache DE/EN/FR/IT/ES aus der einbettenden Seite), wird erst auf Klick als iframe geladen, Vorschaubild `img/schallhaube-aufbau/modell-3d-luftfuehrung.webp`. Anonymisiertes Beispiel (Kaltwassersatz mit 12 bzw. 8 Ventilatoren, Zuluft unten seitlich, Abluft nur über das Dach).
Darunter das zweite 3D-Modell (#modell-3d-dach): `3d/schallhaube-dachansaugung.html` (ca. 0,7 MB, three.js eingebettet, noindex, DE/EN/FR/IT/ES aus der einbettenden Seite), auf Klick als iframe, Vorschaubild `img/schallhaube-aufbau/modell-3d-dachansaugung.webp`. Anonymisiertes Beispiel (luftgekühlter Kaltwassersatz ca. 55 kW, Einzel- und Doppelhaube): Wände geschlossen, Lufteintritt über Zuluftkästen im Dach, Abluft über HSA3-Röhrenkulisse im geschlossenen Kasten.

Vor dem R290-Abschnitt steht der Bildabschnitt „So ist eine Haube der H-Serie aufgebaut“ (Klassen `.hb*`, Foto
`img/praxis/hsa3-decke-waende.webp`) in allen fünf Sprachen; derselbe Abschnitt steht auf der H-Serie-Seite (DE/EN).

Interaktive Elemente (28.12.2026): Flächenrechner, Vergleichsregler ohne/mit Lufttrennung und R290-Stufenleiste. In
`technik/_src/` stehen nur Platzhalter `<!-- TI:… -->`; Markup und Texte aller fünf Sprachen in `tools/technik_interaktiv.py`,
Verhalten in `technik-interaktiv.js`, Gestaltung in `style.css` (`.ti-*`). Alarmschwellen nur in der Tabelle `.r290-steps`
ändern – die Stufenleiste liest sie dort aus.

## Produktseite H-Serie

/h-serie/ und /en/h-series/ (keine französische Fassung): Inhalt in hserie/_src/de.html bzw. en.html bearbeiten,
dann `python3 tools/build_hserie.py`. Die FAQ-Daten (FAQPage) werden aus den <details>-Fragen erzeugt.
Seit 30.10.2026 nicht mehr im Hauptmenü; erreichbar über Lösungen und die Startseite.

## KI-Assistent

`ki-assistent/laden.js` lädt das Widget `ki-assistent/ki-assistent.js` (Agent-ID, Stimme, Ausweich-Leisten stehen nur dort).
Eingebunden über `anfrage.js` auf allen Seiten mit Anfrageformular, direkt auf ATEX-Konzept, Schallschutz-App und Leitfaden
(alle Sprachen) sowie im Konfigurator (dort `tools/pwa_build.py`). Das Widget übergibt dem Agenten Titel und Pfad der Seite
(Variable `seite`), nie Parameter oder Anker.

## Data-Center-Lösungen

/rechenzentren/, /en/data-centres/, /fr/centres-de-donnees/: Inhalt in rechenzentren/_src/de.html, en.html bzw. fr.html
bearbeiten, dann `python3 tools/build_rechenzentren.py`. Die englischen und französischen Zeichnungen
(img/rechenzentren/*-en.svg, *-fr.svg) erzeugt das Skript aus den deutschen SVGs über die Tabelle SVG_TXT.
Der Abschnitt „Rezirkulation“ zeigt gerenderte Bilder aus `img/rechenzentren/rezirkulation/` (Blender); `rezirkulation.js` bewegt die
Stromlinien (`data-rez`, Daten in `stroemung.json`) und dreht die Rundumansicht (`data-rez-rot`, `r00`–`r35`). Prinzipdarstellung, keine Simulation.

## IoT-Services (LoRaWAN-Monitoring)

/iot/, /en/iot/, /fr/iot/: Inhalt in iot/_src/de.html, en.html bzw. fr.html bearbeiten, dann
`python3 tools/build_iot.py`. Das Systemschema img/iot/lorawan-system-<sprache>.svg erzeugt das Skript selbst
(Texte in SVG_TXT). Anfrage-Vorauswahl „iot“ (Formularoption in tools/startseite_anfrage.py).
Auf der Seite ersetzt `iot-anim.js` das Schema durch eine interaktive Animation (Szenarien Normalbetrieb,
Schalldämpfer zugesetzt, Kältemittel-Leck; Sensoren anklickbar; Texte DE/EN/FR/IT/ES im Skript, Beispielwerte).
Gilt für das Schema oben und die große Grafik weiter unten (`data-iot-anim`). Ohne JavaScript bleibt das SVG-Bild;
bei „Bewegung reduzieren“ steht die Animation still. IT/ES-Bilder (Schema, Beispielgrafiken) erzeugt build_iot.py
ebenfalls; build_sprachen.py setzt …-en.svg auf die IT/ES-Fassung, wo es sie gibt. Lage der Elemente wie in
`svg()` – bei Änderungen am Schema beide anpassen.

## Adiabatik-Modul

/adiabatik/, /en/adiabatic-precooling/, /fr/pre-refroidissement-adiabatique/: Inhalt in adiabatik/_src/de.html, en.html bzw. fr.html
bearbeiten, dann `python3 tools/build_adiabatik.py`. Die Prinzipskizze img/adiabatik/*.svg erzeugt das Skript (Beschriftungen in LBL).
Karte auf den Startseiten index.html, en/index.html, fr/index.html; Sitemap-Eintrag in tools/build_news.py.

## Nachhaltigkeit mit HSA3

/nachhaltigkeit/, /en/sustainability/, /fr/durabilite/: Inhalt in nachhaltigkeit/_src/de.html, en.html bzw. fr.html
bearbeiten, Kopf (Titel, Einleitung, Kennzahlen) in der Tabelle TXT, dann `python3 tools/build_nachhaltigkeit.py`.
Nur bereits veröffentlichte Werte; das Energie-Rechenbeispiel ist als Schätzung mit Annahmen gekennzeichnet.
Abschnitt „Modularer Rückbau“ (#rueckbau, EN #dismantling, FR #demontage) mit Rückbau-Animation: je Sprache
`img/schallhaube-aufbau/rueckbau-modulhaube-<de|en|fr>.mp4` (1280 × 720, 52 s, ohne Ton, startet erst auf Klick) mit Poster `.webp`;
dasselbe Video im Abschnitt Kreislaufwirtschaft der Rechenzentrums-Seiten (#kreislauf, EN #circularity, FR #circularite).
Verlinkt von der HSA3-Seite (Karte unter „Einsatz“) und vom Abschnitt Nachhaltigkeit der Technik-Seiten; Sitemap-Eintrag
in tools/build_news.py. Die FR-Fassung verlinkt mangels FR-Lösungs- und HSA3-Seiten auf /fr/technique/.

## Spezialthema Schallwand + Abluft-Schalldämpfer

/loesungen/schallwand-kulisse/, /en/solutions/noise-barrier-and-silencer/, /fr/ecran-et-silencieux/: Inhalt in
schallwand-kulisse/_src/de.html, en.html bzw. fr.html bearbeiten, dann `python3 tools/build_schallwand_kulisse.py`
(Zeichnungen img/schallwand-kulisse/*.svg aus der Tabelle LBL). Musterauslegung mit Werten aus dem Konfigurator
(Schallwand mit Option RK-200, Rechenstand 28.10.2026) – bei Änderungen am Rechenkern nachziehen. Link „Beispiel im
Konfigurator öffnen“ übergibt Gerät und L_WA (`?sd=1&L=…`). Karte auf den Startseiten, Hinweis auf der Seite Schallwände,
Sitemap-Eintrag in tools/build_news.py.
Im Abschnitt „Zwei Schallwege“ (#rk280) steht die Animation zum Abluft-Schalldämpfer RK-280 auf einem Rückkühler (Musterauslegung ohne
Kundenbezug): je Sprache `img/schallhaube-aufbau/abluft-schalldaempfer-rk280-<de|en|fr>.mp4` (1280 × 720, 53 s, ohne Ton, startet erst auf
Klick) mit Poster `.webp`; IT/ES zeigen die englische Fassung. Dämpfungs- und L_WA-Werte im Video sind als Schätzung gekennzeichnet.

## Lösungsseiten und HSA3-Seite

Übersicht /loesungen/ (EN /en/solutions/), je eine Seite pro Anwendung – Wärmepumpen & Klimaanlagen, VRF/VRV,
Chiller & Groß-Wärmepumpen, Wechselrichter & BESS, Schallwände – jeweils direkt mit dem passenden Teil des
Konfigurators verlinkt, dazu /hsa3/ (EN /en/hsa3/) mit Aufbau, Wirkprinzip, Kennwerten und Vergleich. Keine FR-Fassung.

- Kopf (Titel, Beschreibung, Einleitung, Bild, Kennzahlen, Konfigurator-Link): Tabelle `PAGES` / `HSA3` in tools/build_loesungen.py
- Hauptteil: loesungen/_src/<id>.de.html / .en.html, Übersicht loesungen/_src/uebersicht.<sprache>.html, HSA3 hsa3/_src/<sprache>.html
- Zeichnungen img/loesungen/*.svg (DE und -en) erzeugt `python3 tools/svg_loesungen.py`

Abschnitt „Messwerte im Hallraum“ (#hallraum) auf der HSA3-Seite: Daten und Texte in tools/build_hallraum.py
(Prüfbericht BeSB/ABSORA 02/2026, Veröffentlichung mit ABSORA abgestimmt, PDF in downloads/), setzt den Block in
hsa3/_src/de.html und en.html ein – `python3 tools/build_hallraum.py`.

- 3D-Modelle und Auslegung der CM-Serie auf /loesungen/chiller-grosswaermepumpen/ (bisher nur DE): Verhalten `cm-serie.js`, Gestaltung
  `cm-serie.css`; Three.js kommt aus `schallschutz/three.min.js`. Die Übergabe ins Planungstool nutzt `?src=cm&…`.

Danach `python3 tools/build_loesungen.py` und zuletzt `python3 tools/build_news.py` (Navigation, Sitemap).
Hauptmenü (Lösungen · Methode · Beispiele · Wissen → Schallschutz-App · Im Aufbau · News · Kontakt) steht in tools/build_news.py (nav), auf den Startseiten index.html, en/index.html, fr/index.html und auf leitfaden/index.html.

## Projekte im Aufbau

/projekte-im-aufbau/, /en/projects-in-progress/, /fr/projets-en-cours/ (Menüpunkt „Im Aufbau“) und der Block
„Gerade im Aufbau“ auf den Startseiten (zwischen `<!-- AUFBAU:START -->` und `<!-- AUFBAU:END -->`). Daten in
`tools/aufbau.json` (neuester Eintrag oben, Texte DE/EN/FR, Status, Datum des Stands, `"fertig": true` für Abgeschlossenes),
Fotos in `img/aufbau/` (neutral zugeschnitten: keine Kundennamen, Standorte, erkennbaren Gebäude; WebP, max. 1000 px;
Panoramafotos mit `"breit": true`; optional `"video"` je Projekt: MP4 1280 × 720 ohne Ton + Poster je Sprache in `img/aufbau/`, erscheint in der Projektkarte und oben im Startseiten-Block, startet erst auf Klick). Wird wöchentlich aktualisiert. Danach `python3 tools/build_aufbau.py` und `python3 tools/build_news.py`.

## Unsere Marken

/marken/, /en/brands/, /fr/marques/: Überblick über die vier Marken von Silent Engineering (Silent-Mode, ForCoTech, eSilent,
Crossfield Lab) nach dem Entwurf „Silent Engineering Einstiegsseite“, im ForCoTech-Look. Texte in der Tabelle TXT in
tools/build_marken.py, dann `python3 tools/build_marken.py` und `python3 tools/build_news.py` (Sitemap). Link „Unsere Marken“
im Fuß aller Unterseiten (`T[...]["brands"]` in tools/build_news.py; IT/ES verlinken auf die englische Fassung), der
Startseiten DE/EN/FR (Handseiten), der IT/ES-Startseiten (tools/build_sprachen.py) und des Leitfadens. eSilent-Logo und
-Bild in img/marken/.

## Leitfaden Schallschutz für Rechenzentren (PDF)

Download-Band (rot, mit Titelbild) direkt unter dem Hero der Startseiten und oben auf den Rechenzentren-Seiten, alle fünf
Sprachen, zwischen `<!-- LEITFADEN-RZ:START -->` und `<!-- LEITFADEN-RZ:END -->`. Texte, Seitenzahlen und PDF-Namen in
`tools/leitfaden_rz.py`; `python3 tools/leitfaden_rz.py` setzt das Band in die DE/EN/FR-Startseiten und in
rechenzentren/_src/*.html (danach build_rechenzentren.py), build_sprachen.py ersetzt es für IT/ES. PDFs in downloads/
(`forcotech-…-rechenzentren-de.pdf`, `…-data-centres-en.pdf`, `…-centres-de-donnees-fr.pdf`, `…-data-center-it.pdf`,
`…-centros-de-datos-es.pdf`), Titelbilder img/leitfaden-rz-<sprache>.webp.

## Leitfaden Schallschutz für VRF- und VRV-Anlagen (PDF)

Fünf Sprachen in downloads/ (`forcotech-…-vrf-vrv-<sprache>.pdf`), Titelbilder img/leitfaden-vrf-<sprache>.webp. Texte und PDF-Namen
in `tools/leitfaden_vrf.py`: Band oben auf den Lösungsseiten VRF/VRV (DE/EN/IT/ES), Textlink in der Linkzeile aller Startseiten.
Reihenfolge: `leitfaden_vrf.py`, `build_loesungen.py`, `build_sprachen.py`, `build_news.py`.

Interaktive Seite **/grosswaermepumpen/** (fünf Sprachen): Quelle `grosswaermepumpen/_src/de.html`, Übersetzungen `grosswaermepumpen/_src/texte.txt`, `grosswaermepumpen.css`,
`grosswaermepumpen.js`, Daten `grosswaermepumpen/daten.json` (ohne Hersteller). Leitfaden-Band und Verweise: `tools/leitfaden_gwp.py`.
Reihenfolge: `leitfaden_gwp.py`, `build_loesungen.py`, `build_grosswaermepumpen.py`, `build_sprachen.py`, `build_news.py`.

## Praxisleitfaden (PDF)

/leitfaden/ (nur Deutsch, handgeschriebene Seite) mit Download `downloads/forcotech-leitfaden-schallschutz-hvac.pdf`.
Das PDF ist die auf das ForCoTech-Layout (schwarz/rot, Logo, forcotech.com) umgestellte Fassung des Leitfadens
von Silent Engineering; Umstellskript liegt außerhalb des Repositorys.

## Tool-Leiste (alle Seiten)

Schmale Zeile ganz oben mit Links zu TGA-Planungstool, BESS-Planung (eSilent) und Schallschutz-App, gleich auf forcotech.com,
esilent-schallhauben.com und silent-mode.com. Texte, Ziele und Gestaltung nur in `tools/toolleiste.py`; `tools/build_news.py`
setzt sie zuletzt in alle Seiten (zwischen `<!-- TOOLLEISTE:START -->` und `<!-- TOOLLEISTE:END -->`) und schreibt
`toolleiste.css`. `tools/check.py` meldet Seiten mit fehlender oder veralteter Leiste. Das Skript liegt gleichlautend im
Konfigurator-Repository, von dort werden die beiden anderen Websites gesetzt. Der Hinweis „Standort noch offen?“ (`.bessplan`)
steht in loesungen/_src/wechselrichter.*.html und news/_src/schallschutz-bess-r290-hsa3.*.html.

## Startseite: TGA-Planungstool & Auslegungsrechner

Abschnitt `#planungstool` auf allen fünf Startseiten (zwischen `<!-- PLANUNGSTOOL:START -->` und `<!-- PLANUNGSTOOL:END -->`,
direkt nach dem Download-Band Leitfaden Rechenzentren): stellt den Konfigurator als Vorauslegungs-Werkzeug für Fachplaner vor
(Akustik, Luftführung, Windlast, Kältemittel, Auslegungsblatt, Ausschreibungstext, IFC/3D, Gerätebibliothek) mit
Hinweis „Vorauslegung“. Texte DE/EN/FR/IT/ES in `tools/startseite_planungstool.py`; `python3 tools/startseite_planungstool.py`
setzt den Block in DE/EN/FR, build_sprachen.py setzt ihn für IT/ES (nicht über das Wörterbuch). Nur Funktionen nennen, die im
Konfigurator live sind. Seit 12.12.2026 heißt der Menüknopf „Planungstool“ (EN Planning tool, FR Outil de planification,
IT Tool di progettazione, ES Herramienta de diseño; `T[...]["cfg"]` in tools/build_news.py). Gestaltung am Ende von `style.css`.

## Startseite: Schallschutz-App

Abschnitt `#schallschutz-app` auf allen fünf Startseiten (zwischen `<!-- SCHALLSCHUTZAPP:START -->` und
`<!-- SCHALLSCHUTZAPP:END -->`, direkt nach dem Planungstool-Block): Hinweis auf die Schallschutz-App mit Inhaltsliste,
Knöpfen „App öffnen“ und „Strömungssimulation ansehen“ und Bildschirmfoto der 3D-Ansicht
(`img/schallschutz-app/app-3d-<sprache>.webp`). Texte DE/EN/FR/IT/ES in `tools/startseite_schallschutz.py`;
`python3 tools/startseite_schallschutz.py` setzt den Block in DE/EN/FR, build_sprachen.py für IT/ES. Gestaltung am Ende von `style.css`.

## Startseite: Claim und Anfrageformular

Claim im Kopf („Ruhe für die Nachbarn. Leistung für die Anlage.“, mit Suchbegriff-Zeile im selben <h1>) und das
Anfrageformular im Kontaktbereich der Startseiten DE/EN/FR setzt `python3 tools/startseite_anfrage.py` (Texte im Skript,
wiederholbar). Versandlogik `anfrage.js` (FormSubmit, gleicher Zugang wie der Konfigurator, Empfänger info@forcotech.com;
bei Fehler Text zum Kopieren bzw. als E-Mail), Gestaltung am Ende von `style.css`.
Fotos vom Aufstellort (seit 13.12.2026): bis 6 Bilder, im Browser auf max. 1600 px verkleinert und als JPEG neu kodiert
(Metadaten wie GPS fallen dabei weg), Versand als `foto_1…foto_6` zusammen mit dem Datenblatt (FormSubmit: alle Dateien
zusammen max. 10 MB).
Dasselbe Formular steht seit 23.10.2026 als Abschluss auf allen Unterseiten (Abschnitt `#anfrage`, aus `form_section()` in
`tools/startseite_anfrage.py`, eingebunden über `page()` in tools/build_news.py). Vorauswahl „Anlagentyp“: `page(..., typ="pv")`
setzt `data-anfrage-typ` am <body>; Knöpfe mit `href="#anfrage" data-typ="bess"` wählen beim Klick um.
Impressum und Datenschutzerklärung DE/EN/FR: Texte in tools/build_legal.py, dann `python3 tools/build_legal.py`
(seit 29.10.2026 mit dem Live-Stand abgeglichen, inkl. YouTube-Absatz).

## Prüfung vor dem Veröffentlichen

    python3 tools/check.py      # wenige Sekunden: Links, Bilder, Sitemap, Titel/Beschreibung, CNAME

Läuft in Zweigen und Pull Requests automatisch (`.github/workflows/pruefung.yml`) und bei jedem Push auf `main` vor der
Veröffentlichung (`.github/workflows/veroeffentlichen.yml`): Nur wenn die Prüfung besteht, werden die Seiten
veröffentlicht – ohne `tools/`, `_src/`, README und CLAUDE.md; die zusammengestellten Seiten werden dabei noch einmal
geprüft (`tools/check.py --root _site`). Voraussetzung: Settings → Pages → Source „GitHub Actions“.

## Schallschutz-App (PWA)

/schallschutz/ (Deutsch, Seite `schallschutz/index.html`) sowie /en/noise-control/, /fr/protection-acoustique/,
/it/protezione-acustica/ und /es/proteccion-acustica/: interaktive Übersicht zu Anlagentypen,
Luftführung, Schallquellen, Frequenzen, Maßnahmen, Enteisung, Körperschall, Kältemitteln (R290, A2L, A1, CO₂, NH₃ mit
UEG-Rechner), Schallhauben, Schallwänden und dem Abluft-Schalldämpfer RK-200 mit drehbaren
3D-Modellen (three.js r128, lokal in `schallschutz/three.min.js`) und Rechnern. Installierbar als Web-App über
`schallschutz/manifest.webmanifest` und `schallschutz/sw.js` (Offline-Cache). Schriften lokal in `schallschutz/fonts/`,
keine externen Dienste. Nach jeder Änderung an der App in `sw.js` die Konstante `VERSION` hochzählen, damit installierte
Apps die neue Fassung laden. Jede Sprachfassung hat eigenes `manifest.webmanifest` und `sw.js` (Cache-Präfix
`schallschutz-<sprache>-v…`; jeder Service Worker löscht nur seine eigenen Caches) und nutzt three.js, Schriften und
Icons aus `schallschutz/`. Die Sprachfassungen werden aus der deutschen Seite mit einem Wörterbuch je Sprache erzeugt
(Werkzeug außerhalb dieses Repositorys); inhaltliche Änderungen deshalb erst in der deutschen Fassung vornehmen und alle
Sprachen neu erzeugen. Hörprobe (Ventilator, Verdichter, Abtauen, ohne/mit Haube) per WebAudio synthetisiert, keine
Audiodateien. Verlinkt von /leitfaden/ (Abschnitt „Interaktiv: die Schallschutz-App“); Sitemap-Eintrag in
tools/build_news.py.
