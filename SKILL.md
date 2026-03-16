---
name: book-factory
description: Vollautomatische Fachbuch-Produktion. Nimmt ein Manuskript oder eine Buchidee und produziert ein druckfertiges Fachbuch auf PhD-Niveau mit Quellenrecherche, Fußnoten und KDP-Formatierung. Skill von M PIETROWSKI.
author: M PIETROWSKI
version: 1.0
tags: [book, publishing, research, academic, kdp, fachbuch, phd, manuscript, writing]
---

# Book Factory

**Skill von M PIETROWSKI**

Vollautomatische Fachbuch-Produktion: Vom Manuskript oder einer Idee zum druckfertigen Buch.

## Wann diesen Skill verwenden

- Wenn ein Manuskript auf PhD-Niveau optimiert werden soll
- Wenn aus einer Buchidee ein vollständiges Fachbuch entstehen soll
- Wenn Quellenrecherche, Fußnoten und Formatierung automatisiert werden sollen
- Wenn ein druckfertiges KDP-Buch (Amazon) als Endergebnis gewünscht ist

## Der Workflow

Die Book Factory arbeitet in 5 Phasen:

### Phase 1: INPUT — Manuskript oder Idee

**Option A — Manuskript vorhanden:**
Lies das Manuskript ein (DOCX, MD, TXT, PDF). Konvertiere es zu Markdown. Teile es in Kapitel auf. Analysiere: Wörter, Kapitelstruktur, vorhandene Quellen, Fußnoten.

**Option B — Nur eine Buchidee:**
Der Benutzer gibt ein Thema, eine Zielgruppe und einen Schwerpunkt an. Erstelle daraus:
1. Eine Gliederung mit 8-12 Kapiteln
2. Pro Kapitel: These, Kernargumente, benötigte Quellen
3. Lasse den Benutzer die Gliederung bestätigen
4. Schreibe die Kapitel auf Basis der Gliederung

### Phase 2: KONFIGURATION — Bewertungskriterien

Erstelle eine `eval_criteria.json` mit bewertbaren Assertions. Frage den Benutzer nach seinen spezifischen Anforderungen:

**Standard-Kriterien (immer aktiv):**
1. INHALT-01: Frei von Füllwörtern, Redundanzen, subjektiven Wertungen?
2. INHALT-02: Argumentation schlüssig, Gegenpositionen dargelegt, Konklusion vorhanden?
3. INHALT-03: Relevante Perspektiven eingenommen und verknüpft?
4. INHALT-04: Praxisrelevanz erkennbar, Handlungsempfehlungen vorhanden?
5. VERST-01: Für die Zielgruppe verständlich, Fachbegriffe erklärt?
6. FACH-01: Fachliche Korrektheit, Quellen verifiziert?
7. FORM-01: Fußnoten vollständig, Quellenverzeichnis pro Kapitel?
8. FORM-02: Kapitelstruktur konsistent (Einleitung, Hauptteil, Fazit)?
9. FORM-03: Überschriften-Hierarchie korrekt, Terminologie konsistent?
10. FORM-04: KDP-Druckformat (Blocksatz, Satzlänge, Absatzeinzüge)?

**Benutzerspezifische Kriterien (im Gespräch erfragen):**
- Zitierstil (juristisch, APA, Vancouver, Chicago)?
- Zielgruppe (Akademiker, Praktiker, Laien)?
- Sprache (Fachsprache-Niveau, Übersetzungsbedarf)?
- Besondere Anforderungen (Fallbeispiele, Checklisten, Tabellen)?

### Phase 3: OPTIMIERUNG — Der Loop

Für jedes Kapitel:

