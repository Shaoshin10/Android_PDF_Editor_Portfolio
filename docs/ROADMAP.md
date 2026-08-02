# Roadmap

## Funktionsausbau

- Rückgängig- und Wiederholen-Funktion
- Seiten drehen
- Seiten löschen
- Seiten duplizieren
- Seiten neu sortieren
- direkte Werkzeuge für Markierung, Durchstreichung und Kommentar
- Dateiumbenennung
- Dokumentensuche
- Vorschaubilder
- Tablet- und Querformatoptimierung
- Barrierefreiheitsprüfung

## Dokumentformat und Wiederbearbeitung

Ein zentrales nächstes Architekturthema ist ein eigenes Projektformat:

```text
Original-PDF
+ JSON- oder Datenbankbeschreibung der Editorobjekte
+ gespeicherte Ressourcen wie Signaturen
= später vollständig wiederbearbeitbares Projekt
```

Der PDF-Export wäre dann nur eine Ausgabeform und nicht mehr der einzige gespeicherte Zustand.

## PDF-Qualität

- ursprüngliche Textschicht erhalten
- Vektorinhalte möglichst bewahren
- Annotationen standardkonform erzeugen
- größere Dokumente speicher- und laufzeitbewusst verarbeiten
- Qualität und Dateigröße konfigurierbar machen

## Android-Speicher

- Storage Access Framework konsequent verwenden
- Verzeichniszugriffe abstrahieren
- Berechtigungsfehler verständlich behandeln
- unterschiedliche Android-Versionen testen
- app-interne und frei gewählte Ziele klar unterscheiden

## Architektur und Wartbarkeit

- Zustandsverwaltung weiter aus der UI lösen
- Storage-, Rendering- und Exportdienste über Schnittstellen kapseln
- alte oder doppelte Abhängigkeiten entfernen
- konsistente Fehlerobjekte und Benutzerhinweise
- kleinere Widgets und testbare Funktionen
- Abhängigkeitsversionen aktualisieren und prüfen

## Qualitätssicherung

- echte Widget-Tests statt Standard-Counter-Test
- Unit-Tests für Transformationen
- Integrationstests für Import und Export
- GitHub Actions im privaten Entwicklungs-Repository
- statische Analyse ohne Warnungen
- reproduzierbare Android-Builds
