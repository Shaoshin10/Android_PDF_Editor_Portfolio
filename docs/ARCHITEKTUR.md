# Architektur

## Architekturziel

Die Anwendung verbindet lokale Dateiverwaltung, PDF-Darstellung, interaktive Touch-Overlays und PDF-Erzeugung. Diese Aufgaben werden in getrennte Verantwortungsbereiche aufgeteilt, damit Anzeige, Editorzustand und Export nicht vollständig in einer einzelnen UI-Klasse vermischt sind.

## Komponenten

| Bereich | Verantwortung |
|---|---|
| App-Einstieg | Initialisierung und Material-App |
| Hauptseite | lokale Ordner- und Dateiverwaltung |
| PDF-Viewer | Rendering, mehrseitige Darstellung und Navigation |
| Editor-Oberfläche | Werkzeugleiste, Auswahl und Touch-Interaktion |
| Elementmodell | gemeinsame Beschreibung aller Ergänzungen |
| Werkzeugsteuerung | aktives Werkzeug und Interaktionsmodus |
| Signatur-Dialog | Erfassen und Erzeugen eines transparenten Signaturbildes |
| Export-Service | Rendern, Übertragen der Editorobjekte und Erzeugen einer neuen PDF |
| Freihand-Overlay | Zeichnungsinteraktion und Punkterfassung |

## Grober Datenfluss

```mermaid
flowchart LR
    PICKER[System-Dateiauswahl] --> FILES[Lokale Dokumentstruktur]
    FILES --> VIEWER[PDF-Viewer]
    VIEWER --> EDITOR[Editor]

    EDITOR --> CONTROLLER[Werkzeugsteuerung]
    EDITOR --> ELEMENTS[Seitenbezogene Editorobjekte]
    EDITOR --> SIGNATURE[Signaturerfassung]

    CONTROLLER --> ELEMENTS
    SIGNATURE --> ELEMENTS

    VIEWER --> EXPORT[PDF-Export]
    ELEMENTS --> EXPORT
    EXPORT --> LOCAL[Lokale Ausgabedatei]
```

## Seitenbezogener Zustand

Editorobjekte werden nach PDF-Seite gruppiert. Dadurch kann jede Seite unabhängig bearbeitet werden:

```text
Seite 1 → Text, Zeichnung
Seite 2 → Signatur
Seite 3 → keine Ergänzungen
Seite 4 → Kommentar
```

Beim Seitenwechsel bleibt der Zustand der übrigen Seiten erhalten.

## Normalisierte Geometrie

Ein mobiles Gerät zeigt eine PDF-Seite skaliert innerhalb eines verfügbaren Viewports. Absolute Touch-Pixel eignen sich deshalb nicht direkt als dauerhafte Dokumentkoordinaten.

Das Mapping erfolgt konzeptionell in mehreren Schritten:

```text
Touchposition im Widget
- sichtbarer Seitenoffset
= Position innerhalb der gerenderten Seite

Position innerhalb der gerenderten Seite
/ Größe der gerenderten Seite
= normalisierte Position

normalisierte Position
× originale PDF-Seitengröße
= Exportposition
```

Breite und Höhe werden analog behandelt.

## Gemeinsames Elementmodell

Unterschiedliche Editorobjekte besitzen gemeinsame Eigenschaften:

- Identität
- Dokumentseite
- Position und Größe
- Farbe und Deckkraft
- Auswahlzustand
- typabhängige Nutzdaten

Zusätzliche Daten sind beispielsweise:

- Punktlisten bei Freihandzeichnungen
- Text und Formatbereiche bei Textfeldern
- PNG-Daten bei Unterschriften
- Kommentartext und Metadaten bei Notizen

Durch das gemeinsame Modell können Auswahl, Transformation und Export weitgehend einheitlich behandelt werden.

## Persistenz und Export

Der aktuelle Prototyp exportiert ein neues PDF:

1. Originalseite rendern
2. gerenderte Seite in ein neues PDF-Dokument übertragen
3. normalisierte Editorobjekte auf die Ausgabeabmessungen skalieren
4. Ergänzungen zeichnen
5. Kommentarannotationen ergänzen
6. Ergebnis lokal speichern

Diese Vorgehensweise ist für einen funktionsfähigen Prototyp pragmatisch, flacht jedoch die ursprüngliche Dokumentstruktur teilweise ab.

## Zielarchitektur für weitere Entwicklung

```mermaid
flowchart TB
    DOMAIN[Dokument- und Editormodell]
    UI[Flutter UI]
    STORAGE[Storage-Abstraktion]
    RENDER[Rendering-Abstraktion]
    PROJECT[Editierbares Projektformat]
    EXPORT[PDF-Export]

    UI --> DOMAIN
    UI --> STORAGE
    UI --> RENDER
    DOMAIN <--> PROJECT
    DOMAIN --> EXPORT
    STORAGE <--> PROJECT
    RENDER --> EXPORT
```

Geplante Verbesserungen:

- Storage Access Framework hinter einer eigenen Schnittstelle
- editierbares Projektformat zusätzlich zum PDF-Export
- besser testbare Transformations- und Exportfunktionen
- klar getrennte Zustandsverwaltung
- automatisierte Unit- und Integrationstests
