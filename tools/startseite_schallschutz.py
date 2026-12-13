#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Abschnitt „Schallschutz an TGA-Anlagen – interaktiv“ auf den Startseiten (alle fünf Sprachen).

Weist auf die Schallschutz-App hin (/schallschutz/ und Sprachfassungen). Der Block steht zwischen
<!-- SCHALLSCHUTZAPP:START --> und <!-- SCHALLSCHUTZAPP:END -->:
- Startseiten DE/EN/FR (Handseiten): direkt nach dem Planungstool-Block,
- IT/ES: tools/build_sprachen.py ersetzt den Block der EN-Vorlage mit block("it"/"es").

    python3 tools/startseite_schallschutz.py     # Block in DE/EN/FR einsetzen oder aktualisieren (wiederholbar)

Bilder: img/schallschutz-app/app-3d-<sprache>.webp (Bildschirmfoto der 3D-Ansicht der App, Kaltwassersatz mit Haube).
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- SCHALLSCHUTZAPP:START -->", "<!-- SCHALLSCHUTZAPP:END -->"
URL = {"de": "/schallschutz/", "en": "/en/noise-control/", "fr": "/fr/protection-acoustique/",
       "it": "/it/protezione-acustica/", "es": "/es/proteccion-acustica/"}

DL = {"de": "App herunterladen", "en": "Download the app", "fr": "Télécharger l’application", "it": "Scarica l’app", "es": "Descargar la app"}

# kicker, h2, Einleitung, [Inhalte], Knopf 1, Knopf 2, Hinweis, Bildbeschreibung
T = {
    "de": (
        "Wissen für Planer · kostenlos, ohne Anmeldung",
        "Schallschutz an TGA-Anlagen – interaktiv",
        "Die Web-App zeigt für Wärmepumpen, Kaltwassersätze, VRV/VRF, Rückkühler, Verbundanlagen und wassergekühlte "
        "Anlagen, wie die Luft geführt wird, wo der Lärm entsteht und wie Schallhauben und Schallwände richtig geplant "
        "werden – mit drehbaren 3D-Modellen, Hörprobe, Strömungssimulation und Rechnern.",
        ["3D-Modelle aller Anlagentypen", "Hörprobe ohne und mit Haube", "Strömungssimulation Lufttrennung",
         "Kältemittel &amp; R290", "Enteisung &amp; Körperschall", "Schallwand-Rechner",
         "Abluft-Schalldämpfer RK-200", "Checkliste für die Anfrage"],
        "App öffnen", "Strömungssimulation ansehen",
        "Als App auf Smartphone, Tablet und PC installierbar und danach auch offline nutzbar. Alle Zahlen sind "
        "Richtwerte und ersetzen keine projektbezogene Auslegung.",
        "3D-Ansicht aus der Schallschutz-App: Kaltwassersatz mit Schallhaube aus Aluprofilen und Paneelen, "
        "Ansaugkulissen an beiden Längsseiten, Ausblashutze mit Kulisse und Luftströme",
    ),
    "en": (
        "Know-how for engineers · free, no sign-up",
        "Noise control for HVAC equipment – interactive",
        "For heat pumps, chillers, VRV/VRF, dry coolers, refrigeration plants and water-cooled units, the web app shows "
        "how the air flows, where the noise comes from and how acoustic enclosures and noise barriers are designed "
        "properly – with rotatable 3D models, listening samples, an airflow simulation and calculators.",
        ["3D models of all unit types", "Listening sample without and with enclosure", "Airflow simulation: air separation",
         "Refrigerants &amp; R290", "Defrosting &amp; structure-borne noise", "Noise barrier calculator",
         "RK-200 exhaust silencer", "Checklist for your enquiry"],
        "Open the app", "Watch the airflow simulation",
        "Can be installed as an app on smartphone, tablet and PC and then also works offline. All figures are guide "
        "values and do not replace a project-specific design.",
        "3D view from the noise control app: chiller with an acoustic enclosure of aluminium profiles and panels, "
        "intake silencers on both long sides, discharge hood with silencer and airflow",
    ),
    "fr": (
        "Savoir-faire pour bureaux d’études · gratuit, sans inscription",
        "Protection acoustique des installations CVC – interactive",
        "Pour les pompes à chaleur, groupes d’eau glacée, VRV/VRF, aéroréfrigérants, centrales frigorifiques et "
        "installations à condensation par eau, l’application web montre comment l’air circule, d’où vient le bruit et "
        "comment concevoir correctement caissons et écrans acoustiques – avec modèles 3D orientables, écoute, "
        "simulation des flux d’air et calculateurs.",
        ["Modèles 3D de tous les types", "Écoute sans et avec caisson", "Simulation : séparation d’air",
         "Fluides frigorigènes &amp; R290", "Dégivrage &amp; bruit solidien", "Calculateur d’écran antibruit",
         "Silencieux de soufflage RK-200", "Liste de contrôle pour la demande"],
        "Ouvrir l’application", "Voir la simulation des flux d’air",
        "Installable comme application sur smartphone, tablette et PC, puis utilisable hors ligne. Tous les chiffres "
        "sont des valeurs indicatives et ne remplacent pas un dimensionnement propre au projet.",
        "Vue 3D de l’application de protection acoustique : groupe d’eau glacée avec caisson en profilés aluminium et "
        "panneaux, silencieux d’aspiration sur les deux grands côtés, hotte de soufflage avec silencieux et flux d’air",
    ),
    "it": (
        "Know-how per progettisti · gratuito, senza registrazione",
        "Protezione acustica degli impianti tecnici – interattiva",
        "Per pompe di calore, refrigeratori, VRV/VRF, dry cooler, impianti frigoriferi e impianti raffreddati ad acqua, "
        "l’app web mostra come scorre l’aria, dove nasce il rumore e come progettare correttamente cabine acustiche e "
        "barriere antirumore – con modelli 3D orientabili, ascolto, simulazione fluidodinamica e calcolatori.",
        ["Modelli 3D di tutti i tipi", "Ascolto senza e con cabina", "Simulazione: separazione dell’aria",
         "Refrigeranti &amp; R290", "Sbrinamento &amp; rumore strutturale", "Calcolatore barriera antirumore",
         "Silenziatore di mandata RK-200", "Checklist per la richiesta"],
        "Apri l’app", "Guarda la simulazione",
        "Installabile come app su smartphone, tablet e PC e poi utilizzabile anche offline. Tutti i valori sono "
        "indicativi e non sostituiscono una progettazione specifica del progetto.",
        "Vista 3D dall’app di protezione acustica: refrigeratore con cabina acustica in profili di alluminio e pannelli, "
        "silenziatori di aspirazione su entrambi i lati lunghi, cuffia di mandata con silenziatore e flussi d’aria",
    ),
    "es": (
        "Conocimiento para proyectistas · gratis, sin registro",
        "Protección acústica en instalaciones técnicas – interactiva",
        "Para bombas de calor, enfriadoras, VRV/VRF, aerorrefrigeradores, centrales frigoríficas e instalaciones "
        "condensadas por agua, la app web muestra cómo circula el aire, dónde se genera el ruido y cómo diseñar "
        "correctamente cerramientos y pantallas acústicas – con modelos 3D giratorios, audición, simulación de flujo "
        "y calculadoras.",
        ["Modelos 3D de todos los tipos", "Audición sin y con cerramiento", "Simulación: separación de aire",
         "Refrigerantes &amp; R290", "Desescarche &amp; ruido estructural", "Calculadora de pantalla acústica",
         "Silenciador de impulsión RK-200", "Lista de control para la consulta"],
        "Abrir la app", "Ver la simulación de flujo",
        "Se puede instalar como app en smartphone, tableta y PC y después funciona también sin conexión. Todas las "
        "cifras son orientativas y no sustituyen un diseño específico del proyecto.",
        "Vista 3D de la app de protección acústica: enfriadora con cerramiento acústico de perfiles de aluminio y "
        "paneles, silenciadores de aspiración en ambos lados largos, campana de impulsión con silenciador y flujos de aire",
    ),
}


