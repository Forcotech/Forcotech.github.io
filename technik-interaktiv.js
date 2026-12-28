/* © Silent Engineering di Romolo Vicari – ForCoTech. Interaktive Elemente der Technik-Seite (Markup: tools/technik_interaktiv.py). */
(function () {
  "use strict";
  var $ = function (i) { return document.getElementById(i); };
  var zahl = new Intl.NumberFormat(document.documentElement.lang || "de", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  var kurz = new Intl.NumberFormat(document.documentElement.lang || "de", { maximumFractionDigits: 1 });

  /* Flächenrechner */
  var vol = $("ti-vol"), volR = $("ti-vol-r"), v = $("ti-v");
  if (vol && volR && v) {
    var rechnen = function () {
      var q = parseFloat(vol.value), w = parseFloat(v.value), gut = q > 0 && isFinite(q), a = q / 3600 / w;
      $("ti-v-t").textContent = kurz.format(w);
      $("ti-a").textContent = !gut ? "–" : a < 1 ? new Intl.NumberFormat(document.documentElement.lang, { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(a) : zahl.format(a);
      $("ti-dp").textContent = zahl.format(w * w / 25);
      document.querySelector(".ti-msg").setAttribute("data-fall", w > 7 ? "high" : w < 5 ? "low" : "ok");
    };
    vol.addEventListener("input", function () { if (vol.value) volR.value = vol.value; rechnen(); });
    volR.addEventListener("input", function () { vol.value = volR.value; rechnen(); });
    v.addEventListener("input", rechnen);
    rechnen();
  }

  /* Vergleichsregler */
  document.querySelectorAll(".ti-vgl-b").forEach(function (b) {
    var r = b.querySelector("input"), set = function () { b.style.setProperty("--x", r.value + "%"); };
    r.addEventListener("input", set); set();
  });

  /* R290-Stufen: Auslöser und Reaktion kommen aus der Tabelle .r290-steps */
  var h = document.querySelector(".ti-hav"), zeilen = document.querySelectorAll(".r290-steps tbody tr");
  if (h && zeilen.length > 3) {
    var leiste = h.querySelector(".ti-stufen"), st = h.querySelector(".ti-status");
    var stufe = function (n) {
      h.setAttribute("data-stufe", n);
      leiste.querySelectorAll("button").forEach(function (k, i) { k.setAttribute("aria-pressed", String(i === n)); });
      zeilen.forEach(function (z, i) { z.classList.toggle("ti-an", i === n); });
      st.querySelector(".a").textContent = zeilen[n].cells[1].textContent;
      st.querySelector(".r").textContent = zeilen[n].cells[2].textContent;
    };
    leiste.addEventListener("click", function (e) {
      var k = e.target.closest("button"); if (k) stufe(+k.getAttribute("data-stufe"));
    });
    leiste.hidden = st.hidden = false;
    stufe(0);
  }
})();
