<?php
/* © Silent Engineering di Romolo Vicari – ForCoTech.
   EU-Empfänger für das Anfrageformular von www.forcotech.com (ersetzt FormSubmit).
   Läuft auf dem Webhosting (Webland) unter https://form.forcotech.com/anfrage.php.
   Nimmt die Anfrage als JSON oder multipart/form-data an (wie anfrage.js sie sendet) und schickt sie
   per E-Mail mit Anhängen an EMPFAENGER. Speichert nichts, protokolliert keine personenbezogenen Daten.
   Antwort: {"success":true} bzw. {"success":false,"message":"…"}. */

const EMPFAENGER = 'info@forcotech.com';
const ABSENDER   = 'formular@forcotech.com';          // Postfach/Alias auf der Domain anlegen (SPF)
const HERKUNFT   = ['https://www.forcotech.com', 'https://forcotech.com'];
const MAX_GESAMT = 11 * 1024 * 1024;                   // Datenblatt + Fotos (Formular erlaubt 10 MB)
const MAX_DATEIEN = 7;                                 // 1 Datenblatt + 6 Fotos
const TYPEN = ['application/pdf', 'image/jpeg', 'image/png', 'image/webp', 'image/heic', 'image/heif'];

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if (in_array($origin, HERKUNFT, true)) {
    header('Access-Control-Allow-Origin: ' . $origin);
    header('Vary: Origin');
    header('Access-Control-Allow-Methods: POST, OPTIONS');
    header('Access-Control-Allow-Headers: Content-Type, Accept');
}
function antwort(int $code, bool $ok, string $msg = ''): void {
    http_response_code($code);
    echo json_encode($ok ? ['success' => true] : ['success' => false, 'message' => $msg]);
    exit;
}
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') antwort(204, true);
if ($_SERVER['REQUEST_METHOD'] !== 'POST') antwort(405, false, 'POST erwartet');
if (!in_array($origin, HERKUNFT, true)) antwort(403, false, 'Herkunft nicht erlaubt');
if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0) > MAX_GESAMT + 512 * 1024) antwort(413, false, 'Zu groß');

// Felder einlesen
$ct = $_SERVER['CONTENT_TYPE'] ?? '';
if (stripos($ct, 'application/json') === 0) {
    $felder = json_decode(file_get_contents('php://input', false, null, 0, 256 * 1024), true);
    if (!is_array($felder)) antwort(400, false, 'Ungültige Daten');
} else {
    $felder = $_POST;
}
$text = function ($v, int $max = 4000): string {
    $v = is_scalar($v) ? (string)$v : '';
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v);
    return mb_substr(trim($v), 0, $max);
};
$einzeilig = fn($v, int $max = 300) => str_replace(["\r", "\n"], ' ', $text($v, $max));

$betreff = $einzeilig($felder['_subject'] ?? 'Anfrage forcotech.com', 200);
$antwortAn = $einzeilig($felder['_replyto'] ?? '', 254);
if (!filter_var($antwortAn, FILTER_VALIDATE_EMAIL)) antwort(422, false, 'E-Mail-Adresse fehlt');

$zeilen = [];
$anzahl = 0;
foreach ($felder as $k => $v) {
    if (!is_string($k) || $k === '' || $k[0] === '_') continue;
    if (++$anzahl > 30) break;
    $zeilen[] = $einzeilig($k, 80) . ': ' . $text($v);
}
if (!$zeilen) antwort(422, false, 'Keine Angaben');

// Anhänge prüfen
$anhaenge = [];
$summe = 0;
$finfo = new finfo(FILEINFO_MIME_TYPE);
foreach ($_FILES as $f) {
    if (!is_array($f) || is_array($f['name'])) continue;
    if ($f['error'] === UPLOAD_ERR_NO_FILE) continue;
    if ($f['error'] !== UPLOAD_ERR_OK || !is_uploaded_file($f['tmp_name'])) antwort(400, false, 'Upload fehlgeschlagen');
    if (count($anhaenge) >= MAX_DATEIEN) antwort(413, false, 'Zu viele Dateien');
    $typ = $finfo->file($f['tmp_name']);
    if (!in_array($typ, TYPEN, true)) antwort(415, false, 'Dateityp nicht erlaubt');
    $summe += (int)$f['size'];
    if ($summe > MAX_GESAMT) antwort(413, false, 'Zu groß');
    $name = preg_replace('/[^A-Za-z0-9._ -]/', '_', basename($f['name']));
    $anhaenge[] = ['name' => mb_substr($name ?: 'anhang', 0, 100), 'typ' => $typ, 'daten' => file_get_contents($f['tmp_name'])];
}

// E-Mail zusammenbauen (MIME)
$grenze = 'fct-' . bin2hex(random_bytes(12));
$kopf = implode("\r\n", [
    'From: ForCoTech Anfrageformular <' . ABSENDER . '>',
    'Reply-To: ' . $antwortAn,
    'MIME-Version: 1.0',
    'Content-Type: multipart/mixed; boundary="' . $grenze . '"',
]);
$body = "--$grenze\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
      . chunk_split(base64_encode(implode("\n", $zeilen) . "\n\n— gesendet über das Formular auf www.forcotech.com\n"));
foreach ($anhaenge as $a) {
    $body .= "--$grenze\r\nContent-Type: {$a['typ']}; name=\"{$a['name']}\"\r\n"
           . "Content-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"{$a['name']}\"\r\n\r\n"
           . chunk_split(base64_encode($a['daten']));
}
$body .= "--$grenze--\r\n";

$ok = mail(EMPFAENGER, '=?UTF-8?B?' . base64_encode($betreff) . '?=', $body, $kopf, '-f' . ABSENDER);
if (!$ok) antwort(502, false, 'Versand fehlgeschlagen');
antwort(200, true);
