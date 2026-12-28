#!/usr/bin/env python3
# © Silent Engineering di Romolo Vicari – ForCoTech
"""Interaktive Elemente der Technik-Seiten (DE/EN/FR/IT/ES), eingesetzt von build_technik.py und build_sprachen.py.

In technik/_src/<sprache>.html steht je Element nur ein Platzhalter:
  <!-- TI:FLAECHE -->  Flächenrechner (Volumenstrom, Geschwindigkeit → freie Fläche)
  <!-- TI:REGLER -->   Vergleichsregler ohne/mit Lufttrennung (Einzelbilder aus dem Video #stroemung-video)
  <!-- TI:HAVARIE -->  R290-Schema mit Stufenleiste
Verhalten: technik-interaktiv.js, Gestaltung: style.css (Klassen .ti-*).
Alarmschwellen stehen NUR in der Tabelle .r290-steps der Seite; die Stufenleiste liest Auslöser und Reaktion dort aus.
"""
import re
import build_news as bn

T = {
 "de": dict(dez=",", fl_h="Freie Fläche überschlagen", vol="Luftvolumenstrom", v="Luftgeschwindigkeit in der Öffnung",
  res="freie Fläche, jeweils auf der Zu- und auf der Abluftseite", dp="Druckverlust gegenüber 5 m/s: etwa",
  low="Unter dem Richtwert: geringer Druckverlust, dafür größere Öffnungen.",
  ok="Im typischen Richtwertbereich von 5–7 m/s.",
  high="Über 7 m/s wird der Druckverlust kritisch. Das kostet Ventilatorreserve und Leistung – Öffnungen größer planen.",
  note="Überschlag: Fläche = Volumenstrom ÷ Geschwindigkeit. Gemeint ist der freie Querschnitt, nicht das Außenmaß des Gitters.",
  cta="Mit Ihrem Gerät im Planungstool rechnen →",
  oh="Ohne Lufttrennung", ot="rund 80 % Fortluft wieder angesaugt", mi="Mit Lufttrennung", mt="Fortluft zieht vollständig ab",
  rg="Vergleich: Anteil des Bildes ohne Lufttrennung", hint="Regler ziehen",
  cap="Einzelbilder aus der 2D-Simulation mit angenommenen Werten – Schätzung, keine Messung. Rot: Fortluft, blau: Frischluft.",
  ao="Strömungsbild ohne Lufttrennung: Fortluft kreist unter dem Dach zurück zur Ansaugung", am="Strömungsbild mit Lufttrennung: Fortluft verlässt die Haube nach oben, Frischluft strömt seitlich ein",
  grp="Stufe des Havariefalls wählen", st=["Normalbetrieb", "Voralarm", "Hauptalarm", "Entwarnung"], ausl="Auslöser (typisch)", reak="Reaktion",
  fan=["Ventilatoren: Regelbetrieb", "Ventilatoren: 100 %", "Ventilatoren: 100 %", "Ventilatoren: Nachlauf"],
  comp="Verdichter", on="EIN", off="AUS", ack="AUS bis Quittierung", air="Außenluft", gas="Propan am Boden", sen="Gassensor",
  zen=["Gaswarn-", "zentrale"], ex="außerhalb Ex-Zone", glt="GLT", horn="Blitzleuchte, Hupe",
  svg="Schema: bodennaher Gassensor, Gaswarnzentrale außerhalb der Ex-Zone, Geräteventilatoren, Verdichter sowie Blitzleuchte und Hupe; die Darstellung folgt der gewählten Stufe",
  fuss="Schema, nicht maßstäblich. Voraussetzung: Freigabe des Geräteherstellers."),
 "en": dict(dez=".", fl_h="Estimate the free area", vol="Airflow", v="Air velocity in the opening",
  res="free area, on both the intake and the discharge side", dp="Pressure drop compared with 5 m/s: about",
  low="Below the guide value: low pressure drop, but larger openings.",
  ok="Within the typical guide range of 5–7 m/s.",
  high="Above 7 m/s the pressure drop becomes critical. This costs fan reserve and capacity – plan larger openings.",
  note="Rough estimate: area = airflow ÷ velocity. This is the free cross-section, not the outer size of the grille.",
  cta="Calculate with your unit in the planning tool →",
  oh="Without air separation", ot="around 80 % of the discharge air drawn in again", mi="With air separation", mt="discharge air leaves completely",
  rg="Comparison: share of the picture without air separation", hint="Drag the slider",
  cap="Stills from the 2D simulation with assumed values – an estimate, not a measurement. Red: discharge air, blue: fresh air.",
  ao="Flow pattern without air separation: discharge air circulates under the roof back to the intake", am="Flow pattern with air separation: discharge air leaves the enclosure upwards, fresh air enters from the sides",
  grp="Select the stage of the leak response", st=["Normal operation", "Pre-alarm", "Main alarm", "All clear"], ausl="Trigger (typical)", reak="Response",
  fan=["Fans: normal control", "Fans: 100 %", "Fans: 100 %", "Fans: run-on"],
  comp="Compressors", on="ON", off="OFF", ack="OFF until reset", air="Outdoor air", gas="Propane at floor level", sen="Gas sensor",
  zen=["Gas alarm", "controller"], ex="outside Ex zone", glt="BMS", horn="Beacon, horn",
  svg="Schematic: floor-level gas sensor, gas alarm controller outside the Ex zone, unit fans, compressors, beacon and horn; the picture follows the selected stage",
  fuss="Schematic, not to scale. Requires approval by the unit manufacturer."),
 "fr": dict(dez=",", fl_h="Estimer la section libre", vol="Débit d’air", v="Vitesse d’air dans l’ouverture",
  res="de section libre, côté aspiration comme côté soufflage", dp="Perte de charge par rapport à 5 m/s : environ",
  low="Sous la valeur indicative : faible perte de charge, mais ouvertures plus grandes.",
  ok="Dans la plage indicative habituelle de 5–7 m/s.",
  high="Au-delà de 7 m/s, la perte de charge devient critique. Elle réduit la réserve des ventilateurs et la puissance – prévoir des ouvertures plus grandes.",
  note="Estimation : section = débit ÷ vitesse. Il s’agit de la section libre, pas des dimensions extérieures de la grille.",
  cta="Calculer avec votre appareil dans l’outil de conception →",
  oh="Sans séparation d’air", ot="environ 80 % de l’air rejeté est réaspiré", mi="Avec séparation d’air", mt="l’air rejeté est entièrement évacué",
  rg="Comparaison : part de l’image sans séparation d’air", hint="Déplacer le curseur",
  cap="Images fixes de la simulation 2D avec des valeurs supposées – estimation, pas une mesure. Rouge : air rejeté, bleu : air frais.",
  ao="Flux d’air sans séparation : l’air rejeté circule sous le toit et revient à l’aspiration", am="Flux d’air avec séparation : l’air rejeté quitte le caisson vers le haut, l’air frais entre par les côtés",
  grp="Choisir le niveau d’alarme", st=["Fonctionnement normal", "Pré-alarme", "Alarme", "Fin d’alarme"], ausl="Seuil (typique)", reak="Action",
  fan=["Ventilateurs : régulation", "Ventilateurs : 100 %", "Ventilateurs : 100 %", "Post-ventilation"],
  comp="Compresseurs", on="MARCHE", off="ARRÊT", ack="ARRÊT (réarmement)", air="Air extérieur", gas="Propane au sol", sen="Détecteur",
  zen=["Centrale", "gaz"], ex="hors zone Ex", glt="GTB", horn="Flash, sirène",
  svg="Schéma : détecteur de gaz au ras du sol, centrale hors zone Ex, ventilateurs de l’appareil, compresseurs, flash et sirène ; l’image suit le niveau choisi",
  fuss="Schéma, pas à l’échelle. Condition : accord du fabricant de l’appareil."),
 "it": dict(dez=",", fl_h="Stimare la superficie libera", vol="Portata d’aria", v="Velocità dell’aria nell’apertura",
  res="di superficie libera, sia in aspirazione sia in espulsione", dp="Perdita di carico rispetto a 5 m/s: circa",
  low="Sotto il valore indicativo: perdita di carico ridotta, ma aperture più grandi.",
  ok="Nel campo indicativo tipico di 5–7 m/s.",
  high="Oltre 7 m/s la perdita di carico diventa critica. Riduce la riserva dei ventilatori e la resa – prevedere aperture più grandi.",
  note="Stima: superficie = portata ÷ velocità. Si intende la sezione libera, non le dimensioni esterne della griglia.",
  cta="Calcolare con la vostra unità nello strumento di progettazione →",
  oh="Senza separazione dell’aria", ot="circa l’80 % dell’aria espulsa viene riaspirato", mi="Con separazione dell’aria", mt="l’aria espulsa esce completamente",
  rg="Confronto: parte dell’immagine senza separazione dell’aria", hint="Trascinare il cursore",
  cap="Fotogrammi della simulazione 2D con valori ipotizzati – una stima, non una misura. Rosso: aria espulsa, blu: aria fresca.",
  ao="Flusso d’aria senza separazione: l’aria espulsa circola sotto il tetto e torna all’aspirazione", am="Flusso d’aria con separazione: l’aria espulsa esce verso l’alto, l’aria fresca entra dai lati",
  grp="Selezionare il livello di allarme", st=["Funzionamento normale", "Preallarme", "Allarme principale", "Cessato allarme"], ausl="Soglia (tipica)", reak="Reazione",
  fan=["Ventilatori: regolazione", "Ventilatori: 100 %", "Ventilatori: 100 %", "Post-ventilazione"],
  comp="Compressori", on="ON", off="OFF", ack="OFF fino al ripristino", air="Aria esterna", gas="Propano al suolo", sen="Sensore gas",
  zen=["Centralina", "gas"], ex="fuori zona Ex", glt="BMS", horn="Lampeggiante, sirena",
  svg="Schema: sensore gas a livello del suolo, centralina fuori zona Ex, ventilatori dell’unità, compressori, lampeggiante e sirena; l’immagine segue il livello selezionato",
  fuss="Schema non in scala. Condizione: approvazione del costruttore dell’unità."),
 "es": dict(dez=",", fl_h="Estimar la superficie libre", vol="Caudal de aire", v="Velocidad del aire en la abertura",
  res="de superficie libre, tanto en la aspiración como en la descarga", dp="Pérdida de carga respecto a 5 m/s: aprox.",
  low="Por debajo del valor orientativo: poca pérdida de carga, pero aberturas mayores.",
  ok="Dentro del rango orientativo habitual de 5–7 m/s.",
  high="Por encima de 7 m/s la pérdida de carga es crítica. Reduce la reserva de los ventiladores y el rendimiento: prever aberturas mayores.",
  note="Estimación: superficie = caudal ÷ velocidad. Se trata de la sección libre, no de las dimensiones exteriores de la rejilla.",
  cta="Calcular con su equipo en la herramienta de planificación →",
  oh="Sin separación de aire", ot="alrededor del 80 % del aire expulsado se vuelve a aspirar", mi="Con separación de aire", mt="el aire expulsado sale por completo",
  rg="Comparación: parte de la imagen sin separación de aire", hint="Deslizar el control",
  cap="Fotogramas de la simulación 2D con valores supuestos: una estimación, no una medición. Rojo: aire expulsado, azul: aire fresco.",
  ao="Flujo de aire sin separación: el aire expulsado circula bajo el techo y vuelve a la aspiración", am="Flujo de aire con separación: el aire expulsado sale hacia arriba, el aire fresco entra por los lados",
  grp="Seleccionar el nivel de alarma", st=["Funcionamiento normal", "Prealarma", "Alarma principal", "Fin de alarma"], ausl="Umbral (típico)", reak="Reacción",
  fan=["Ventiladores: regulación", "Ventiladores: 100 %", "Ventiladores: 100 %", "Posventilación"],
  comp="Compresores", on="ON", off="OFF", ack="OFF hasta el rearme", air="Aire exterior", gas="Propano en el suelo", sen="Sensor de gas",
  zen=["Central", "de gas"], ex="fuera de zona Ex", glt="BMS", horn="Baliza, sirena",
  svg="Esquema: sensor de gas a ras de suelo, central fuera de la zona Ex, ventiladores del equipo, compresores, baliza y sirena; la imagen sigue el nivel seleccionado",
  fuss="Esquema sin escala. Requisito: aprobación del fabricante del equipo."),
}


