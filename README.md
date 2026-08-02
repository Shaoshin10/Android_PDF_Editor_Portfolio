# Mobile PDF Editor

![Status](https://img.shields.io/badge/Status-Funktionsfähiger%20Android--Prototyp-6f42c1)
![Framework](https://img.shields.io/badge/Flutter-Dart-02569B?logo=flutter&logoColor=white)
![Plattform](https://img.shields.io/badge/Zielplattform-Android-3DDC84?logo=android&logoColor=white)
![Verarbeitung](https://img.shields.io/badge/Datenverarbeitung-Lokal-2f855a)
![Repository](https://img.shields.io/badge/Repository-Portfolio%20ohne%20Produktionscode-2f855a)

**Mobile PDF Editor** ist ein von mir entwickelter Flutter-/Dart-Prototyp für Android.  
Die App bildet einen lokalen Dokumenten-Workflow ab: PDFs importieren, in Ordnern organisieren, seitenweise anzeigen, mit Texten, Zeichnungen und Unterschriften ergänzen und anschließend als neue PDF-Datei exportieren.

> Dieses öffentliche Repository ist eine bewusst reduzierte Portfolio-Dokumentation.  
> Das vollständige Flutter-Projekt und die zentrale Editor- sowie Exportlogik befinden sich in einem privaten Entwicklungs-Repository.

<p align="center">
  <img src="docs/screenshots/04-editor-overview.jpg" alt="Editoransicht des Mobile PDF Editors" width="360">
</p>

## Projekt in 30 Sekunden

| Bereich | Stand |
|---|---|
| Framework | Flutter |
| Sprache | Dart |
| Zielplattform | Android |
| Status | Funktionsfähiger Prototyp |
| Datenverarbeitung | Lokal auf dem Gerät, ohne eigenen Backend-Server |
| Meine Aufgaben | Konzeption, Architektur, Implementierung, UI, Dateiverarbeitung, Debugging und Dokumentation |
| Schwerpunkte | PDF-Verarbeitung, Touch-Interaktion, Koordinatentransformation und lokale Dateiverwaltung |

## Anwendungsablauf

```text
PDF importieren
→ lokalen Ordner auswählen
→ Dokument öffnen
→ Seite anzeigen und zoomen
→ Bearbeitungswerkzeug wählen
→ Text, Zeichnung oder Unterschrift platzieren
→ Element verschieben oder skalieren
→ bearbeitetes Dokument lokal exportieren
```

## Umgesetzte Funktionen

### Lokale Dokumentverwaltung

- PDFs über die System-Dateiauswahl importieren
- lokale Bereiche für Formulare und Kundendokumente
- eigene Unterordner erstellen
- durch Ordner navigieren
- mehrere Dateien oder Ordner auswählen
- ausgewählte Inhalte nach Bestätigung löschen

### PDF-Anzeige

- mehrseitige PDFs lokal öffnen
- Seiten vertikal durchblättern
- aktuelle Seite und Gesamtseitenzahl anzeigen
- Seiten für die mobile Ansicht rendern
- in Seiten hineinzoomen
- gespeicherte Kommentarannotationen erneut anzeigen

### PDF-Bearbeitung

- Freihandzeichnungen
- eigene Textfelder
- nachträgliche Textbearbeitung
- Schriftgröße und Textfarbe
- Markierung und Durchstreichung innerhalb eigener Textfelder
- Kommentare zu ausgewählten Textbereichen
- handschriftliche Unterschriften
- lokale Speicherung und Wiederverwendung einer Signatur
- Elemente auswählen, verschieben, skalieren, einfärben und löschen
- Editorzustände getrennt nach PDF-Seite verwalten

### Export

- bearbeitete Dokumente als neue PDF speichern
- Dateinamen vor dem Export ändern
- datumsbasierten Dateinamen vorschlagen
- verschiedene lokale Zielordner wählen
- ursprüngliche PDF-Seitenabmessungen berücksichtigen
- eigene Kommentare als PDF-Notizannotationen einbetten

## Technischer Schwerpunkt: normalisierte Koordinaten

Die sichtbare PDF-Seite besitzt je nach Smartphone, Zoomstufe und Dokumentformat andere Abmessungen. Editorobjekte werden deshalb nicht nur in absoluten Bildschirmpixeln beschrieben.

Positionen und Größen werden relativ zur PDF-Seite in einem Wertebereich von `0.0` bis `1.0` gespeichert:

```text
Bildschirmposition
→ relative Position innerhalb der dargestellten Seite
→ normalisierte Koordinate
→ Skalierung auf die echte PDF-Seitengröße beim Export
```

Dadurch bleiben Textfelder, Zeichnungen und Unterschriften unabhängig von der aktuellen Bildschirmauflösung an derselben inhaltlichen Stelle.

Ein kleiner, generalisierter Dart-Auszug befindet sich unter  
[code_samples/normalized_pdf_coordinates_example.dart](code_samples/normalized_pdf_coordinates_example.dart).

## Architektur

```mermaid
flowchart TB
    FILES[Lokale Dokumentverwaltung] --> VIEWER[PDF-Viewer]
    VIEWER --> EDITOR[Editor-Oberfläche]

    EDITOR --> TOOL[Werkzeugsteuerung]
    EDITOR --> MODEL[Gemeinsames Elementmodell]
    EDITOR --> SIGNATURE[Signatur-Dialog]

    TOOL --> MODEL
    SIGNATURE --> MODEL

    MODEL --> SAVE[PDF-Export-Service]
    VIEWER --> SAVE
    SAVE --> OUTPUT[Neue lokale PDF-Datei]
```

Die Architektur trennt:

- App-Einstieg und Navigation
- Datei- und Ordnerverwaltung
- PDF-Anzeige
- Editoroberfläche und Touch-Interaktionen
- Werkzeugzustand
- gemeinsames Datenmodell der Editorobjekte
- Signaturerfassung
- Rendering und PDF-Export

Eine ausführlichere Einordnung steht in [docs/ARCHITEKTUR.md](docs/ARCHITEKTUR.md).

## Einheitliches Elementmodell

Die unterschiedlichen Ergänzungen werden über ein gemeinsames fachliches Modell beschrieben:

- eindeutige ID
- PDF-Seitennummer
- Elementtyp
- normalisierte Position und Größe
- Farbe und Deckkraft
- Text- oder Bilddaten
- Freihandpunkte
- Textformatierungen
- zugeordnete Kommentare

Dieses Modell ermöglicht eine gemeinsame Auswahl-, Verschiebe-, Skalierungs- und Exportlogik für unterschiedliche Editorobjekte.

## Technische Herausforderungen

- Touch-Koordinaten zuverlässig auf die sichtbare PDF-Seite abbilden
- Bildschirm-, Render- und PDF-Koordinaten ineinander überführen
- Editorobjekte über mehrere Seiten hinweg getrennt verwalten
- interaktive Elemente auswählen, verschieben und skalieren
- transparente Signaturbilder erzeugen
- gerenderte PDF-Seiten mit eigenen Overlays kombinieren
- PDF-Kommentarannotationen mit Metadaten erzeugen und wiedererkennen
- lokale Dateien und Verzeichnisse asynchron verwalten
- Android-Speicherorte und Berechtigungsmodelle berücksichtigen

## Datenschutzorientierter Ansatz

Die Kernfunktionen arbeiten ohne eigenen Backend-Server:

- Dokumente werden lokal verarbeitet
- PDFs werden nicht automatisch in eine Cloud hochgeladen
- eine gespeicherte Signatur verbleibt im App-Dokumentordner
- für die Kernbearbeitung ist kein Benutzerkonto erforderlich

Das ist eine Architekturentscheidung des Prototyps und ersetzt keine formale Sicherheitsprüfung einer produktiven Veröffentlichung.

Weitere Details: [docs/DATENSCHUTZ_UND_SICHERHEIT.md](docs/DATENSCHUTZ_UND_SICHERHEIT.md)

## Bekannte Grenzen des Prototyps

- Beim Export werden die ursprünglichen PDF-Seiten derzeit gerendert und als Hintergrund des neuen Dokuments verwendet. Die ursprüngliche Text- oder Vektorebene kann dadurch verloren gehen.
- Eingebettete Ergänzungen sind nach erneutem Öffnen nicht automatisch wieder als einzelne Editorobjekte bearbeitbar.
- Für vollständig wiederbearbeitbare Projekte wäre ein separates Projektformat notwendig.
- Android-Zielordner benötigen für verschiedene Android-Versionen noch eine robustere Anbindung an das Storage Access Framework.
- Die vorhandenen automatisierten Tests decken die tatsächlichen App-Funktionen noch nicht ausreichend ab.
- Die Anwendung ist Android-orientiert; andere von Flutter angelegte Plattformziele wurden nicht vollständig validiert.

Diese Einschränkungen werden bewusst dokumentiert, statt einen höheren Reifegrad vorzutäuschen.

## Weitere Ansichten

<table>
  <tr>
    <td width="50%" align="center">
      <img src="docs/screenshots/01-document-library.jpg" alt="Lokale Dokumentverwaltung" width="300">
    </td>
    <td width="50%" align="center">
      <img src="docs/screenshots/02-folder-content.jpg" alt="Ordnerinhalt mit PDF" width="300">
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Dokumentverwaltung</strong></td>
    <td align="center"><strong>Ordnerinhalt</strong></td>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/screenshots/03-pdf-viewer.jpg" alt="Mehrseitige PDF-Anzeige" width="300">
    </td>
    <td align="center">
      <img src="docs/screenshots/05-text-tools.jpg" alt="Textwerkzeuge" width="300">
    </td>
  </tr>
  <tr>
    <td align="center"><strong>PDF-Viewer</strong></td>
    <td align="center"><strong>Text und Formatierung</strong></td>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/screenshots/06-signature-pad.jpg" alt="Unterschrift zeichnen" width="300">
    </td>
    <td align="center">
      <img src="docs/screenshots/07-signature-placement.jpg" alt="Unterschrift platzieren" width="300">
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Signatur erfassen</strong></td>
    <td align="center"><strong>Signatur platzieren</strong></td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <img src="docs/screenshots/08-pdf-export.jpg" alt="PDF lokal exportieren" width="300">
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center"><strong>Lokaler PDF-Export</strong></td>
  </tr>
</table>

## Qualitätssicherung

Der aktuelle Prototyp wird über statische Analyse und wiederholbare manuelle Tests geprüft. Dazu gehören:

- Import und lokale Ablage
- Ordnernavigation und Auswahlmodus
- mehrseitige Anzeige
- Zoom und Seitenwechsel
- Erstellen, Auswählen, Verschieben und Skalieren aller Elementtypen
- Signatur speichern und wiederverwenden
- Export in die vorgesehenen Zielordner
- Prüfung von Dateiname und Seitengröße
- erneutes Öffnen von Kommentarannotationen
- Fehlerfälle bei ungültigen oder nicht zugänglichen Dateien

Geplante automatisierte Tests sind in  
[docs/QUALITAETSSICHERUNG.md](docs/QUALITAETSSICHERUNG.md) dokumentiert.

## Geplante Weiterentwicklung

- Rückgängig und Wiederholen
- speicherbares Projektformat für spätere Weiterbearbeitung
- Erhalt der ursprünglichen Text- und Vektorebene
- Seiten drehen, löschen, duplizieren und neu sortieren
- bessere Storage-Access-Framework-Integration
- Dateiumbenennung und Suche
- Vorschaubilder
- Tablet- und Querformatoptimierung
- Barrierefreiheitsprüfung
- Unit-, Widget- und Integrationstests
- automatisierte Qualitätsprüfung des privaten Projekts

Details: [docs/ROADMAP.md](docs/ROADMAP.md)

## Warum der vollständige Quellcode nicht öffentlich ist

Dieses Repository soll Arbeitgebern den sichtbaren Funktionsumfang, meine Architekturentscheidungen, technische Problemstellungen und meine Entwicklungsweise zeigen. Es ist kein Open-Source-Release.

Nicht enthalten sind insbesondere:

- das startbare Flutter-Projekt
- vollständige Dateien aus `lib/`
- Android- und weitere Plattformprojekte
- Editor- und Exportimplementierung
- konkrete Persistenz- und Dateiverwaltungslogik
- vollständige Abhängigkeits- und Buildkonfiguration
- Signatur- und Kommentarverarbeitung
- private Git-Historie

Ein geführter Code-Walkthrough des privaten Projekts kann im Rahmen eines Bewerbungsprozesses erfolgen.

## Dokumentation

- [Architektur](docs/ARCHITEKTUR.md)
- [Technische Entscheidungen](docs/TECHNISCHE_ENTSCHEIDUNGEN.md)
- [Datenschutz und Sicherheit](docs/DATENSCHUTZ_UND_SICHERHEIT.md)
- [Qualitätssicherung](docs/QUALITAETSSICHERUNG.md)
- [Roadmap](docs/ROADMAP.md)
- [Öffentlicher Umfang](docs/OEFFENTLICHER_UMFANG.md)
- [English project summary](README_EN.md)

## Autor

**Justin Plath**  
Softwareentwicklung mit Schwerpunkt auf anwendungsnaher Problemlösung, strukturierter Systemarchitektur und nachvollziehbarer technischer Dokumentation.

Kontakt über mein GitHub-Profil.

## Rechte

Dieses Repository gewährt keine Open-Source-Lizenz. Inhalte dürfen betrachtet und im Rahmen einer Portfolio-Bewertung verlinkt werden. Weitere Nutzung, Vervielfältigung oder Weitergabe ist nicht gestattet.

Siehe [NOTICE.md](NOTICE.md).
