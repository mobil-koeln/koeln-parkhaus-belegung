# Datenablage

Alle Daten liegen als CSV in [`data/`](../data). Zeitstempel sind **UTC** im Format
`2026-12-17T19:18Z` (minutengenau). Koordinaten sind WGS 84 mit fünf Nachkommastellen (etwa 1 m).

## Warum CSV?

Der laufende Monat wird nur um Zeilen ergänzt. Git speichert dann nur die neuen Zeilen, und jede
Änderung bleibt im Diff lesbar. Abgeschlossene Monate werden zu `YYYY-MM.csv.gz` komprimiert, sie ändern
sich nicht mehr. pandas, DuckDB und R lesen beide Formate direkt:

```sql
-- DuckDB: Ø Auslastung je Parkhaus an Samstagen um 15 Uhr
SELECT p.name, round(100 * avg(1 - b.free / b.total)) AS belegt_prozent
FROM read_csv('data/belegung/*.csv*') b
JOIN read_csv('data/current/parkhaeuser.csv') p USING (id)
WHERE b.status = 'ok'
  AND dayofweek(b.ts::TIMESTAMPTZ AT TIME ZONE 'Europe/Berlin') = 6
  AND hour(b.ts::TIMESTAMPTZ AT TIME ZONE 'Europe/Berlin') = 15
GROUP BY p.name ORDER BY belegt_prozent DESC;
```

`status = 'ok'` schließt hängende Zähler noch nicht aus, siehe [Methodik](methodik.md#hängende-zähler).

## Dateien

### `data/belegung/YYYY-MM.csv` – Messwerte

Eine Zeile je Parkhaus und Abruf. Monat = Monat des Abrufs in Berliner Zeit.

| Spalte | Bedeutung |
|---|---|
| `ts` | Zeitpunkt des Abrufs |
| `id` | Kennung des Parkhauses: `PH…` Innenstadt, `D_…` Deutz und Kalk, `W_…` Stadion |
| `free` | freie Plätze laut Feed |
| `total` | Plätze insgesamt laut Feed |
| `trend` | Tendenz der Belegung laut Feed: `increasing`, `decreasing`, `stable` oder leer |
| `status` | Bewertung der Meldung, siehe unten |
| `feed_ts` | wann das Parkhaus laut Feed zuletzt gemeldet hat |

| `status` | Bedeutung |
|---|---|
| `ok` | brauchbar |
| `closed` | Parkhaus ist laut Feed geschlossen |
| `stale` | Meldung war beim Abruf älter als 60 Minuten |
| `empty` | offen, aber angeblich mindestens 98 % der Plätze frei |
| `no_data` | Platzzahl fehlt oder ist negativ |

### `data/snapshots/YYYY-MM.csv` – Abrufe

| Spalte | Bedeutung |
|---|---|
| `ts` | Zeitpunkt des Abrufs |
| `published` | Veröffentlichungszeitpunkt laut Feed |
| `sites` | Parkhäuser im Feed |
| `ok`, `closed`, `stale`, `empty`, `no_data` | Parkhäuser je Status |
| `total`, `free` | Plätze und freie Plätze aller Parkhäuser mit Status `ok`, auch Deutz und Stadion |

### `data/current/parkhaeuser.csv` – Stammdaten und letzte Meldung

Eine Zeile je Parkhaus: `id`, `name`, `lat`, `lng`, `stadtteil` (Nummer), `total`, `free`, `trend`, `status`, `feed_ts`,
`opening` (Öffnungszeit laut Feed), `first_seen` und `last_seen` (erster und letzter Abruf mit diesem Parkhaus).

### `data/events/ereignisse.csv` – Ereignisse

Einträge des städtischen Verkehrskalenders mit `typ`, `name`, `start` und `end`:

| `typ` | Ereignis | | `typ` | Ereignis |
|---|---|---|---|---|
| 8 | LANXESS arena | | 12 | Laufveranstaltung |
| 9 | RheinEnergieSTADION | | 13 | Karneval |
| 10 | Messe | | 14 | Event |
| 11 | RheinEnergieSTADION: Fußball | | 15 | Weihnachtsmarkt |

Begonnene Ereignisse bleiben dauerhaft gespeichert. Künftige werden bei jeder Aktualisierung neu übernommen.

### `data/geo/stadtteile.geojson` – Stadtteile

Die 86 Kölner Stadtteile, leicht vereinfacht (etwa 3 m Toleranz). Quelle: Geoportal der Stadt Köln, Dienst
*Basiskarten/kgg*, Ebene 3 *Stadtteil*. Neu laden mit `make geo`.

### `data/state/meta.json`

`last_run` (letzter Abruf) und `last_events_hour` (letzte Aktualisierung des Verkehrskalenders).