def block(lang):
    kick, h2, sub, items, b1, b2, note, alt = T[lang]
    u = URL[lang]
    li = "".join(f"<li>{t}</li>" for t in items)
    return (f'{START}\n<section class="alt sapp" id="schallschutz-app">\n  <div class="wrap">\n'
            f'    <div class="pt-head">\n      <div>\n        <span class="kicker">{kick}</span>\n        <h2>{h2}</h2>\n'
            f'        <p class="sub">{sub}</p>\n'
            f'        <ul class="sa-list">{li}</ul>\n'
            f'        <div class="btns"><a class="btn" href="{u}">{b1}</a> <a class="btn ghost" href="{u}#app-installieren">⤓ {DL[lang]}</a> <a class="btn ghost" href="{u}#stroemung">{b2}</a></div>\n'
            f'      </div>\n'
            f'      <a class="pt-shot" href="{u}" tabindex="-1" aria-hidden="true"><img src="/img/schallschutz-app/app-3d-{lang}.webp" '
            f'width="1200" height="917" alt="{alt}" loading="lazy"></a>\n    </div>\n'
            f'    <p class="pt-note">{note}</p>\n  </div>\n</section>\n{END}\n')


def put(path, lang):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", lambda m: block(lang), s, flags=re.S)
    else:
        a = "<!-- PLANUNGSTOOL:END -->\n"
        i = s.index(a) + len(a)
        s = s[:i] + "\n" + block(lang) + s[i:]
    p.write_text(s, encoding="utf-8")
    print(path)


def main():
    for f, lang in (("index.html", "de"), ("en/index.html", "en"), ("fr/index.html", "fr")):
        put(f, lang)


if __name__ == "__main__":
    main()
