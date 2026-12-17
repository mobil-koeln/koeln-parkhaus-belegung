# Copilot Instructions

Offenes Datenprodukt: Python liest alle zehn Minuten die Kölner Parkhausbelegung, hängt sie an CSV-Dateien an und
erzeugt SVG-Grafiken und README-Blöcke.

## Stack

Python 3.13, uv, pandas, shapely, requests, pytest. matplotlib nur für `docs/social.png`.

## Aufbau

`feed.py` (abrufen, bewerten) → `collect.py` (speichern) → `stats.py` (rechnen) → `charts.py` + `report.py` (ausgeben).
`store.py` kennt die Dateiformate, `config.py` alle Schwellenwerte.

## Regeln

- `data/`, `docs/images/` und die `generated:`-Blöcke der README sind erzeugt. Nie von Hand ändern.
- Texte, Docstrings und Kommentare auf Deutsch. Zahlen mit `charts.de()` und `charts.pct()` formatieren.
- Gespeicherte Zeiten sind UTC, Tage und Stunden in Auswertungen Europe/Berlin.
- Nur Zeilen mit `gut` zählen in Statistiken. Rohdaten nie filtern oder korrigieren.
- Die Gesamtzahlen gelten für Kennungen mit `PH` (Innenstadt).
- `parking.php` von stadt-koeln.de nicht verwenden: seit März 2024 eingefroren.
- Grafiken und Bericht müssen auch ganz ohne Daten funktionieren.

Tests: `make test`
