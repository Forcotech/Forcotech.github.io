# EU-Empfänger für das Anfrageformular

Ersetzt FormSubmit (Verarbeitung außerhalb der EU möglich) durch ein eigenes PHP-Skript auf dem
Webhosting der Domain. Wird nicht über GitHub Pages ausgeliefert (liegt unter `tools/`).

## Inbetriebnahme

1. Bei Webland eine Subdomain `form.forcotech.com` auf das Webhosting-Paket legen, mit SSL-Zertifikat (HTTPS).
2. Postfach oder Alias `formular@forcotech.com` anlegen (Absender der Mails; nötig, damit SPF passt).
3. `anfrage.php` in das Wurzelverzeichnis der Subdomain hochladen. PHP ab 7.4 mit `fileinfo` und `mail()`.
   Upload-Grenzen in der PHP-Konfiguration mindestens `upload_max_filesize = 11M`, `post_max_size = 12M`.
4. Test von der Live-Seite aus: Formular einmal ohne und einmal mit Datenblatt und Fotos senden; die Mail muss
   bei info@forcotech.com ankommen, „Antworten“ muss an die Adresse des Absenders gehen.
5. In `anfrage.js` `EU_AKTIV = true` setzen.
6. Datenschutz-Texte gleichzeitig umstellen (sonst stimmen sie nicht mehr):
   - `tools/startseite_anfrage.py`: Absatz „Versand“ und Einwilligungstext in allen fünf Sprachen – FormSubmit und
     Art. 49 DSGVO streichen, stattdessen „über unseren Webserver in der EU (Webland) per E-Mail an info@forcotech.com“.
   - `tools/build_legal.py`: Abschnitt zum Formularversand entsprechend.
   - Danach alle Build-Skripte, `build_sprachen.py`, `build_news.py`, `check.py`.
7. Konfigurator (eigenes Repository) nutzt ebenfalls FormSubmit – dort genauso umstellen.

## Was das Skript tut

- Nimmt nur POST von `https://www.forcotech.com` / `https://forcotech.com` an (CORS).
- Akzeptiert JSON (ohne Dateien) oder multipart (Datenblatt `attachment`, Fotos `foto_1` … `foto_6`).
- Prüft Dateitypen (PDF, JPEG, PNG, WebP, HEIC) und Gesamtgröße (11 MB), entfernt Steuerzeichen,
  verhindert Header-Injection (Betreff und Reply-To einzeilig, Reply-To muss gültige Adresse sein).
- Schickt eine Mail mit allen Feldern und Anhängen an info@forcotech.com, Reply-To = Anfragender.
- Speichert nichts auf dem Server und schreibt keine personenbezogenen Daten ins Log.
