/* Lädt den KI-Assistenten (Bereiche Technik und Projektberatung, Text und Sprache über ElevenLabs).
   Eingebunden über /anfrage.js, auf Seiten ohne Anfrageformular direkt und im Konfigurator (/konfigurator/).
   Die ElevenLabs-Bibliothek wird erst beim ersten Gespräch nachgeladen, vorher entsteht keine Verbindung. */
(function () {
  if (document.querySelector('script[data-ki-assistent]')) return;
  var s = document.createElement('script');
  s.type = 'module';
  s.src = '/ki-assistent/ki-assistent.js';
  s.setAttribute('data-ki-assistent', '');
  s.setAttribute('data-agent-id', 'agent_2201macyjpycepjtvwxzcmw0hm0h');
  s.setAttribute('data-voice-beratung', 'QT6va3HQK8j63EC2r9cw');
  s.setAttribute('data-site', 'forcotech.com');
  s.setAttribute('data-accent', '#c8202f');
  // feste Leisten am unteren Rand (Konfigurator, Prognose, Aufmaß, Hinweisfenster): Knopf rückt darüber
  s.setAttribute('data-avoid', '#uxbar, .minibar, .foot, .ssx');
  // Konfigurator mit mitlaufender Ergebnisspalte: Knopf ohne Text, sonst verdeckt er „Angebot anfordern“
  s.setAttribute('data-compact', 'body.uxdock');
  document.body.appendChild(s);
})();
