/* © Silent Engineering di Romolo Vicari – ForCoTech. Anfrageformular der Startseite (DE/EN/FR/IT/ES).
   Versand über FormSubmit (gleicher Zugang wie der Konfigurator) an info@forcotech.com.
   Klappt der Versand nicht, wird der Text zum Kopieren bzw. als E-Mail angeboten. */
(function () {
  var f = document.getElementById('qf');
  if (!f) return;
  var END = 'https://formsubmit.co/ajax/3793e685b5eeab6c70c5141d3ca8d77e', MAIL = 'info@forcotech.com';
  var T = {
    de: { photos: 'Fotos', max: 'Höchstens 6 Fotos.', remove: 'Foto entfernen', toobig: 'Datenblatt und Fotos zusammen sind zu groß (max. 10 MB). Bitte weniger Fotos oder ein kleineres Datenblatt wählen.', attachph: ' Die Fotos bitte an die E-Mail anhängen.',
      consent: 'Bitte stimmen Sie der Verarbeitung Ihrer Angaben zu.', req: 'Bitte Name und eine gültige E-Mail-Adresse angeben.',
      big: 'Die Datei ist zu groß (max. 10 MB). Bitte eine kleinere Datei wählen oder nach dem Absenden per E-Mail schicken.',
      type: 'Bitte ein PDF oder ein Bild wählen.', sending: 'Wird gesendet …', send: 'Anfrage senden',
      fail: 'Der automatische Versand hat nicht geklappt. Bitte senden Sie den folgenden Text per E-Mail an ' + MAIL + '.',
      attach: ' Die Datei bitte an die E-Mail anhängen.', copied: 'Kopiert – jetzt in eine E-Mail einfügen.', subj: 'Anfrage Startseite – ',
      none: 'nicht beigefügt',
      k: { typ: 'Anlagentyp', name: 'Name', company: 'Firma', email: 'E-Mail', phone: 'Telefon', place: 'Projektort', unit: 'Anlage (Hersteller / Modell)', count: 'Anzahl Geräte', msg: 'Nachricht', file: 'Datenblatt' } },
    en: { photos: 'Photos', max: 'At most 6 photos.', remove: 'Remove photo', toobig: 'Data sheet and photos together are too large (max. 10 MB). Please choose fewer photos or a smaller data sheet.', attachph: ' Please attach the photos to the e-mail.',
      consent: 'Please agree to the processing of your details.', req: 'Please enter your name and a valid e-mail address.',
      big: 'The file is too large (max. 10 MB). Please choose a smaller file or send it by e-mail after submitting.',
      type: 'Please choose a PDF or an image.', sending: 'Sending …', send: 'Send enquiry',
      fail: 'Automatic sending did not work. Please send the following text by e-mail to ' + MAIL + '.',
      attach: ' Please attach the file to the e-mail.', copied: 'Copied – now paste it into an e-mail.', subj: 'Enquiry homepage – ',
      none: 'not attached',
      k: { typ: 'Equipment type', name: 'Name', company: 'Company', email: 'E-mail', phone: 'Phone', place: 'Project location', unit: 'Unit (manufacturer / model)', count: 'Number of units', msg: 'Message', file: 'Data sheet' } },
    fr: { photos: 'Photos', max: '6 photos au maximum.', remove: 'Supprimer la photo', toobig: 'La fiche technique et les photos sont trop volumineuses ensemble (max. 10 Mo). Choisissez moins de photos ou une fiche plus petite.', attachph: ' Merci de joindre les photos à l’e-mail.',
      consent: 'Veuillez accepter le traitement de vos données.', req: 'Veuillez indiquer votre nom et une adresse e-mail valide.',
      big: 'Le fichier est trop volumineux (max. 10 Mo). Choisissez un fichier plus petit ou envoyez-le par e-mail après l’envoi.',
      type: 'Veuillez choisir un PDF ou une image.', sending: 'Envoi en cours …', send: 'Envoyer la demande',
      fail: 'L’envoi automatique n’a pas fonctionné. Veuillez envoyer le texte suivant par e-mail à ' + MAIL + '.',
      attach: ' Merci de joindre le fichier à l’e-mail.', copied: 'Copié – collez-le maintenant dans un e-mail.', subj: 'Demande page d’accueil – ',
      none: 'non joint',
      k: { typ: 'Type d’installation', name: 'Nom', company: 'Société', email: 'E-mail', phone: 'Téléphone', place: 'Lieu du projet', unit: 'Appareil (fabricant / modèle)', count: 'Nombre d’appareils', msg: 'Message', file: 'Fiche technique' } },
    it: { photos: 'Foto', max: 'Al massimo 6 foto.', remove: 'Rimuovi foto', toobig: 'Scheda tecnica e foto insieme sono troppo grandi (max. 10 MB). Scegliete meno foto o una scheda più piccola.', attachph: ' Allegate le foto all’e-mail.',
      consent: 'Acconsentite al trattamento dei vostri dati.', req: 'Indicate il vostro nome e un indirizzo e-mail valido.',
      big: 'Il file è troppo grande (max. 10 MB). Scegliete un file più piccolo o inviatelo per e-mail dopo l’invio.',
      type: 'Scegliete un PDF o un’immagine.', sending: 'Invio in corso …', send: 'Invia richiesta',
      fail: 'L’invio automatico non è riuscito. Inviate il testo seguente per e-mail a ' + MAIL + '.',
      attach: ' Allegate il file all’e-mail.', copied: 'Copiato – ora incollatelo in un’e-mail.', subj: '[IT] Richiesta sito – ',
      none: 'non allegato',
      k: { typ: 'Tipo di impianto', name: 'Nome', company: 'Azienda', email: 'E-mail', phone: 'Telefono', place: 'Luogo del progetto', unit: 'Apparecchio (costruttore / modello)', count: 'Numero di apparecchi', msg: 'Messaggio', file: 'Scheda tecnica' } },
    es: { photos: 'Fotos', max: 'Como máximo 6 fotos.', remove: 'Quitar foto', toobig: 'La ficha técnica y las fotos juntas son demasiado grandes (máx. 10 MB). Elija menos fotos o una ficha más pequeña.', attachph: ' Adjunte las fotos al correo.',
      consent: 'Acepte el tratamiento de sus datos.', req: 'Indique su nombre y una dirección de correo válida.',
      big: 'El archivo es demasiado grande (máx. 10 MB). Elija un archivo más pequeño o envíelo por correo después de enviar.',
      type: 'Elija un PDF o una imagen.', sending: 'Enviando …', send: 'Enviar solicitud',
      fail: 'El envío automático no ha funcionado. Envíe el siguiente texto por correo electrónico a ' + MAIL + '.',
      attach: ' Adjunte el archivo al correo.', copied: 'Copiado – ahora péguelo en un correo.', subj: '[ES] Solicitud web – ',
      none: 'no adjunto',
      k: { typ: 'Tipo de equipo', name: 'Nombre', company: 'Empresa', email: 'Correo electrónico', phone: 'Teléfono', place: 'Ubicación del proyecto', unit: 'Equipo (fabricante / modelo)', count: 'Número de equipos', msg: 'Mensaje', file: 'Ficha técnica' } }
  };
  var L = T[(document.documentElement.lang || 'de').slice(0, 2)] || T.de;
  var $ = function (id) { return document.getElementById(id); };
  var err = $('qErr'), btn = $('qSend');
  function show(m) { err.textContent = m; err.style.display = 'block'; }

  // Fotos vom Aufstellort: im Browser verkleinern (max. 1600 px, JPEG) – dabei fallen Metadaten wie GPS weg
  var PH = [], pin = $('q_photos'), plist = $('q_phlist'), MAXPH = 6;
  function shrink(file) {
    return new Promise(function (res) {
      var url = URL.createObjectURL(file), img = new Image();
      img.onload = function () {
        var k = Math.min(1, 1600 / Math.max(img.naturalWidth, img.naturalHeight)), c = document.createElement('canvas');
        c.width = Math.round(img.naturalWidth * k); c.height = Math.round(img.naturalHeight * k);
        c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
        c.toBlob(function (b) { URL.revokeObjectURL(url); res(b && b.size < file.size ? b : file); }, 'image/jpeg', 0.82);
      };
      img.onerror = function () { URL.revokeObjectURL(url); res(file); };
      img.src = url;
    });
  }
  function drawList() {
    plist.innerHTML = '';
    PH.forEach(function (p, i) {
      var li = document.createElement('li'); if (!p.blob) li.className = 'busy';
      var im = document.createElement('img'); im.alt = L.photos + ' ' + (i + 1); im.src = p.thumb; li.appendChild(im);
      var x = document.createElement('button'); x.type = 'button'; x.textContent = '×'; x.setAttribute('aria-label', L.remove + ' ' + (i + 1));
      x.onclick = function () { URL.revokeObjectURL(p.thumb); PH.splice(PH.indexOf(p), 1); drawList(); };
      li.appendChild(x); plist.appendChild(li);
    });
  }
  if (pin) pin.addEventListener('change', function () {
    err.style.display = 'none';
    [].slice.call(pin.files || []).forEach(function (file) {
      if (!/^image\//i.test(file.type || '') && !/\.(jpe?g|png|heic|heif|webp)$/i.test(file.name)) return;
      if (PH.length >= MAXPH) { show(L.max); return; }
      var p = { name: file.name, thumb: URL.createObjectURL(file), blob: null };
      PH.push(p);
      shrink(file).then(function (b) { p.blob = b; drawList(); });
    });
    pin.value = '';
    drawList();
  });

  f.addEventListener('submit', function (e) {
    e.preventDefault();
    err.style.display = 'none';
    if ($('qHp').value) return; // Spam-Falle
    var v = {};
    ['name', 'company', 'email', 'phone', 'place', 'unit', 'count', 'msg'].forEach(function (k) { v[k] = ($('q_' + k).value || '').trim(); });
    var ts = $('q_typ'); v.typ = ts && ts.value ? ts.options[ts.selectedIndex].text : '';
    if (!v.name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v.email)) return show(L.req);
    if (!$('qConsent').checked) return show(L.consent);
    var fl = $('q_file').files && $('q_file').files[0] ? $('q_file').files[0] : null;
    if (fl && fl.size > 10 * 1024 * 1024) return show(L.big);
    if (fl && !/pdf|image\//i.test(fl.type || '') && !/\.(pdf|png|jpe?g)$/i.test(fl.name)) return show(L.type);
    var phs = PH.filter(function (p) { return p.blob; });
    var tot = (fl ? fl.size : 0) + phs.reduce(function (a, p) { return a + p.blob.size; }, 0);
    if (tot > 10 * 1024 * 1024) return show(L.toobig);

    var F = { _subject: L.subj + (v.company || v.name), _template: 'box', _captcha: 'false', _replyto: v.email };
    Object.keys(v).forEach(function (k) { F[L.k[k]] = v[k]; });
    F[L.k.file] = fl ? fl.name : L.none;
    F[L.photos] = phs.length ? String(phs.length) : L.none;
    var body = Object.keys(v).map(function (k) { return L.k[k] + ': ' + v[k]; }).join('\n') + '\n' + L.k.file + ': ' + F[L.k.file] + '\n' + L.photos + ': ' + F[L.photos];

    btn.disabled = true; btn.textContent = L.sending;
    var req;
    if (fl || phs.length) {
      var fd = new FormData();
      Object.keys(F).forEach(function (k) { fd.append(k, F[k]); });
      if (fl) fd.append('attachment', fl, fl.name);
      phs.forEach(function (p, i) { fd.append('foto_' + (i + 1), p.blob, 'foto-' + (i + 1) + '.jpg'); });
      req = fetch(END, { method: 'POST', headers: { Accept: 'application/json' }, body: fd });
    } else {
      req = fetch(END, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(F) });
    }
    req.then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok || j.success === false || j.success === 'false') throw new Error(j.message || r.status);
        f.style.display = 'none';
        $('qThanks').style.display = 'block';
      });
    }).catch(function () {
      var box = $('qReady');
      $('qReadyMsg').textContent = L.fail + (fl ? L.attach : '') + (phs.length ? L.attachph : '');
      $('qReadyText').value = F._subject + '\n\n' + body;
      $('qMail').href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(F._subject) + '&body=' + encodeURIComponent(body);
      box.hidden = false;
      box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }).then(function () { btn.disabled = false; btn.textContent = L.send; });
  });

  // Knöpfe „… anfragen“ mit data-typ wählen den Anlagentyp vor
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-typ],button[data-typ]');
    if (a && $('q_typ')) $('q_typ').value = a.getAttribute('data-typ');
  });
  var pre = document.body.getAttribute('data-anfrage-typ');
  if (pre && $('q_typ')) $('q_typ').value = pre;

  $('qCopy').addEventListener('click', function () {
    var t = $('qReadyText');
    t.focus(); t.select();
    try { navigator.clipboard.writeText(t.value).then(function () { $('qCopyHint').textContent = L.copied; }); } catch (_) { }
  });
})();

/* KI-Assistent (Bereiche Technik und Projektberatung, Text und Sprache über ElevenLabs).
   Lädt /ki-assistent/ki-assistent.js; die ElevenLabs-Bibliothek wird erst beim ersten Gespräch nachgeladen. */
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
  document.body.appendChild(s);
})();