def flaeche(L, lang):
    f = lambda x: x.replace(".", L["dez"])
    return f"""<div class="ti-box ti-fl" id="flaechenrechner">
          <h3>{L["fl_h"]}</h3>
          <div class="ti-row"><label for="ti-vol">{L["vol"]}</label><span class="ti-val"><input type="number" id="ti-vol" min="500" max="2000000" step="any" value="100000" inputmode="numeric"> m³/h</span></div>
          <input type="range" id="ti-vol-r" min="5000" max="400000" step="5000" value="100000" aria-label="{L["vol"]} (m³/h)">
          <div class="ti-row"><label for="ti-v">{L["v"]}</label><span class="ti-val"><b id="ti-v-t">5</b> m/s</span></div>
          <input type="range" id="ti-v" min="3" max="10" step="0.5" value="5">
          <p class="ti-res" aria-live="polite"><b><span id="ti-a">{f("5.6")}</span> m²</b> {L["res"]}</p>
          <p class="ti-msg" data-fall="ok"><span class="ti-low">{L["low"]}</span><span class="ti-ok">{L["ok"]}</span><span class="ti-high">{L["high"]}</span> {L["dp"]} <b>× <span id="ti-dp">{f("1.0")}</span></b></p>
          <p class="ti-note">{L["note"]}</p>
          <p class="ti-cta"><a href="{bn.T[lang]["cfg"][0]}">{L["cta"]}</a></p>
        </div>"""


