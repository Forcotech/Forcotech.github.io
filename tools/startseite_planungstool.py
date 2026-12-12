#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Abschnitt „TGA-Planungstool & Auslegungsrechner“ auf den Startseiten (alle fünf Sprachen).

Stellt den Konfigurator als das vor, was er für Fachplaner ist: ein Vorauslegungs-Werkzeug für Akustik,
Luftführung, Windlast und BIM. Der Block steht zwischen <!-- PLANUNGSTOOL:START --> und <!-- PLANUNGSTOOL:END -->:
- Startseiten DE/EN/FR (Handseiten): direkt nach dem Download-Band Leitfaden Rechenzentren, vor „Hörprobe“,
- IT/ES: tools/build_sprachen.py ersetzt den Block der EN-Vorlage mit block("it"/"es").

    python3 tools/startseite_planungstool.py     # Block in DE/EN/FR einsetzen oder aktualisieren (wiederholbar)

Nur Funktionen nennen, die der Konfigurator tatsächlich ausliefert (Stand 12.12.2026: TA-Lärm-Empfehlung,
Luftmenge/Pressung/Luftgeschwindigkeit, Windlast nach DIN EN 1991-1-4/NA, Kältemittel/R290-Schutzbereich,
Auslegungsblatt, Ausschreibungstext, IFC, 3D-Ansicht, Gerätebibliothek mit über 4.000 Geräten, Methodik-Seite).
DXF und Montageanleitung erst eintragen, wenn sie im Konfigurator live sind.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- PLANUNGSTOOL:START -->", "<!-- PLANUNGSTOOL:END -->"
CFG = "https://www.forcotech.com/konfigurator/"
URL = {"de": CFG, "en": CFG + "en/", "fr": CFG + "fr/", "it": CFG + "it/", "es": CFG + "es/"}
IMG = {"de": "de", "en": "en", "fr": "fr", "it": "en", "es": "en"}

