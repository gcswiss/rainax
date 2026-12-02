# Webseite RAINAX AG

Statische Webseite (HTML, CSS, JavaScript, ohne Build-Schritt), gebaut nach dem «Bauplan Webseite RAINAX AG» (13.10.2026).
Gestaltung: «Mission Control über der Erde». Instrument-Sprache nach der Factory-Referenz (Geist Mono-Labels,
Haarlinien, Dashboard-Fenster, helle Karte auf dunklem Grund), Tiefe und Aurora-Verlauf nach der Auros-Referenz
(Nachtblau-Flächen statt Schatten, Partikel-Kugel, grosse Zahlen in Lavendel). Schriften: Geist und Geist Mono.
Farben: Nachtblau `#0E1530` als Kartenfläche, RAINAX-Blau `#2F6BFF` für Linien und Punkte, Orange nur für «live».

## Lokal ansehen

```bash
python3 -m http.server 8000
# → http://localhost:8000
```

Die Pfade sind absolut (`/assets/...`), die Seite muss also über einen Webserver laufen (nicht per Doppelklick).

## Aufbau

| Seite | Datei |
|---|---|
| Startseite | `index.html` |
| Was wir tun | `was-wir-tun/index.html` |
| Projekte | `projekte/index.html` |
| MoodUp | `projekte/moodup/index.html` |
| Über uns | `ueber-uns/index.html` |
| Team | `team/index.html` |
| Kontakt | `kontakt/index.html` |
| Impressum | `impressum/index.html` |
| Datenschutz | `datenschutz/index.html` |
| Fehlerseite | `404.html` |

`assets/css/style.css` enthält alle Design-Tokens, `assets/js/main.js` Menü, Scroll-Effekte, Videos und Formular.

## Unterseiten

Redaktionelles 12-Spalten-Raster: kleines Label mit Index links («(02) Projekte»), Inhalt rechts,
Haarlinien statt Karten. Jede Unterseite hat ein eigenes Muster: Kapitel mit mitlaufendem Inhaltsverzeichnis
(Was wir tun), Projektzeilen mit Faktentabelle (Projekte), Ausgangslage/Lösung/Ergebnis als Zeilen (MoodUp),
Vollbild-Kopf mit Video und Werte als Spalten (Über uns), Themenwahl als Auswahl-Buttons (Kontakt).
Logo: `assets/img/logo-weiss.webp`.

## Hero-Video

Das Hintergrundvideo wird selbst gehostet (kein YouTube): ohne Ton, ohne Bedienelemente, in Endlosschleife.
Die Seite erwartet diese Dateien in `assets/video/`:

| Datei | Zweck |
|---|---|
| `hero.webm` | VP9, kleiner (Chrome, Firefox, Edge) |
| `hero.mp4` | H.264 (Safari, iPhone, alle übrigen) |
| `hero-poster.jpg` | Standbild, bis das Video läuft |

