# Methodik

## Die Quelle

Die Stadt Köln veröffentlicht die Werte ihres Parkleitsystems auf mehreren Wegen. Geprüft am 17. Dezember 2026:

| Quelle | Zustand |
|---|---|
| `stadt-koeln.de/externe-dienste/open-data/parking.php` | **eingefroren**, ohne Zeitstempel |
| `stadt-koeln.de/externe-dienste/open-data/parking-ts.php` | **eingefroren**, jüngster Zeitstempel 18. März 2024, 09:45 Uhr |
| Geoportal, Dienst `verkehr/verkehrskalender`, Ebene *Parkhaus* | stichprobenartig dieselben alten Werte |
| `mobilitaetsdaten.nrw`, Export *Parkplätze Köln* (DATEX II als JSON) | **aktuell**, wird hier genutzt |

Die ersten beiden gehören zum Datensatz *Parkhausbelegung* auf offenedaten-koeln.de. Sie antworten weiter mit HTTP 200.
Wer nur `parking.php` sammelt, bemerkt den Ausfall nicht. Deshalb speichert dieses Projekt zu jedem Wert den Zeitstempel
des Feeds und prüft nach jedem Lauf, ob überhaupt aktuelle Meldungen dabei waren (`koeln-parkhaus health`).

Der genutzte Export enthält zusätzlich die Gesamtzahl der Plätze und ob ein Parkhaus gerade geöffnet ist. Neue
Werte kamen in der Stichprobe etwa alle zehn Minuten. Häufiger abzurufen bringt nichts.

## Auslastung

`Auslastung = 1 − freie Plätze ÷ Plätze`, beides aus derselben Meldung. Für mehrere Parkhäuser zusammen werden
erst alle freien und alle vorhandenen Plätze addiert. Ein großes Parkhaus zählt also mehr als ein kleines.

Die Gesamtzahlen umfassen nur die Innenstadt (Kennung `PH…`). Die Parkhäuser an Arena und in Deutz (`D_…`) und die
Parkplätze am Stadion (`W_…`) laufen bei Veranstaltungen in kurzer Zeit voll und würden das Muster verzerren.

**Voll** ist ein Parkhaus, wenn weniger als 5 % der Plätze frei sind.

## Welche Meldungen zählen

Jede Meldung bekommt beim Abruf einen Status ([`feed.py`](../src/koeln_parkhaus/feed.py)). Geprüft wird in dieser
Reihenfolge: `no_data`, `closed`, `stale`, `empty`, sonst `ok`. Nur `ok` geht in die Statistik ein.

`empty` ist eine Annahme: Ein offenes Parkhaus, in dem mindestens 98 % der Plätze frei sind, hat vermutlich einen defekten
Zähler. Beim ersten Abruf, einem Donnerstagabend im Advent, meldeten vier geöffnete Parkhäuser alle Plätze frei und eines 440
von 442. Ein wirklich fast leeres Parkhaus fällt damit auch heraus. Die Auslastung wird dadurch vor allem nachts eher über- als
unterschätzt.

### Hängende Zähler

Ändert sich die Zahl freier Plätze eines Parkhauses mindestens 24 Stunden lang nicht, gilt der Zähler als hängend. Die
gesamte Phase fällt aus der Statistik, auch rückwirkend ([`stats.py`](../src/koeln_parkhaus/stats.py), `mark_stuck`).
Solche Werte sind in den Rohdaten mit `ok` gespeichert, weil man es ihnen beim Abruf nicht ansieht. In den ersten
24 Stunden der Aufzeichnung kann die Regel noch nicht greifen.

## Wochenmuster und „voll ab“

* Die Heatmaps zeigen den Mittelwert aller Abrufe je Wochentag und Stunde seit Beginn der Aufzeichnung.
* „Voll ab“ ist die erste volle Meldung eines Tages ab 6 Uhr, über mehrere Tage der Median. Ein Tag zählt nur, wenn das
  Parkhaus ab 6 Uhr in mindestens zwölf verschiedenen Stunden brauchbar gemeldet hat. Der laufende Tag steht in einer eigenen Spalte.

## Ereignisse

Termine kommen stündlich aus dem [Verkehrskalender der Stadt](https://www.stadt-koeln.de/leben-in-koeln/verkehr/verkehrskalender/).
Ein Kalendertag ist ein Ereignistag, wenn das Ereignis an ihm läuft. Endet es bis 4 Uhr früh, zählt der letzte Tag nicht.

Verglichen wird die Tagesspitze (höchstes Stundenmittel) mit den gleichen Wochentagen ohne dieses Ereignis. Dabei gilt:

* Es ist ein Vergleich, kein Beweis. Wetter, Ferien, Baustellen und andere Ereignisse am selben Tag stecken mit drin.
* Bei wenigen Tagen sagt der Unterschied wenig. Die Zahl der Tage steht deshalb immer dabei.
* Der Kalender ist nicht vollständig. Was dort fehlt, zählt als normaler Tag.
* Die Aufzeichnung beginnt mitten im Advent. Samstage ohne Weihnachtsmarkt zum Vergleich gibt es erst ab Ende Dezember.

## Grenzen

* **Nur angeschlossene Parkhäuser:** Parken am Straßenrand und private Garagen fehlen.
* **Zeitauflösung:** Meldungen sind beim Abruf meist einige Minuten alt. Verspätete Läufe hinterlassen Lücken.
* **Dauerparker:** Ob `total` nur Kurzzeitplätze meint, ist nicht dokumentiert und kann je Betreiber verschieden sein.

## Grafiken

Alle Grafiken sind dunkle Karten im Stil von [kvb-rad-analyse](https://github.com/mobil-koeln/kvb-rad-analyse), direkt als
SVG geschrieben ([`charts.py`](../src/koeln_parkhaus/charts.py)). In der Karte werden eng liegende Parkhäuser leicht
auseinandergeschoben, damit jede Nummer lesbar bleibt.

Sie liegen nicht auf `main`, sondern im Branch `images`, als ein einziger Commit, den jeder Lauf ersetzt. Die README
verlinkt diesen Commit per SHA. Solche URLs ändern sich nie, GitHubs CDN kann also keine veraltete Grafik ausliefern, und
`main` wächst nicht mit den SVGs.