def regler(L, lang):
    b = lang if lang in ("de", "en", "fr") else "en"
    p = "/img/schallhaube-aufbau/stroemung-"
    return f"""<figure class="ti-vgl" id="lufttrennung-vergleich">
      <div class="ti-vgl-b" style="--x:50%">
        <img src="{p}mit-lufttrennung-{b}.webp" width="762" height="568" loading="lazy" alt="{L["am"]}">
        <div class="ti-vgl-o"><img src="{p}ohne-lufttrennung-{b}.webp" width="762" height="568" loading="lazy" alt="{L["ao"]}"></div>
        <span class="ti-griff" aria-hidden="true"></span>
        <input type="range" min="0" max="100" step="1" value="50" aria-label="{L["rg"]}">
      </div>
      <div class="ti-vgl-t"><p class="o"><b>{L["oh"]}</b>{L["ot"]}</p><span aria-hidden="true">{L["hint"]}</span><p class="m"><b>{L["mi"]}</b>{L["mt"]}</p></div>
      <figcaption>{L["cap"]}</figcaption>
    </figure>"""


def _svg(L):
    G, R, B = "#3A3A3A", "#C8102E", "#1F5FA8"
    s = [f'<svg class="ti-svg" viewBox="0 0 700 350" role="img" aria-label="{L["svg"]}" font-family="Arial, Helvetica, sans-serif">',
         '<defs><linearGradient id="ti-gas" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF9A1F" stop-opacity="0"/><stop offset="1" stop-color="#FF9A1F" stop-opacity=".75"/></linearGradient>',
         f'<marker id="ti-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{B}"/></marker></defs>',
         f'<line x1="10" y1="300" x2="500" y2="300" stroke="{G}" stroke-width="4"/>',
         '<rect class="ti-gas" x="96" y="250" width="308" height="50" fill="url(#ti-gas)"/>',
         f'<path d="M90,248 L90,70 L410,70 L410,248" fill="none" stroke="{G}" stroke-width="6" stroke-linejoin="round"/><rect x="150" y="62" width="200" height="16" fill="#fff"/>']
    s += [f'<line x1="{x}" y1="78" x2="{x+12}" y2="62" stroke="{G}" stroke-width="3"/>' for x in range(160, 340, 32)]
    for y in (254, 266, 278):
        s.append(f'<path d="M70,{y} l18,6 M430,{y} l-18,6" stroke="{G}" stroke-width="3"/>')
    s.append(f'<rect x="140" y="132" width="220" height="168" rx="4" fill="#E9E9E9" stroke="{G}" stroke-width="3"/>')
    for x in (185, 250, 315):
        blade = "".join(f'<path d="M0,0 C4,-7 10,-14 2,-19 C-5,-17 -5,-8 0,0" transform="rotate({a})" fill="{G}"/>' for a in (0, 90, 180, 270))
        s.append(f'<circle cx="{x}" cy="160" r="22" fill="#fff" stroke="{G}" stroke-width="3"/><g transform="translate({x} 160)"><g class="ti-rad">{blade}</g></g>')
        s.append(f'<path class="ti-luft" d="M{x},128 L{x},22" stroke="{B}" stroke-width="4" fill="none" marker-end="url(#ti-ar)"/>')
    s.append(f'<path class="ti-luft" d="M8,274 L116,274" stroke="{B}" stroke-width="4" fill="none" marker-end="url(#ti-ar)"/><path class="ti-luft" d="M498,274 L424,274" stroke="{B}" stroke-width="4" fill="none" marker-end="url(#ti-ar)"/>')
    s.append(f'<rect class="ti-vd" x="152" y="200" width="196" height="50" rx="5"/><text x="250" y="220" font-size="15" fill="#fff" text-anchor="middle">{L["comp"]}</text>')
    for i, t in enumerate((L["on"], L["on"], L["off"], L["ack"])):
        s.append(f'<text class="s s{i}" x="250" y="241" font-size="17" font-weight="bold" fill="#fff" text-anchor="middle">{t}</text>')
    s += [f'<text class="s s{i}" x="336" y="42" font-size="18" font-weight="bold" fill="{B}">{t}</text>' for i, t in enumerate(L["fan"])]
    s.append(f'<text x="10" y="326" font-size="16" fill="{G}">{L["air"]}</text><text class="ti-gas-t" x="236" y="326" font-size="16" fill="#8F4A00" text-anchor="middle">{L["gas"]}</text>')
    s.append(f'<path class="ti-sig" d="M386,290 L512,290 L512,142" fill="none"/><path d="M380,274 l13,24 l-26,0 z" fill="{R}" stroke="#fff" stroke-width="1.5"/><text x="382" y="326" font-size="16" fill="{R}" text-anchor="middle">{L["sen"]}</text>')
    s.append('<path class="ti-sig" d="M476,100 L376,100 L346,136" fill="none"/>')
    s.append(f'<rect x="476" y="74" width="126" height="66" rx="5" fill="#fff" stroke="{G}" stroke-width="3"/><circle class="ti-led" cx="494" cy="107" r="9"/><text x="552" y="102" font-size="16" font-weight="bold" fill="{G}" text-anchor="middle">{L["zen"][0]}</text><text x="552" y="122" font-size="16" font-weight="bold" fill="{G}" text-anchor="middle">{L["zen"][1]}</text><text x="539" y="66" font-size="14" fill="{G}" text-anchor="middle">{L["ex"]}</text>')
    s.append(f'<path class="ti-sig ti-glt" d="M602,107 L636,107" fill="none"/><g class="ti-gltb"><rect x="636" y="86" width="56" height="42" rx="5"/><text x="664" y="113" font-size="16" font-weight="bold" text-anchor="middle">{L["glt"]}</text></g>')
    s.append(f'<path class="ti-sig ti-hupe" d="M584,142 L584,160 L616,160 L616,188" fill="none"/><g class="ti-alarm"><circle class="ti-schein" cx="616" cy="214" r="34"/><path d="M600,226 a16,18 0 0 1 32,0 z"/><rect x="594" y="226" width="44" height="9" rx="2" fill="{G}"/><path class="ti-ton" d="M646,204 q8,10 0,20 M656,197 q14,17 0,34" fill="none"/></g><text x="616" y="262" font-size="15" fill="{G}" text-anchor="middle">{L["horn"]}</text>')
    s.append("</svg>")
    return "".join(s)