Erstellen aus der Originaldatei (benötigt [ffmpeg](https://ffmpeg.org)):

```bash
tools/encode-video.sh original.mp4          # → assets/video/hero.*
tools/encode-video.sh code.mp4 was-wir-tun  # weiteres Video unter eigenem Namen
```

Das Skript verkleinert auf höchstens 1920 px Breite, entfernt die Tonspur und optimiert für schnelles Laden.
Ziel: zusammen unter ca. 8 MB; ein kurzer Ausschnitt von 10–20 Sekunden reicht für eine Schleife.

Verhalten: Das Video wird erst geladen, wenn es in die Nähe des Bildschirms kommt, pausiert ausserhalb
des Bildschirms und kann unten rechts angehalten werden. Bei «Bewegung reduzieren» im Betriebssystem
wird kein Video geladen. Fehlen die Dateien, bleibt der dunkle Hintergrund stehen.
Dasselbe Video läuft auch im Schlussbild der Startseite.

Das aktuelle Video («Planet Earth Spinning in Space») wurde vor dem Aufbereiten zu einer nahtlosen
Schleife geschnitten: Die letzten 1,5 Sekunden blenden weich in den Anfang über, damit beim Neustart
kein Sprung sichtbar ist.

## MoodUp-Screenshots

Fünf App-Screenshots mit Geräterahmen liegen als transparente WebP (720 px breit) in `assets/img/moodup/`:
`karte-wil`, `karte-region`, `clubs-in-der-naehe`, `location-profil`, `startseite`.
Eingesetzt auf der Startseite (Dashboard), auf «Projekte», auf der MoodUp-Seite (Fächer und drei Einzelbilder)
und auf «Was wir tun» (Apps). Fächer öffnen sich bei Hover.

## Bewegung

Alles ist abgeschaltet, wenn «Bewegung reduzieren» eingestellt ist; Hover-Effekte gibt es nur mit Maus.

- Hero: Titel erscheint Wort für Wort aus der Unschärfe; HUD-Rahmen mit Koordinaten und Ortszeit Wil;
  die Erde reagiert mit Tiefe auf die Maus; beim Scrollen fliegt man in die Erde hinein
- Laufband mit den Leistungen unter dem Hero (hält bei Hover an)
- Einleitung: Die Wörter leuchten beim Lesen nacheinander auf
- Partikel-Kugel (Startseite, «Was wir tun»): rotiert, kippt zur Maus, Punkte weichen dem Mauszeiger aus
- MoodUp-Dashboard: Radar-Sweep und pulsierende Live-Signale
- Karten: Lichtkegel folgt der Maus; Buttons ziehen sich leicht zur Maus hin (magnetisch)
- Prozess und Zeitleiste: Die Linie zeichnet sich selbst, Punkte leuchten nacheinander auf
- Schlussbild: Die Erde zoomt beim Scrollen langsam heraus

## Kontaktformular (PHP)

`kontakt/senden.php` prüft die Eingaben und sendet sie per `mail()` an info@rainax.ch.
Einstellungen stehen oben in der Datei (Empfänger, Absender, Limits). Schutz vor Spam: verstecktes Feld,
Zeitfalle (unter 3 Sekunden = Bot), höchstens 5 Nachrichten pro IP-Adresse und Stunde, Schutz vor
Manipulation der E-Mail-Kopfzeilen. Funktioniert mit und ohne JavaScript.

Voraussetzungen beim Hoster:
- PHP 7.4 oder neuer mit funktionierender `mail()`-Funktion
- Die Absenderadresse `webseite@rainax.ch` muss zur Domain gehören (SPF-Eintrag des Hosters),
  sonst landen Nachrichten im Spam. Nach dem Upload eine Testnachricht senden.

## Hochladen

Alles hochladen ausser `README.md` und `tools/`. Die Seite muss im Hauptverzeichnis der Domain liegen.
`.htaccess` (Apache) setzt Fehlerseite, HTTPS-Weiterleitung, Caching und Sicherheits-Header.
Die HTTPS-Weiterleitung erst nutzen, wenn das SSL-Zertifikat beim Hoster aktiv ist.

Weitere Dateien: `favicon.ico`, `favicon-32.png`, `apple-touch-icon.png` (das «R» aus dem Logo),
`robots.txt`, `sitemap.xml`. Schriften liegen lokal in `assets/fonts/` (keine Verbindung zu Google).

## Noch offen (Platzhalter)

Alle offenen Stellen sind im HTML mit `PLATZHALTER` kommentiert bzw. gelb markiert:

- Dunkle Logo-Version (für helle Flächen), falls später benötigt
- Bilder/Videos: «KI für Immobilien», Team-Porträts, Seitenanfänge der Unterseiten
- Datenschutzerklärung: vorläufige Fassung unter `/datenschutz/`, von einer Fachperson prüfen lassen
  (Hosting-Anbieter ergänzen, sobald bekannt)

## Änderungen an CSS oder JavaScript

Browser behalten `style.css` und `main.js` 7 Tage im Speicher (siehe `.htaccess`). Damit eine Änderung
sofort sichtbar ist, in allen HTML-Dateien die Versionsnummer hinter `?v=` erhöhen (z. B. auf das Datum):

```bash
grep -rl '?v=' --include=*.html . | xargs sed -i 's/?v=[0-9]*/?v=20261203/g'
```
