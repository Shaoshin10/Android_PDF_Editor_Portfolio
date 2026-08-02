# Technische Entscheidungen

## Flutter und Dart

Flutter ermöglicht eine gemeinsame UI- und Interaktionsschicht und bietet mit Dart eine typisierte Sprache mit asynchronen APIs. Für den Prototyp war insbesondere die schnelle Umsetzung einer touchorientierten Android-Oberfläche wichtig.

Die aktuell angelegten Plattformordner bedeuten nicht automatisch, dass die Anwendung auf allen Flutter-Zielen produktionsreif ist. Der Entwicklungs- und Testschwerpunkt liegt auf Android.

## Lokale Verarbeitung ohne eigenen Server

Der Kernworkflow soll ohne eigenes Backend funktionieren.

**Vorteile**

- Dokumente verlassen nicht automatisch das Gerät
- keine Konto- oder Serververwaltung
- Offline-Nutzung
- geringere Infrastrukturkomplexität

**Trade-offs**

- Android-Speicherzugriff ist versionsabhängig
- Sicherung und Synchronisation liegen beim Benutzer beziehungsweise Betriebssystem
- lokale Signaturen und Dokumente benötigen dennoch einen sicheren Umgang auf dem Gerät

## Normalisierte statt absolute Koordinaten

Absolute Bildschirmpixel hängen von Gerät, Zoom, Seitenformat und Layout ab. Normalisierte Koordinaten sind dagegen dimensionslos.

**Vorteile**

- unabhängig von Bildschirmgröße
- auf unterschiedliche PDF-Seitengrößen übertragbar
- für Verschieben und Skalieren einheitlich
- einfacher serialisierbar

**Wichtig**

Die sichtbare Seite kann Letterboxing oder weitere Offsets besitzen. Vor der Normalisierung muss deshalb zuerst die tatsächliche Renderfläche der PDF-Seite bestimmt werden.

## Gemeinsames Modell für Editorobjekte

Zeichnungen, Texte und Signaturen unterscheiden sich in ihren Nutzdaten, teilen aber Geometrie- und Interaktionsregeln.

Ein gemeinsames Modell reduziert doppelte Logik für:

- Auswahl
- Positionierung
- Skalierung
- Farbe und Deckkraft
- Seitenzuordnung
- Export

Typabhängiges Verhalten bleibt dennoch notwendig.

## Seitenweise Zustandsverwaltung

Eine Map von Seitennummern zu Editorobjekten verhindert, dass Bearbeitungen verschiedener PDF-Seiten miteinander vermischt werden. Sie erlaubt zudem, nur die Elemente der aktuell sichtbaren Seite zu rendern.

## Renderbasierter PDF-Export als Prototypstrategie

Der aktuelle Export rendert die Originalseiten und baut daraus ein neues Dokument auf.

**Vorteile**

- zuverlässig sichtbares Ergebnis
- Overlays lassen sich kontrolliert einbetten
- geeignet für einen frühen funktionsfähigen Prototyp

**Nachteile**

- ursprüngliche Text- und Vektorebene kann verloren gehen
- Suchbarkeit und Textauswahl können eingeschränkt sein
- Dateigröße kann steigen
- vollständige Wiederbearbeitung benötigt ein separates Projektformat

Diese Einschränkung ist dokumentiert und Teil der Roadmap.

## Signaturen als transparente PNG-Daten

Eine handschriftliche Signatur wird aus den Zeichenpunkten als transparentes Bild erzeugt. Dadurch kann sie:

- im Editor frei positioniert werden
- skaliert werden
- lokal gespeichert werden
- beim Export als Bild eingebettet werden

Für ein produktives System müssten zusätzlich Schutz, Löschung, Zugriff und mögliche Missbrauchsrisiken ausführlicher behandelt werden.

## Bewusste Portfolio-Trennung

Das vollständige Flutter-Projekt bleibt privat. Das öffentliche Repository zeigt:

- sichtbaren Funktionsumfang
- Architektur
- technische Entscheidungen
- Herausforderungen und Grenzen
- einen generalisierten Codeauszug

Dadurch bleibt die Arbeit nachvollziehbar, ohne die vollständige Editor- und Exportimplementierung zu veröffentlichen.
