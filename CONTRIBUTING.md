# Mitmachen

Danke für dein Interesse! Fehler, Ideen und Pull Requests sind willkommen.

## Einrichten

Voraussetzung ist [uv](https://docs.astral.sh/uv/).

```sh
make setup     # Abhängigkeiten installieren
make test      # Tests
make report    # Grafiken und README aus den vorhandenen Daten erzeugen
```

## Fehler und Ideen

* Schau zuerst, ob es schon ein [Issue](https://github.com/mobil-koeln/koeln-parkhaus-belegung/issues) gibt.
* Falsche Zahlen: Nenne Parkhaus, Datum und Uhrzeit und was du erwartet hast. Manche Zähler hängen,
  siehe [Methodik](docs/methodik.md#welche-meldungen-zählen).

## Pull Requests

1. Branch von `main` anlegen: `git checkout -b feat/mein-thema`
2. Tests ergänzen; `make test` muss durchlaufen.
3. **Keine erzeugten Dateien committen:** `data/` und die Blöcke zwischen `<!-- generated:… -->` in der README schreibt
   die Pipeline alle zehn Minuten. Änderungen daran führen zu Konflikten. Text außerhalb der Blöcke darfst du ändern.
4. Ändert sich die Berechnung, passe [docs/methodik.md](docs/methodik.md) an, bei neuen Spalten
   [docs/daten.md](docs/daten.md).
5. Trage sichtbare Änderungen in [CHANGELOG.md](CHANGELOG.md) unter `[Unreleased]` ein.

## Commits

Wir nutzen [Conventional Commits](https://www.conventionalcommits.org): `feat:`, `fix:`, `docs:`, `chore:`.
`data:` und `images:` sind für die Pipeline reserviert.
