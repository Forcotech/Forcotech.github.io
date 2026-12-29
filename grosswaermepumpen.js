/* © Silent Engineering di Romolo Vicari – ForCoTech. Interaktive Seite /grosswaermepumpen/.
   Daten: grosswaermepumpen/daten.json – [Luftmenge m³/h, L_WA dB(A), Kältemittel-Nr.], ohne Hersteller und Modell.
   Rechenwege: Punktquelle im Halbraum; Haubenwerte aus der Musterauslegung (Leitfaden Großwärmepumpen, Kap. 6). */
(function () {
  "use strict";
  var $ = function (i) { return document.getElementById(i); };
  if (!$("gw-svg")) return;
  var LG = document.documentElement.lang || "de";
  var f0 = new Intl.NumberFormat(LG, { maximumFractionDigits: 0 }), f1 = new Intl.NumberFormat(LG, { minimumFractionDigits: 1, maximumFractionDigits: 1 }), fk = new Intl.NumberFormat(LG, { maximumFractionDigits: 1 });
  var REF = [["R32", "#e2979e"], ["R410A", "#8b8686"], ["R454B", "#1a1a1a"], ["R290", "#c8202f"]], an = [1, 1, 1, 1], D = [];
  var TX = window.GW_TX || {}; /* Übersetzungen: grosswaermepumpen/texte-<sprache>.js, erzeugt aus _src/texte.txt */
  function _(s) { var a = arguments; return (TX[s] || s).replace(/\{(\d)\}/g, function (m, i) { return a[+i + 1]; }); }
  var lg = Math.log10, text = function (i, s) { $(i).textContent = s; };
  var med = function (a) { a = a.slice().sort(function (x, y) { return x - y; }); var n = a.length; return n ? (n % 2 ? a[(n - 1) / 2] : (a[n / 2 - 1] + a[n / 2]) / 2) : NaN; };
  var klem = function (x, a, b) { return Math.min(b, Math.max(a, x)); };
  var NS = "http://www.w3.org/2000/svg";
  function el(p, n, a, t) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; p.appendChild(e); return e; }
  var V = function () { var v = parseFloat($("gw-v").value); return isFinite(v) ? klem(v, 20000, 400000) : 130000; };
  var L = function () { var v = parseFloat($("gw-l").value); return isFinite(v) ? klem(v, 60, 110) : 93; };

  /* 1 Einordnen */
  function plot() {
    var s = $("gw-svg"), w = s.clientWidth, h = s.clientHeight; if (!w) return;
    s.textContent = ""; s.setAttribute("viewBox", "0 0 " + w + " " + h);
    var l = 40, r = 12, o = 24, u = 44, X = function (v) { return l + (lg(v) - lg(19000)) / (lg(410000) - lg(19000)) * (w - l - r); }, Y = function (d) { return o + (101 - d) / 34 * (h - o - u); };
    [70, 75, 80, 85, 90, 95, 100].forEach(function (d) { el(s, "line", { x1: l, x2: w - r, y1: Y(d), y2: Y(d), stroke: "#ece7e7" }); el(s, "text", { x: l - 8, y: Y(d) + 4, "text-anchor": "end" }, d); });
    (w < 460 ? [20, 50, 100, 200, 400] : [20, 30, 50, 100, 200, 300, 400]).forEach(function (v) { el(s, "text", { x: X(v * 1000), y: h - u + 20, "text-anchor": "middle" }, v); });
    el(s, "text", { x: w - r, y: h - 6, "text-anchor": "end" }, _("Luftmenge je Gerät in 1.000 m³/h")); el(s, "text", { x: 0, y: 12 }, _("L_WA in dB(A)"));
    var v = V(), d = L(), a = X(Math.max(19000, v / 1.2)), b = X(Math.min(410000, v * 1.2));
    el(s, "rect", { x: a, y: o, width: b - a, height: h - o - u, fill: "#f3efef" });
    [0, 1, 2, 3].forEach(function (k) { if (an[k]) D.forEach(function (p) { if (p[2] === k) el(s, "circle", { cx: X(p[0]).toFixed(1), cy: Y(p[1]).toFixed(1), r: 3.4, fill: REF[k][1], "fill-opacity": .72 }); }); });
    var y = Y(klem(d, 67.5, 100.5)), x = X(v), re = x > w * .6;
    el(s, "circle", { cx: x, cy: y, r: 9, fill: "#fff", stroke: "#1f5fa8", "stroke-width": 4 });
    var t = el(s, "text", { x: x + (re ? -16 : 16), y: y + 5, "text-anchor": re ? "end" : "start", style: "font-weight:700;font-size:15px;fill:#1f5fa8;paint-order:stroke;stroke:#fff;stroke-width:5px" }, _("Ihr Gerät")); return t;
  }
  function einordnen() {
    var v = V(), d = L(), N = D.filter(function (p) { return an[p[2]] && p[0] >= v / 1.2 && p[0] <= v * 1.2; }), n = N.length;
    if (n < 8) { text("gw-pct", "–"); text("gw-txt", _("Für diese Auswahl gibt es zu wenige vergleichbare Geräte ({0}). Wählen Sie weitere Kältemittel dazu.", n)); text("gw-tip", ""); plot(); return; }
    var laut = N.filter(function (p) { return p[1] > d; }).length, q = Math.round(laut / n * 100), W = N.map(function (p) { return p[1]; }), m = med(W), mi = Math.min.apply(0, W);
    $("gw-pct").innerHTML = _("{0} % <small>sind lauter</small>", q);
    text("gw-txt", _("Verglichen mit {0} Geräten ähnlicher Luftmenge (± 20 %). Der mittlere Wert liegt bei {1} dB(A), das leiseste Gerät bei {2} dB(A).", n, fk.format(m), fk.format(mi)));
    text("gw-tip", d - mi >= 3 ? _("Bei der Geräteauswahl sind bis zu {0} dB möglich. Fragen Sie nach der leisen Ausführung.", fk.format(d - mi)) : _("Ihr Gerät gehört schon zu den leisesten. Mehr bringt nur noch Abstand oder eine Haube."));
    plot();
  }
  REF.forEach(function (r, i) {
    var b = document.createElement("button"); b.type = "button"; b.id = "gw-r" + i; b.style.setProperty("--c", r[1]); b.setAttribute("aria-pressed", "true"); b.innerHTML = "<i></i>" + r[0];
    b.onclick = function () { an[i] = an[i] ? 0 : 1; b.setAttribute("aria-pressed", String(!!an[i])); einordnen(); }; $("gw-ref").appendChild(b);
  });

  /* 2 Heizen und Kühlen */
  var HZ = ["63", "125", "250", "500", "1k", "2k", "4k", "8k"], OK = { h: [102, 97, 92.5, 90, 88.5, 88, 80, 72], k: [84.5, 85, 84.5, 85.5, 84.5, 86.5, 77.5, 70] }, SU = { h: 94, k: 90.5 }, art = "h";
  HZ.forEach(function (z, i) { var d = document.createElement("div"); if (i < 3) d.className = "t"; d.innerHTML = "<b></b><i></i><span>" + z + "</span>"; $("gw-okt").appendChild(d); });
  function okt() {
    $("gw-okt").className = "gw-okt" + (art === "h" ? " h" : "");
    Array.prototype.forEach.call($("gw-okt").children, function (d, i) { d.children[0].textContent = fk.format(OK[art][i]); d.children[1].style.height = (OK[art][i] - 55) / 47 * 80 + "%"; });
    $("gw-sum").innerHTML = f1.format(SU[art]) + " <small>dB(A) " + (art === "h" ? _("beim Heizen") : _("beim Kühlen")) + "</small>";
    text("gw-okttxt", art === "h" ? _("In der Summe nur 3,5 dB(A) mehr als beim Kühlen, bei 63 Hz aber 17,5 dB mehr. Diese tiefen Töne dringen durch leichte Wände und geschlossene Fenster.") : _("Im Kühlbetrieb ist das Spektrum fast flach. Wer mit diesem Wert plant, übersieht das Brummen der Winternacht."));
    $("gw-h").setAttribute("aria-pressed", String(art === "h")); $("gw-k").setAttribute("aria-pressed", String(art === "k"));
  }
  $("gw-h").onclick = function () { art = "h"; okt(); }; $("gw-k").onclick = function () { art = "k"; okt(); };
  var TL = { "-15": 87, "-10": 87.5, "-5": 89.5, "0": 90.5, "5": 90.5, "10": 89, "15": 87.5, "20": 86.5 };
  function temp() {
    var t = $("gw-t").value, l = TL[t]; text("gw-tv", String(t).replace("-", "−") + " °C"); text("gw-tl", f1.format(l) + " dB(A)");
    text("gw-ttxt", l === 90.5 ? _("Der lauteste Punkt liegt hier zwischen 0 und 5 °C, also in vielen Winternächten.") : _("{0} dB unter dem lautesten Punkt, der hier zwischen 0 und 5 °C liegt.", fk.format(90.5 - l)));
  }
  $("gw-t").oninput = temp;

  /* 3 Pegel */
  var M = [[_("Keine Haube"), 0, 0], [_("Haube mit Gittern"), 5.6, _("Sichtschutz")], [_("Haube, Röhren 0,5 m"), 8.7, _("wenig Platz")], [_("Haube, Röhren 1,0 m"), 13.4, _("Regelfall")], [_("Doppelschalig, 1,5 m"), 18, _("Tiefton")]], mw = 0;
  M.forEach(function (m, i) {
    var b = document.createElement("button"); b.type = "button"; b.id = "gw-m" + i; b.innerHTML = "<b>" + m[0] + "</b>" + (m[1] ? "−" + f1.format(m[1]) + " dB, " + m[2] : _("Gerät frei aufgestellt"));
    b.onclick = function () { mw = i; pegel(); }; $("gw-m").appendChild(b);
  });
  function pegel() {
    M.forEach(function (m, i) { $("gw-m" + i).setAttribute("aria-pressed", String(i === mw)); });
    var d = +$("gw-d").value, n = +$("gw-n").value, z = +$("gw-g").value, kr = +$("gw-r").value, be = $("gw-b").value, zu = be === "h" ? 0 : 3.5, le = $("gw-leise").checked ? 4.5 : 0, to = $("gw-ton").checked ? 3 : 0;
    var roh = L() + zu + 10 * lg(n) - 20 * lg(d) - 8 + kr + to, lp = roh - le - M[mw][1], diff = Math.round((lp - z) * 10) / 10, ok = diff <= 0, R = document.querySelector(".gw-res");
    text("gw-dv", d + " m"); $("gw-lp").innerHTML = _("{0} <small>dB(A) am Fenster</small>", f1.format(lp));
    R.className = "gw-res " + (ok ? "ok" : "no");
    text("gw-ur", ok ? _("Richtwert eingehalten, {0} dB Reserve", f1.format(-diff)) : _("{0} dB über dem Nachtrichtwert", f1.format(diff)));
    var P = function (x) { return klem((x - 20) / 50 * 100, 1, 100); };
    $("gw-fill").style.width = P(lp) + "%"; $("gw-lim").style.left = P(z) + "%"; $("gw-lim").firstChild.textContent = _("Richtwert {0}", z);
    var W = [[_("Schallleistung laut Eingabe"), L()], zu ? [_("Heizbetrieb (Beispielwert)"), zu, 1] : 0, n > 1 ? [_("{0} Geräte", n), 10 * lg(n), 1] : 0, [_("Abstand {0} m", d), -20 * lg(d) - 8, 1], kr ? [_("Reflexion"), kr, 1] : 0, to ? [_("Tonzuschlag"), to, 1] : 0, le ? [_("Leise Ausführung"), -le, 1] : 0, mw ? [M[mw][0], -M[mw][1], 1] : 0].filter(Boolean);
    $("gw-weg").innerHTML = W.map(function (w) { return "<li><span>" + w[0] + "</span><b>" + (w[2] ? (w[1] < 0 ? "−" : "+") : "") + f1.format(Math.abs(w[1])) + " dB</b></li>"; }).join("");
    var rat = "";
    if (ok) rat = -diff < 3 ? _("Knapp. Mit der Unsicherheit von etwa 3 dB sollte der Nachweis je Oktave folgen.") : _("Gute Ausgangslage. Vorbelastung und Oktavwerte trotzdem prüfen.");
    else { var g = M.findIndex(function (m) { return roh - le - m[1] <= z; }); rat = g > 0 ? _("Einfachste passende Lösung in dieser Vorbemessung: {0}.", M[g][0]) : le ? _("Eine Haube allein reicht nicht. Standort ändern oder projektbezogen auslegen.") : (roh - 4.5 - 18 <= z ? _("Erst leise Ausführung und Haube zusammen reichen.") : _("Auch leise Ausführung und Haube reichen nicht. Standort ändern oder projektbezogen auslegen.")); }
    text("gw-rat", rat);
  }
  ["gw-n", "gw-g", "gw-d", "gw-b", "gw-r", "gw-ton", "gw-leise"].forEach(function (i) { $(i).addEventListener("input", pegel); });

  /* 4 Luft und Größe – Median von Länge, Breite, Höhe je Größenklasse (Gerätebibliothek) */
  function typ(v) { return v < 50000 ? [3.26, 1.1, 1.91] : v < 100000 ? [3.6, 1.55, 2.3] : v < 200000 ? [4.8, 2.25, 2.45] : [8.75, 2.2, 2.45]; }
  function groesse() {
    var v = V(), G = typ(v), HL = G[0] + 1.6, HH = G[2] + .95, HB = G[1] + 1.6, s = $("gw-gr"), W = s.clientWidth, H = s.clientHeight; if (!W) return;
    s.textContent = ""; s.setAttribute("viewBox", "0 0 " + W + " " + H);
    var k = Math.min((W - 90) / (HL + 1.7), (H - 62) / HH), g = H - 34, x = (W - (HL + 1.7) * k) / 2 + 1.7 * k, n = Math.max(4, Math.round(HL / .95)), b = HL * k / n, i;
    var R = function (a, y, w, h, f, st) { el(s, "rect", { x: a, y: y, width: w, height: h, fill: f, stroke: st || "none", "stroke-width": 1.5 }); };
    el(s, "line", { x1: 0, x2: W, y1: g, y2: g, stroke: "#8a8383", "stroke-width": 2 });
    R(x, g - HH * k, HL * k, HH * k, "#d9dadb", "#1a1a1a");
    for (i = 0; i < n; i++) { R(x + i * b, g - HH * k, b, HH * k, "none", "#9a9c9e"); R(x + i * b + b * .12, g - HH * k * .97, b * .76, HH * k * .13, "#4a4c4e"); R(x + i * b + b * .12, g - HH * k * .16, b * .76, HH * k * .13, "#4a4c4e"); }
    el(s, "rect", { x: x + .8 * k, y: g - (G[2] + .1) * k, width: G[0] * k, height: G[2] * k, fill: "none", stroke: "#c8202f", "stroke-width": 2, "stroke-dasharray": "7 5" });
    var p = x - 1.05 * k, u = 1.8 * k / 100;
    el(s, "circle", { cx: p, cy: g - 91.5 * u, r: 8.5 * u, fill: "#1a1a1a" });
    el(s, "path", { d: "M-14 -80H14Q19 -80 19 -74V-44H12V0H2V-40H-2V0H-12V-44H-19V-74Q-19 -80 -14 -80Z", transform: "translate(" + p + " " + g + ") scale(" + u + ")", fill: "#1a1a1a" });
    el(s, "text", { x: p, y: g + 22, "text-anchor": "middle" }, _("1,80 m")); el(s, "text", { x: x + HL * k / 2, y: g + 22, "text-anchor": "middle" }, f1.format(HL) + " m");
    el(s, "text", { x: x + HL * k, y: g - HH * k - 9, "text-anchor": "end" }, _("Höhe {0} m", f1.format(HH)));
    text("gw-grtxt", _("Für ein typisches Gerät mit {0} m³/h, rot gestrichelt: rund {1} × {2} × {3} m mit 800 mm Abstand ringsum. Längere Schalldämpfer machen die Haube höher.", f0.format(v), f1.format(HL), f1.format(HB), f1.format(HH)));
  }

  function luft() {
    var v = V(), w = +$("gw-w").value, frei = v / 3600 / w, rohr = frei / .41, dp = .6 * 1.24 * 2 * w * w;
    var G = typ(v), HL = G[0] + 1.6, HB = G[1] + 1.6, da = HL * HB, an2 = rohr / da;
    text("gw-wv", f1.format(w) + " m/s"); $("gw-a").innerHTML = _("{0} m² <small>je Seite</small>", f0.format(rohr));
    text("gw-atxt", _("So groß müssen Zuluft- und Abluft-Schalldämpfer für {0} m³/h jeweils sein. Frei durchströmt sind davon {1} m². Druckverlust zusammen rund {2} Pa.", f0.format(v), f1.format(frei), f0.format(dp)));
    text("gw-p", an2 > .85 ? _("Die Abluft bräuchte {0} % des Haubendachs, mehr als etwa 85 % lassen sich nicht bauen. Schneller durchströmen oder die Haube vergrößern.", f0.format(an2 * 100)) : dp >= 30 ? _("Passt aufs Dach ({0} % der Fläche), kostet aber viel Druck. Der Hersteller muss die Pressung freigeben, in der Prognose kommen 2 dB dazu.", f0.format(an2 * 100)) : dp >= 20 ? _("Passt aufs Dach. Ab 20 Pa muss der Hersteller die externe Pressung bestätigen.") : _("Passt aufs Dach, der Druckverlust ist meist unkritisch."));
    var s = $("gw-fl"), W = s.clientWidth, H = s.clientHeight; if (!W) return; s.textContent = ""; s.setAttribute("viewBox", "0 0 " + W + " " + H);
    var lmax = Math.max(HL, rohr / HB), k = Math.min((W - 20) / lmax, (H - 70) / HB), x0 = 10, y0 = 34, zuviel = an2 > .85;
    el(s, "rect", { x: x0, y: y0, width: HL * k, height: HB * k, fill: "#f3efef", stroke: "#1a1a1a", "stroke-width": 2 });
    el(s, "rect", { x: x0, y: y0, width: rohr / HB * k, height: HB * k, fill: zuviel ? "#c8202f" : "#2f7d4f", "fill-opacity": .32, stroke: zuviel ? "#c8202f" : "#2f7d4f", "stroke-width": 2 });
    el(s, "text", { x: x0, y: 20, style: "font-weight:700;font-size:15px;fill:" + (zuviel ? "#9e1724" : "#20683d") }, _("Abluft-Schalldämpfer {0} m²", f0.format(rohr)));
    el(s, "text", { x: x0, y: y0 + HB * k + 22, style: "font-weight:700;font-size:15px;fill:#1a1a1a" }, _("Haubendach {0} × {1} m = {2} m²", f1.format(HL), f1.format(HB), f0.format(da)));
  }
  $("gw-w").oninput = luft;

  /* 5 Kältemittel */
  var KM = [["R410A", 2088], ["R32", 675], ["R454B", 465], ["R290", 0]], kl = 2;
  function km() {
    var j = +$("gw-j").value, ab = kl === 1 ? 2027 : 2030; text("gw-jv", j);
    $("gw-km").innerHTML = KM.map(function (k) { var ja = k[1] < 150 || j < ab; return '<li class="' + (ja ? "j" : "n") + '"><span>' + k[0] + "</span><span>" + (k[1] ? _("GWP {0}", f0.format(k[1])) : _("GWP unter 1, brennbar (A3)")) + "</span><b>" + (ja ? _("zulässig") : _("nicht zulässig")) + "</b></li>"; }).join("");
    text("gw-kmt", j < ab ? (ab - j === 1 ? _("Noch ein Jahr, dann bleiben in dieser Klasse nur Kältemittel mit einem GWP unter 150.") : _("Noch {0} Jahre, dann bleiben in dieser Klasse nur Kältemittel mit einem GWP unter 150.", ab - j)) : _("Von diesen vier bleibt nur R290. Die Haube braucht dann Öffnungen am Boden, Gassensoren und ein abgestimmtes Sicherheitskonzept."));
    $("gw-p1").setAttribute("aria-pressed", String(kl === 1)); $("gw-p2").setAttribute("aria-pressed", String(kl === 2));
  }
  $("gw-p1").onclick = function () { kl = 1; km(); }; $("gw-p2").onclick = function () { kl = 2; km(); }; $("gw-j").oninput = km;

  function alles() { einordnen(); pegel(); luft(); groesse(); }
  $("gw-v").addEventListener("input", alles); $("gw-l").addEventListener("input", alles);
  okt(); temp(); km(); pegel(); luft(); groesse();
  var ro = new ResizeObserver(function () { plot(); luft(); groesse(); }); ro.observe($("gw-svg"));
  var start = function (x) { D = x; einordnen(); };
  if (window.GW_DATEN) start(window.GW_DATEN); else fetch("/grosswaermepumpen/daten.json").then(function (r) { return r.json(); }).then(start).catch(function () { text("gw-txt", _("Die Vergleichsdaten konnten nicht geladen werden. Bitte laden Sie die Seite neu.")); });
})();
