#!/usr/bin/env python3
"""
Book Factory — Projektsetup
Skill von M PIETROWSKI

Erstellt die komplette Projektstruktur fuer ein neues Buchprojekt.

Nutzung:
    python setup_project.py --dir ./mein-buch --title "Buchtitel" --author "Autor"
"""

import os
import json
import argparse


def setup_project(project_dir, title, author, year="2026"):
    """Erstellt die Projektstruktur."""

    dirs = [
        'manuscript', 'manuscript/kapitel', 'output',
        'skills', 'eval', 'logs', 'plugins'
    ]
    for d in dirs:
        os.makedirs(os.path.join(project_dir, d), exist_ok=True)

    # CLAUDE.md
    with open(os.path.join(project_dir, 'CLAUDE.md'), 'w', encoding='utf-8') as f:
        f.write(f"""# Book Factory Project — {title}

## Modus: VOLLAUTONOOM
Keine Rueckfragen an den Autor. Agent arbeitet selbststaendig bis zum Abschluss.
Max. 5 Iterationen pro Kapitel, dann beste Version waehlen und weiter.

## Wiederaufnahme nach Absturz
Bei Neustart: `logs/checkpoint.json` lesen und dort fortsetzen.

## Workflow
1. Manuskript aus `manuscript/` einlesen oder Kapitel generieren
2. Pro Kapitel den Optimierungsloop durchlaufen
3. Gegen `eval/eval_criteria.json` pruefen
4. Fehler in `logs/loop_log.md` dokumentieren
5. Fortschritt in `logs/progress.md` aktualisieren
6. Fertige Kapitel in `output/` ablegen
7. Gesamtwerk-Pruefung
8. Book Typesetter ausfuehren
""")

    # eval_criteria.json (Standard)
    criteria = {
        "version": "1.0",
        "pass_threshold": "10/10",
        "max_iterations_per_section": 5,
        "modus": "vollautonoom",
        "assertions": [
            {"id": "INHALT-01", "frage": "Frei von Fuellwoertern, Redundanzen, subjektiven Wertungen?"},
            {"id": "INHALT-02", "frage": "Argumentation schluessig, Gegenpositionen, Konklusion?"},
            {"id": "INHALT-03", "frage": "Relevante Perspektiven eingenommen und verknuepft?"},
            {"id": "INHALT-04", "frage": "Praxisrelevanz erkennbar, Handlungsempfehlungen?"},
            {"id": "VERST-01", "frage": "Fuer die Zielgruppe verstaendlich, Fachbegriffe erklaert?"},
            {"id": "FACH-01", "frage": "Fachliche Korrektheit, Quellen verifiziert?"},
            {"id": "FORM-01", "frage": "Fussnoten vollstaendig, Quellenverzeichnis pro Kapitel?"},
            {"id": "FORM-02", "frage": "Kapitelstruktur konsistent (Einleitung, Hauptteil, Fazit)?"},
            {"id": "FORM-03", "frage": "Ueberschriften-Hierarchie korrekt, Terminologie konsistent?"},
            {"id": "FORM-04", "frage": "KDP-Druckformat konform?"}
        ]
    }
    with open(os.path.join(project_dir, 'eval', 'eval_criteria.json'), 'w', encoding='utf-8') as f:
        json.dump(criteria, f, indent=2, ensure_ascii=False)

    # checkpoint.json
    checkpoint = {
        "version": "1.0",
        "status": "nicht_gestartet",
        "letzte_aktion": None,
        "aktueller_abschnitt": None,
        "abgeschlossene_abschnitte": [],
        "glossar_begriffe": [],
        "terminologie_entscheidungen": {},
        "gesamtfortschritt_prozent": 0
    }
    with open(os.path.join(project_dir, 'logs', 'checkpoint.json'), 'w', encoding='utf-8') as f:
        json.dump(checkpoint, f, indent=2, ensure_ascii=False)

    # progress.md
    with open(os.path.join(project_dir, 'logs', 'progress.md'), 'w', encoding='utf-8') as f:
        f.write("# Fortschritt\n\n| Abschnitt | Score | Status |\n|-----------|-------|--------|\n| (ausstehend) | — | — |\n")

    # loop_log.md
    with open(os.path.join(project_dir, 'logs', 'loop_log.md'), 'w', encoding='utf-8') as f:
        f.write("# Loop Log\n\n(Noch keine Eintraege)\n")

    # book_config.json (fuer Book Typesetter)
    book_config = {
        "title": title,
        "subtitle": "",
        "author": author,
        "year": year,
        "isbn": "[wird ergaenzt]",
        "publisher": "Independently published (Amazon KDP)",
        "disclaimer": "",
        "widmung": [],
        "font": "Georgia",
        "body_size_pt": 11,
        "h1_size_pt": 18,
        "h2_size_pt": 13,
        "h3_size_pt": 11.5,
        "footnote_size_pt": 9,
        "header_size_pt": 7.5,
        "footer_size_pt": 8,
        "lit_size_pt": 9,
        "page_width_inches": 6,
        "page_height_inches": 9,
        "margin_inner_cm": 2.5,
        "margin_outer_cm": 1.5,
        "line_indent_cm": 0.75
    }
    with open(os.path.join(project_dir, 'book_config.json'), 'w', encoding='utf-8') as f:
        json.dump(book_config, f, indent=2, ensure_ascii=False)

    print(f"Projekt erstellt: {project_dir}")
    print(f"  Titel: {title}")
    print(f"  Autor: {author}")
    print(f"\nNaechste Schritte:")
    print(f"  1. Manuskript in manuscript/ ablegen ODER Buchidee beschreiben")
    print(f"  2. eval/eval_criteria.json anpassen (Zielgruppe, Zitierstil)")
    print(f"  3. book_config.json anpassen (Untertitel, Widmung, ISBN)")
    print(f"  4. Book Factory starten")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Book Factory Setup — Skill von M PIETROWSKI')
    parser.add_argument('--dir', required=True, help='Projektverzeichnis')
    parser.add_argument('--title', required=True, help='Buchtitel')
    parser.add_argument('--author', required=True, help='Autor')
    parser.add_argument('--year', default='2026', help='Erscheinungsjahr')
    args = parser.parse_args()
    setup_project(args.dir, args.title, args.author, args.year)
