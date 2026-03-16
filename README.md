# Book Factory

**Skill von M PIETROWSKI**

Vollautomatische Fachbuch-Produktion: Vom Manuskript oder einer Idee zum druckfertigen Buch auf PhD-Niveau.

## Was es tut

```
Manuskript / Buchidee
        │
        ▼
  ┌─────────────┐
  │  Phase 1    │  Input: Manuskript einlesen oder Kapitel aus Idee generieren
  └──────┬──────┘
         ▼
  ┌─────────────┐
  │  Phase 2    │  Bewertungskriterien konfigurieren (Zielgruppe, Zitierstil)
  └──────┬──────┘
         ▼
  ┌─────────────┐
  │  Phase 3    │  Loop: Recherche → Optimierung → Bewertung → Iteration
  │  (autonom)  │  Max. 5 Iterationen pro Kapitel
  └──────┬──────┘
         ▼
  ┌─────────────┐
  │  Phase 4    │  Gesamtwerk: Konsistenz, Glossar, Fazit
  └──────┬──────┘
         ▼
  ┌─────────────┐
  │  Phase 5    │  Book Typesetter: Druckfertige DOCX
  └──────┬──────┘
         ▼
   Fertiges Buch
```

## Schnellstart

### 1. Projekt erstellen

```bash
python setup_project.py --dir ./mein-buch --title "Mein Fachbuch" --author "Max Mustermann"
```

### 2. Manuskript ablegen oder Idee beschreiben

Entweder Manuskript in `manuscript/` ablegen, oder Claude eine Buchidee geben:

> „Schreibe ein Fachbuch über KI-Ethik in der Sozialen Arbeit."

### 3. Book Factory starten

Claude liest die SKILL.md und arbeitet den 5-Phasen-Workflow autonom ab.

## Features

| Feature | Details |
|---------|---------|
| Manuskript-Optimierung | Füllwörter, Argumentation, Quellen, Struktur |
| Buchidee → Buch | Gliederung, Recherche, Schreiben, Optimieren |
| Quellenrecherche | WebSearch für Studien, Leitlinien, Fachbücher |
| 10-Punkt-Bewertung | Binäre Assertions pro Kapitel |
| Autonomer Loop | Max. 5 Iterationen, dann beste Version |
| Glossar-Erstellung | Automatisch aus Fachbegriffen |
| Echte Word-Fußnoten | Via Pandoc (nicht Endnoten) |
| KDP-Druckformat | 6x9 Zoll, Bundsteg, Kopfzeilen pro Kapitel |
| Crash-Recovery | Checkpoint nach jedem Kapitel |

## Abhängigkeiten

- Claude Code CLI
- python-docx (`pip install python-docx`)
- pandoc
- book-typesetter (https://github.com/pietmondriaan/book-typesetter)

## Lizenz

MIT License — Skill von M PIETROWSKI
