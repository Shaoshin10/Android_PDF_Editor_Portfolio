# Datenschutz und Sicherheit

## Lokaler Datenfluss

Der Prototyp besitzt keinen eigenen Backend-Server. PDFs und Signaturen werden im Kernworkflow lokal verarbeitet.

```mermaid
flowchart LR
    USER[Benutzer] --> PICKER[System-Dateiauswahl]
    PICKER --> APP[App-interner Dokumentbereich]
    APP --> EDIT[Lokale Bearbeitung]
    EDIT --> EXPORT[Lokale Ausgabedatei]

    APP -. kein automatischer Upload .-> CLOUD[Cloud-Dienst]
```

## Positive Eigenschaften

- keine eigene Benutzerkontenverwaltung
- keine automatische Übertragung der Dokumente an einen eigenen Server
- Kernfunktionen offline nutzbar
- lokale Signaturablage
- expliziter Export durch den Benutzer

## Abgrenzung

„Lokal verarbeitet“ bedeutet nicht automatisch „vollständig sicher“. Für eine produktive Veröffentlichung müssten unter anderem geprüft werden:

- Android-Berechtigungen
- tatsächliche Zugriffsrechte der gewählten Verzeichnisse
- Backup-Verhalten des Betriebssystems
- Gerätesperre und Verschlüsselung
- temporäre Dateien und Vorschaubilder
- sichere Löschung
- Fehler- und Diagnoseprotokolle
- Schutz gespeicherter Signaturen
- Verhalten externer PDF-Bibliotheken
- Datenschutzinformationen im App-Store

## Signaturen

Eine gespeicherte Unterschrift ist besonders schützenswert. Für eine spätere Produktversion wären mindestens sinnvoll:

- deutlich sichtbare Einwilligung vor dem Speichern
- leicht erreichbare Löschfunktion
- keine automatische Cloud-Synchronisation durch die App
- möglichst app-interner, nicht allgemein sichtbarer Speicher
- optionaler zusätzlicher Schutz sensibler Daten
- klare Erklärung, wofür die Signatur genutzt wird

## Externe Pakete

Das private Projekt verwendet Bibliotheken für PDF-Darstellung, PDF-Erzeugung, Bildverarbeitung, Dateiauswahl und lokale Verzeichnisse.

Vor einer Veröffentlichung müssen:

- konkrete Versionen geprüft
- Lizenztexte übernommen
- Sicherheitsmeldungen beobachtet
- nicht mehr benötigte Abhängigkeiten entfernt
- Plattformberechtigungen kontrolliert werden

## Portfolio-Repository

Dieses öffentliche Repository enthält keine:

- echten Dokumente
- echten Signaturdateien
- Zugangsdaten
- Android-Schlüssel
- Build-Artefakte
- Produktionskonfiguration
- vollständige Dateiverarbeitungslogik