# kicker, h2, Einleitung, [(Titel, Text) × 8], [(Zahl, Text) × 4], Knopf 1, Knopf 2, Hinweis, Bildbeschreibung
T = {
    "de": (
        "Für TGA-Planer · mehr als ein Konfigurator",
        "TGA-Planungstool &amp; Auslegungsrechner",
        "Hinter dem „Konfigurator“ steckt kein Auswahlmenü, sondern ein Vorauslegungs-Werkzeug für Fachplaner: "
        "Akustik, Luftführung, Windlast und BIM in einem Durchgang – mit offengelegtem Rechenweg und Unterlagen, "
        "die direkt in Planung und Ausschreibung gehen.",
        [("Akustik nach TA Lärm", "Mit Schallleistung und Abstand zum Immissionsort eine Empfehlung gegen die Richtwerte – Tag und Nacht, frei, vor Wand oder in der Ecke."),
         ("Luftführung &amp; Druckverlust", "Luftmenge und verfügbare Pressung je Gerät, begrenzte Luftgeschwindigkeit und Mindestabstände für Ansaugung und Ausblas."),
         ("Windlast", "Windzone nach DIN EN 1991-1-4/NA und Gebäudehöhe bei Dachaufstellung – berücksichtigt in der Vorauslegung des Gestells."),
         ("Kältemittel &amp; R290", "A3, A2L oder klassisch: Füllmenge, Schutzbereich laut Hersteller und Option Gaswarnanlage mit Ex-geschützter Zwangslüftung."),
         ("Auslegungsblatt (PDF)", "Außenmaße, Pegelminderung, Paneelfläche und Gewicht – mit Annahmen und Versionsstand des Rechenkerns."),
         ("Ausschreibungstext", "Fertig formulierte Position für das Leistungsverzeichnis – herstellerneutral beschrieben."),
         ("BIM-Modell (IFC) &amp; 3D-Ansicht", "Haube als IFC-Datei für Ihr Gebäudemodell, dazu eine drehbare 3D-Ansicht direkt im Browser."),
         ("Gerätebibliothek", "Über 4.000 Geräte gängiger Hersteller: Maße, Luftmenge, Pressung und Schallleistung aus dem Datenblatt übernommen.")],
        [("4.000+", "Geräte in der Bibliothek"), ("7", "Anwendungen – Wärmepumpe bis Schallwand"),
         ("0", "Anmeldung – Berechnung lokal im Browser"), ("5", "Sprachen – DE, EN, FR, IT, ES")],
        "Planungstool öffnen", "Rechenweg &amp; Methodik",
        "<b>Vorauslegung:</b> Die Ergebnisse dienen Planung, Kostenschätzung und Ausschreibung. Verbindlich sind die "
        "projektbezogene Auslegung und die Nachweise in unserem Angebot.",
        "Bildschirmansicht des ForCoTech-Planungstools: Geräteauswahl aus der Bibliothek, Kältemittel R290 mit Schutzbereich, "
        "Ergebnis mit Außenmaßen, Pegelminderung, Paneelfläche und Gewicht, Knöpfe für Auslegungsblatt, Ausschreibungstext und BIM-Modell sowie 3D-Ansicht der Haube",
    ),
    "en": (
        "For building services engineers · more than a configurator",
        "MEP planning tool &amp; design calculator",
        "Behind the “configurator” is not a selection menu but a preliminary design tool for consulting engineers: "
        "acoustics, air flow, wind load and BIM in a single pass – with a transparent calculation method and documents "
        "that go straight into design and tender.",
        [("Acoustics to TA Lärm", "Enter sound power and distance to the receiver point for a recommendation against the noise limits – day and night, free-standing, in front of a wall or in a corner."),
         ("Air flow &amp; pressure drop", "Air volume and available fan pressure per unit, limited air velocity and minimum clearances for intake and discharge."),
         ("Wind load", "Wind zone to EN 1991-1-4 and building height for rooftop installation – included in the preliminary design of the frame."),
         ("Refrigerants &amp; R290", "A3, A2L or conventional: charge, protection zone as specified by the manufacturer and optional gas detection with explosion-proof forced ventilation."),
         ("Design sheet (PDF)", "Outer dimensions, noise reduction, panel area and weight – with assumptions and the version of the calculation core."),
         ("Tender text", "Ready-to-use bill of quantities item – described in a manufacturer-neutral way."),
         ("BIM model (IFC) &amp; 3D view", "The enclosure as an IFC file for your building model, plus a rotatable 3D view right in the browser."),
         ("Equipment library", "More than 4,000 units from major manufacturers: dimensions, air volume, fan pressure and sound power taken from the data sheet.")],
        [("4,000+", "units in the library"), ("7", "applications – heat pump to noise barrier"),
         ("0", "sign-up – calculated locally in your browser"), ("5", "languages – DE, EN, FR, IT, ES")],
        "Open the planning tool", "Calculation method",
        "<b>Preliminary design:</b> the results are intended for design, cost estimates and tenders. The project-specific "
        "design and the verifications in our quotation are binding.",
        "Screenshot of the ForCoTech planning tool: unit selection from the library, R290 refrigerant with protection zone, "
        "result with outer dimensions, noise reduction, panel area and weight, buttons for design sheet, tender text and BIM model, and a 3D view of the enclosure",
    ),
    "fr": (
        "Pour les bureaux d’études CVC · bien plus qu’un configurateur",
        "Outil de planification CVC &amp; calcul de dimensionnement",
        "Derrière le « configurateur » se cache non pas un menu de choix, mais un outil de prédimensionnement pour les "
        "bureaux d’études : acoustique, circulation d’air, charge de vent et BIM en une seule passe – avec une méthode "
        "de calcul transparente et des documents directement utilisables pour l’étude et l’appel d’offres.",
        [("Acoustique selon la TA Lärm", "Avec la puissance acoustique et la distance au point de réception, une recommandation par rapport aux valeurs limites – jour et nuit, en champ libre, devant un mur ou en angle."),
         ("Circulation d’air &amp; perte de charge", "Débit d’air et pression disponible par appareil, vitesse d’air limitée et distances minimales pour l’aspiration et le soufflage."),
         ("Charge de vent", "Zone de vent selon l’EN 1991-1-4 et hauteur du bâtiment en toiture – prises en compte dans le prédimensionnement du châssis."),
         ("Fluides frigorigènes &amp; R290", "A3, A2L ou classique : charge, zone de protection selon le fabricant et option de détection de gaz avec ventilation forcée antidéflagrante."),
         ("Fiche de dimensionnement (PDF)", "Dimensions extérieures, atténuation, surface de panneaux et poids – avec hypothèses et version du moteur de calcul."),
         ("Texte de CCTP", "Article prêt à l’emploi pour le descriptif – rédigé de manière neutre vis-à-vis des fabricants."),
         ("Maquette BIM (IFC) &amp; vue 3D", "Le caisson en fichier IFC pour votre maquette, avec une vue 3D orientable directement dans le navigateur."),
         ("Bibliothèque d’appareils", "Plus de 4 000 appareils des principaux fabricants : dimensions, débit d’air, pression et puissance acoustique repris de la fiche technique.")],
        [("4 000+", "appareils dans la bibliothèque"), ("7", "applications – de la PAC à l’écran acoustique"),
         ("0", "inscription – calcul local dans le navigateur"), ("5", "langues – DE, EN, FR, IT, ES")],
        "Ouvrir l’outil de planification", "Méthode de calcul",
        "<b>Prédimensionnement :</b> les résultats servent à l’étude, à l’estimation des coûts et à l’appel d’offres. Seuls "
        "le dimensionnement propre au projet et les justificatifs de notre offre font foi.",
        "Capture d’écran de l’outil de planification ForCoTech : choix de l’appareil dans la bibliothèque, fluide R290 avec zone de protection, "
        "résultat avec dimensions extérieures, atténuation, surface de panneaux et poids, boutons pour fiche de dimensionnement, texte de CCTP et maquette BIM, et vue 3D du caisson",
    ),
    "it": (
        "Per progettisti impiantistici · molto più di un configuratore",
        "Tool di progettazione HVAC &amp; calcolo di dimensionamento",
        "Dietro il «configuratore» non c’è un menu di scelta, ma uno strumento di predimensionamento per i progettisti: "
        "acustica, flussi d’aria, carico del vento e BIM in un unico passaggio – con metodo di calcolo trasparente e "
        "documenti pronti per il progetto e il capitolato.",
        [("Acustica secondo TA Lärm e Legge 447/1995", "Con potenza sonora e distanza dal ricettore, una raccomandazione rispetto ai valori limite – giorno e notte, in campo libero, davanti a una parete o in angolo."),
         ("Flussi d’aria &amp; perdite di carico", "Portata d’aria e prevalenza disponibile per apparecchio, velocità dell’aria limitata e distanze minime per aspirazione ed espulsione."),
         ("Carico del vento", "Zona di vento secondo EN 1991-1-4 e altezza dell’edificio in copertura – considerati nel predimensionamento del telaio (in Italia: NTC 2018)."),
         ("Refrigeranti &amp; R290", "A3, A2L o tradizionali: carica, zona di protezione secondo il costruttore e opzione rilevazione gas con ventilazione forzata antideflagrante."),
         ("Scheda di dimensionamento (PDF)", "Dimensioni esterne, attenuazione, superficie dei pannelli e peso – con ipotesi e versione del motore di calcolo."),
         ("Voce di capitolato", "Voce pronta per il computo metrico – descritta in modo neutrale rispetto ai produttori."),
         ("Modello BIM (IFC) &amp; vista 3D", "La cabina come file IFC per il vostro modello, con una vista 3D ruotabile direttamente nel browser."),
         ("Libreria apparecchi", "Oltre 4.000 apparecchi dei principali produttori: dimensioni, portata, prevalenza e potenza sonora riprese dalla scheda tecnica.")],
        [("4.000+", "apparecchi nella libreria"), ("7", "applicazioni – dalla pompa di calore alla barriera"),
         ("0", "registrazioni – calcolo locale nel browser"), ("5", "lingue – DE, EN, FR, IT, ES")],
        "Apri il tool di progettazione", "Metodo di calcolo",
        "<b>Predimensionamento:</b> i risultati servono per progetto, stima dei costi e capitolato. Fanno fede il "
        "dimensionamento specifico del progetto e le verifiche contenute nella nostra offerta.",
        "Schermata del tool di progettazione ForCoTech: scelta dell’apparecchio dalla libreria, refrigerante R290 con zona di protezione, "
        "risultato con dimensioni esterne, attenuazione, superficie dei pannelli e peso, pulsanti per scheda di dimensionamento, voce di capitolato e modello BIM, e vista 3D della cabina",
    ),
    "es": (
        "Para ingenierías de instalaciones · mucho más que un configurador",
        "Herramienta de diseño de instalaciones &amp; cálculo de dimensionamiento",
        "Detrás del «configurador» no hay un menú de opciones, sino una herramienta de predimensionamiento para ingenierías: "
        "acústica, flujo de aire, carga de viento y BIM en un solo paso – con método de cálculo transparente y "
        "documentos listos para el proyecto y el pliego.",
        [("Acústica según TA Lärm y RD 1367/2007", "Con la potencia acústica y la distancia al receptor, una recomendación frente a los valores límite – día y noche, en campo libre, delante de un muro o en esquina."),
         ("Flujo de aire &amp; pérdida de carga", "Caudal de aire y presión disponible por equipo, velocidad del aire limitada y distancias mínimas para aspiración y descarga."),
         ("Carga de viento", "Zona de viento según EN 1991-1-4 y altura del edificio en cubierta – consideradas en el predimensionamiento del bastidor (en España: CTE DB SE-AE)."),
         ("Refrigerantes &amp; R290", "A3, A2L o convencionales: carga, zona de protección según el fabricante y opción de detección de gas con ventilación forzada antideflagrante."),
         ("Hoja de dimensionamiento (PDF)", "Dimensiones exteriores, atenuación, superficie de paneles y peso – con hipótesis y versión del motor de cálculo."),
         ("Texto para el pliego", "Partida lista para las mediciones – descrita de forma neutral respecto a los fabricantes."),
         ("Modelo BIM (IFC) &amp; vista 3D", "El cerramiento como archivo IFC para su modelo, con una vista 3D giratoria directamente en el navegador."),
         ("Biblioteca de equipos", "Más de 4.000 equipos de los principales fabricantes: dimensiones, caudal, presión y potencia acústica tomados de la ficha técnica.")],
        [("4.000+", "equipos en la biblioteca"), ("7", "aplicaciones – de la bomba de calor a la pantalla"),
         ("0", "registros – cálculo local en el navegador"), ("5", "idiomas – DE, EN, FR, IT, ES")],
        "Abrir la herramienta de diseño", "Método de cálculo",
        "<b>Predimensionamiento:</b> los resultados sirven para el proyecto, la estimación de costes y el pliego. Son "
        "vinculantes el dimensionamiento específico del proyecto y las comprobaciones de nuestra oferta.",
        "Captura de la herramienta de diseño ForCoTech: selección del equipo en la biblioteca, refrigerante R290 con zona de protección, "
        "resultado con dimensiones exteriores, atenuación, superficie de paneles y peso, botones para hoja de dimensionamiento, texto para el pliego y modelo BIM, y vista 3D del cerramiento",
    ),
}