def havarie(L, lang):
    btn = "".join(f'<button type="button" data-stufe="{i}" aria-pressed="{"true" if i == 1 else "false"}">{(str(i) + " · ") if i else ""}{t}</button>' for i, t in enumerate(L["st"]))
    return f"""<figure class="ti-box ti-hav r290-havarie" data-stufe="1">
      <div class="ti-stufen" role="group" aria-label="{L["grp"]}" hidden>{btn}</div>
      {_svg(L)}
      <dl class="ti-status" aria-live="polite" hidden><div><dt>{L["ausl"]}</dt><dd class="a"></dd></div><div><dt>{L["reak"]}</dt><dd class="r"></dd></div></dl>
      <figcaption>{L["fuss"]}</figcaption>
    </figure>"""


ART = {"FLAECHE": flaeche, "REGLER": regler, "HAVARIE": havarie}
JS = '<script src="/technik-interaktiv.js" defer></script>'


def setzen(s, lang):
    """Platzhalter bzw. vorhandene Blöcke durch die Fassung in der Sprache der Seite ersetzen."""
    for k, fn in ART.items():
        neu = f"<!-- TI:{k} -->{fn(T[lang], lang)}<!-- /TI:{k} -->"
        s = re.sub(rf"<!-- TI:{k} -->(?:.*?<!-- /TI:{k} -->)?", lambda m: neu, s, flags=re.S)
    return s
