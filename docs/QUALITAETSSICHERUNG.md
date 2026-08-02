# Qualitätssicherung

## Aktueller Stand

Der Prototyp wurde funktional erprobt und dokumentiert. Die automatisierte Testabdeckung entspricht noch nicht dem gewünschten Zielzustand.

Die Qualitätssicherung umfasst derzeit:

- Dart-/Flutter-Analyse im privaten Projekt
- manuelle Tests auf einem Android-Gerät beziehungsweise Emulator
- dokumentierte bekannte Grenzen
- kontrollierte Tests der wichtigsten Bedienabläufe
- defensive Behandlung von Datei- und Verzeichnisoperationen, soweit bereits umgesetzt
- Versionsverwaltung über Git

## Manueller Smoke-Test

| Prüfung | Erwartetes Ergebnis |
|---|---|
| App-Start | Hauptseite ohne Absturz |
| Standardordner | vorgesehene lokale Bereiche vorhanden |
| PDF-Import | gewählte Datei wird lokal übernommen |
| Ordnernavigation | Vorwärts- und Rückwärtsnavigation korrekt |
| Mehrfachauswahl | Dateien und Ordner auswählbar |
| Löschen | erst nach Bestätigung |
| PDF-Viewer | alle Seiten sichtbar |
| Seitenanzeige | aktuelle Seite und Gesamtzahl plausibel |
| Zoom | Dokument vergrößerbar |
| Editorstart | aktuelle PDF wird in den Editor übernommen |
| Zeichnen | Punkte folgen der Touch-Eingabe |
| Text | Inhalt, Größe und Farbe übernehmbar |
| Signatur | Zeichnen, Übernehmen und Platzieren möglich |
| Auswahl | Elemente einzeln auswählbar |
| Verschieben | Position bleibt innerhalb plausibler Grenzen |
| Skalieren | Größe ändert sich nachvollziehbar |
| Seitenwechsel | Objekte anderer Seiten bleiben erhalten |
| Exportname | Vorschlag und eigene Eingabe funktionieren |
| Exportziel | gewählter Zielordner wird verwendet |
| Ausgabe-PDF | Seitenzahl und sichtbare Ergänzungen korrekt |
| Kommentare | erzeugte Notizen sind in unterstützten Fällen wiedererkennbar |

## Geplante automatisierte Tests

### Unit-Tests

- Normalisierung und Rücktransformation von Koordinaten
- Begrenzung von Positionen und Größen
- Seitenzuordnung von Editorobjekten
- Serialisierung eines Projektformats
- Dateinamenbereinigung
- Auswahl des Ausgabeziels

### Widget-Tests

- Werkzeugwechsel
- Dialoge für Text und Signatur
- Auswahlzustände
- Aktivierung und Deaktivierung von Aktionen
- Fehler- und Bestätigungsmeldungen

### Integrationstests

- PDF importieren und öffnen
- mehrere Seiten bearbeiten
- Signatur speichern und erneut verwenden
- PDF exportieren und erneut öffnen
- Storage-Access-Framework auf unterstützten Android-Versionen

## Schutz des öffentlichen Repositorys

Dieses Portfolio-Repository besitzt einen automatischen Sicherheitscheck. Er verhindert typische versehentliche Veröffentlichungen, darunter:

- `lib/`
- Plattformordner wie `android/`, `ios/` oder `windows/`
- `pubspec.yaml` und `pubspec.lock`
- Dart-Dateien außerhalb des freigegebenen Beispielordners
- APKs, App Bundles und Keystores
- Android-Zugangsdaten und Servicekonfigurationen

Lokal ausführen:

```bash
python tools/verify_public_repo.py
```