def block(lang):
    kick, h2, sub, tiles, stats, b1, b2, note, alt = T[lang]
    u = URL[lang]
    li = "".join(f'<li><h3>{t}</h3><p>{p}</p></li>' for t, p in tiles)
    st = "".join(f'<div><b>{n}</b><span>{s}</span></div>' for n, s in stats)
    img = IMG[lang]
    return (f'{START}\n<section class="ptool" id="planungstool">\n  <div class="wrap">\n'
            f'    <div class="pt-head">\n      <div>\n        <span class="kicker">{kick}</span>\n        <h2>{h2}</h2>\n'
            f'        <p class="sub">{sub}</p>\n'
            f'        <div class="btns"><a class="btn" href="{u}">{b1}</a> <a class="btn ghost" href="{u}methodik/">{b2}</a></div>\n'
            f'      </div>\n'
            f'      <a class="pt-shot" href="{u}" tabindex="-1" aria-hidden="true"><img src="/img/news/ki-zusammenarbeit-claude-{img}.webp" '
            f'width="1600" height="960" alt="{alt}" loading="lazy"></a>\n    </div>\n'
            f'    <div class="facts pt-stats">{st}</div>\n'
            f'    <ul class="pt-grid">{li}</ul>\n'
            f'    <p class="pt-note">{note}</p>\n  </div>\n</section>\n{END}\n')


def put(path, lang, anchor):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", block(lang), s, flags=re.S)
    else:
        i = s.index(anchor)
        s = s[:i] + block(lang) + "\n" + s[i:]
    p.write_text(s, encoding="utf-8")
    print(path)


def main():
    for f, lang in (("index.html", "de"), ("en/index.html", "en"), ("fr/index.html", "fr")):
        put(f, lang, '<section class="dark" id="hoerprobe">')


if __name__ == "__main__":
    main()