1. **Einlesen** — Kapitel vollständig lesen
2. **Recherchieren** — WebSearch für fehlende Quellen, Studien, Leitlinien, Fachbücher
3. **Optimieren** — Text nach den Kriterien überarbeiten:
   - Füllwörter streichen
   - Argumentation schärfen
   - Fachbegriffe erklären (Fußnoten mit Doppelfunktion: Quelle + Erklärung)
   - Gegenpositionen ergänzen
   - Praxisbezug stärken
   - Quellen einarbeiten (Fußnoten im gewählten Zitierstil)
   - Literaturverzeichnis am Kapitelende
4. **Bewerten** — Gegen alle Assertions prüfen
5. **Iterieren** — Bei Score < Maximum: Fehler dokumentieren, erneut optimieren
6. **Abschließen** — Bei Score = Maximum oder nach 5 Iterationen: Kapitel fertig

**Loop-Regeln:**
- Maximal 5 Iterationen pro Kapitel
- Nach 5 Iterationen: Beste Version wählen, Restprobleme dokumentieren
- Terminologie-Entscheidungen kapitelübergreifend festhalten
- Glossar-Kandidaten sammeln
- Checkpoint nach jedem Kapitel speichern (Wiederaufnahme bei Absturz)

### Phase 4: GESAMTWERK — Finale Prüfung

Nach allen Kapiteln:
1. Terminologische Konsistenz über das gesamte Dokument
2. Fußnoten-Format einheitlich
3. Überschriften-Hierarchie gesamtdokument-konsistent
4. Glossar erstellen (alle gesammelten Fachbegriffe)
5. Gesamtfazit / Ergebnis am Buchende
6. Gesamtliteraturverzeichnis (optional, zusätzlich zu den Kapitelverzeichnissen)
7. Alle Markdown-Kapitel zusammenführen

### Phase 5: BUCHSATZ — Book Typesetter

Nutze den `book-typesetter` Skill (muss installiert sein) oder Pandoc + python-docx:
1. Erstelle `book_config.json` mit Metadaten (Titel, Autor, ISBN, Widmung)
2. Führe `book_typesetter.py` aus
3. Ergebnis: Druckfertige DOCX mit:
   - Titelei (Schmutztitel, Haupttitel, Impressum, Widmung, IHV)
   - Echten Word-Fußnoten
   - Kapitelspezifischen Kopfzeilen
   - Seitenzahlen links/rechts
   - Blocksatz, KDP-Maße

## Projektstruktur

Die Book Factory erstellt folgende Ordnerstruktur:

```
book-project/
├── manuscript/          # Original-Input
│   └── kapitel/         # Aufgeteilte Kapitel (Markdown)
├── output/              # Optimierte Kapitel + finale DOCX
├── skills/              # Lokale Skill-Kopien
├── eval/                # eval_criteria.json
├── logs/                # loop_log.md, progress.md, checkpoint.json
├── plugins/             # Recherche-Ergebnisse
├── CLAUDE.md            # Agent-Anweisungen
└── PROJECT.md           # Projektbeschreibung
```

## Abhängigkeiten

- `python-docx` (pip install python-docx)
- `pandoc` (für echte Word-Fußnoten)
- `book-typesetter` Skill (https://github.com/pietmondriaan/book-typesetter)
- WebSearch / WebFetch (für Quellenrecherche)

## Beispiel-Aufruf

**Mit Manuskript:**
> „Hier ist mein Manuskript über Arbeitsrecht für Pflegekräfte. Mache ein Fachbuch daraus."

**Mit Idee:**
> „Schreibe ein Fachbuch über KI-Ethik in der Sozialen Arbeit. Zielgruppe: Sozialpädagogen in der Praxis. Schwerpunkt: Datenschutz und Algorithmic Bias."

## Abschluss-Kriterien

Das Projekt ist abgeschlossen wenn:
- Alle Kapitel den Bewertungs-Score erreicht haben
- Terminologische Konsistenz geprüft ist
- Glossar erstellt ist
- Gesamtdokument zusammengeführt ist
- DOCX über book-typesetter formatiert ist
- Benutzer die finale Version bestätigt hat

## Lizenz

MIT License — Skill von M PIETROWSKI
