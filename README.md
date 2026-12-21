# Parkhaus-Belegung · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-21.%20Dezember%202026%2C%2016%3A11%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 21. Dezember 2026, 16:11 Uhr"> <img src="https://img.shields.io/badge/Innenstadt%20belegt-80%20%25-333333?style=for-the-badge&labelColor=111111" alt="Innenstadt belegt: 80 %"> <img src="https://img.shields.io/badge/Freie%20Pl%C3%A4tze-1.322-333333?style=for-the-badge&labelColor=111111" alt="Freie Plätze: 1.322"></p>
<!-- /generated:lastrun -->

Ein offenes Datenprodukt zu den **Parkhäusern in Köln**. Das Parkleitsystem zeigt, wie viele Plätze *jetzt*
frei sind. Danach ist der Wert weg. Diese Pipeline schreibt ihn alle zehn Minuten mit und erzeugt diese
Seite neu.

* **Wo noch Platz ist:** freie Plätze und Auslastung je Parkhaus, als Karte und Tabelle.
* **Wann es voll wird:** Auslastung je Stunde, Wochentag und Parkhaus.
* **Was Ereignisse ausmachen:** Weihnachtsmarkt, Karneval, Messe und Arena gegen normale Tage.
* **Offene Historie:** alle Messwerte als CSV in [`data/`](data), frei weiterverwendbar.

<p align="center"><a href="https://to.messeb.com/contact"><img src="https://img.shields.io/badge/-messingfeld-0A66C2?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0yMC40NDcgMjAuNDUyaC0zLjU1NHYtNS41NjljMC0xLjMyOC0uMDI3LTMuMDM3LTEuODUyLTMuMDM3LTEuODUzIDAtMi4xMzYgMS40NDUtMi4xMzYgMi45Mzl2NS42NjdIOS4zNTFWOWgzLjQxNHYxLjU2MWguMDQ2Yy40NzctLjkgMS42MzctMS44NSAzLjM3LTEuODUgMy42MDEgMCA0LjI2NyAyLjM3IDQuMjY3IDUuNDU1djYuMjg2ek01LjMzNyA3LjQzM2EyLjA2MiAyLjA2MiAwIDEgMSAwLTQuMTI1IDIuMDYyIDIuMDYyIDAgMCAxIDAgNC4xMjV6TTcuMTE5IDIwLjQ1MkgzLjU1NVY5aDMuNTY0djExLjQ1MnpNMjIuMjI1IDBIMS43NzFDLjc5MiAwIDAgLjc3NCAwIDEuNzI5djIwLjU0MkMwIDIzLjIyNy43OTIgMjQgMS43NzEgMjRoMjAuNDUxQzIzLjIgMjQgMjQgMjMuMjI3IDI0IDIyLjI3MVYxLjcyOUMyNCAuNzc0IDIzLjIgMCAyMi4yMjIgMGguMDAzeiIvPjwvc3ZnPg==" alt="LinkedIn: messingfeld"></a></p>

## Auf einen Blick

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/0ecab54308bfbfa405c7e20ce998531d1f4d35af/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Auslastung der Innenstadt-Parkhäuser, freie Plätze, Zahl der vollen Parkhäuser und Zahl der Parkhäuser mit brauchbarer Meldung">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Auslastung Innenstadt | 80 % |
| Freie Plätze Innenstadt | 1.322 von 6.614 |
| Volle Parkhäuser Innenstadt (unter 5 % frei) | 10 von 18 |
| Parkhäuser und Parkplätze im Feed | 41 |
| … davon mit brauchbarer Meldung | 21 |
| … davon geschlossen | 7 |
| … davon veraltete Meldung | 2 |
| … davon melden leer (mindestens 98 % frei) | 4 |
| … davon ohne Daten | 1 |
| … davon Zähler hängt seit mindestens 24 Stunden | 6 |
| Abrufe seit Beginn (17. Dezember 2026) | 564 |
<!-- /generated:kennzahlen -->

</details>

## Wo ist noch Platz?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/0ecab54308bfbfa405c7e20ce998531d1f4d35af/docs/images/karte.svg" width="800"
       alt="Karte der Kölner Innenstadt mit nummerierten Parkhäusern, eingefärbt von Dunkelgrau (leer) bis Rot (voll), daneben freie Plätze und Auslastung je Parkhaus">
</p>

<details>
<summary>Alle Parkhäuser und Parkplätze als Tabelle, auch Arena, Deutz und Stadion</summary>

<!-- generated:parkhaeuser -->
| Parkhaus | Stadtteil | frei | Plätze | belegt | Tendenz | Hinweis |
| :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| Am Dom | Altstadt/Nord | 0 | 220 | 100 % | gleich | **voll** |
| Am Neumarkt | Altstadt/Süd | 0 | 200 | 100 % | gleich | **voll** |
| An Farina | Altstadt/Nord | 0 | 160 | 100 % | gleich | **voll** |
| Philharmonie | Altstadt/Nord | 0 | 279 | 100 % | gleich | **voll** |
| REWE | Altstadt/Nord | 0 | 213 | 100 % | gleich | **voll** |
| Theater | Altstadt/Nord | 0 | 335 | 100 % | gleich | **voll** |
| Quincy | Altstadt/Nord | 1 | 505 | 100 % | gleich | **voll** |
| Am Friesenplatz (Alte Wallgasse) | Altstadt/Nord | 10 | 260 | 96 % | gleich | **voll** |
| Maritim | Altstadt/Nord | 28 | 600 | 95 % | gleich | **voll** |
| Bazaar de Cologne | Altstadt/Nord | 12 | 254 | 95 % | leerer | **voll** |
| Lungengasse | Altstadt/Süd | 13 | 250 | 95 % | gleich |  |
| Wolfsstraße | Altstadt/Nord | 49 | 465 | 89 % | voller |  |
| Rudolfplatz | Neustadt/Süd | 61 | 405 | 85 % | gleich |  |
| Maastrichter Straße | Neustadt/Nord | 139 | 680 | 80 % | gleich |  |
| Köln Arcaden | Kalk | 406 | 1.810 | 78 % | gleich |  |
| Kaiser-Wilhelm-Ring | Neustadt/Nord | 185 | 550 | 66 % | gleich |  |
| Groß Sankt Martin | Altstadt/Nord | 32 | 76 | 58 % | gleich |  |
| LANXESS arena P2 | Deutz | 66 | 140 | 53 % | gleich |  |
| Brückenstraße | Altstadt/Nord | 415 | 720 | 42 % | gleich |  |
| LANXESS arena P1 | Deutz | 1.327 | 1.700 | 22 % | gleich |  |
| Karstadt | Altstadt/Nord | 377 | 442 | 15 % | voller |  |
| Altstadt-Nord/Hbf | Altstadt/Nord | – | 550 | – | – | Meldung veraltet |
| Am Gürzenich | Altstadt/Nord | – | 300 | – | – | Zähler hängt |
| Galeria Karstadt Kaufhof | Altstadt/Nord | – | 1.260 | – | – | meldet leer |
| Hauptbahnhof | Altstadt/Nord | – | – | – | – | keine Daten |
| Heumarkt | Altstadt/Nord | – | 391 | – | – | meldet leer |
| Im Klapperhof | Altstadt/Nord | – | 470 | – | – | meldet leer |
| LANXESS arena P3 | Deutz | – | 550 | – | – | Zähler hängt |
| LANXESS arena P4 | Deutz | – | 309 | – | – | Zähler hängt |
| Mediapark | Neustadt/Nord | – | 430 | – | – | Meldung veraltet |
| Opern Passagen | Altstadt/Nord | – | 497 | – | – | Zähler hängt |
| Ring Karree | Altstadt/Nord | – | 400 | – | – | Zähler hängt |
| Schildergasse | Altstadt/Nord | – | 362 | – | – | Zähler hängt |
| Stadion Nord P1 | Müngersdorf | – | 450 | – | – | geschlossen |
| Stadion Nord P3 | Müngersdorf | – | 1.000 | – | – | geschlossen |
| Stadion Nord P4 | Müngersdorf | – | 400 | – | – | geschlossen |
| Stadion Süd P6 | Junkersdorf | – | 1.000 | – | – | geschlossen |
| Stadion Süd P7 | Junkersdorf | – | 950 | – | – | geschlossen |
| Stadion Süd P8 Ost | Junkersdorf | – | 40 | – | – | geschlossen |
| Stadion Süd P8 West | Junkersdorf | – | 600 | – | – | geschlossen |
| Stadtmitte | Altstadt/Süd | – | 339 | – | – | meldet leer |
<!-- /generated:parkhaeuser -->

</details>

## Wann wird es voll?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/0ecab54308bfbfa405c7e20ce998531d1f4d35af/docs/images/stunden.svg" width="800"
       alt="Zwei Balkendiagramme auf einer gemeinsamen Stundenachse: Auslastung und Zahl der vollen Parkhäuser je Stunde heute, mit dem Durchschnitt der Vortage als helle Marke">
</p>

<details>
<summary>Tabelle: Auslastung und volle Parkhäuser je Stunde</summary>

<!-- generated:stunden -->
| Stunde | belegt heute | belegt Vortage (4) | volle Parkhäuser heute | volle Parkhäuser Vortage |
| :--- | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 32 % | 46 % | 0,0 | 0,3 |
| 01–02 Uhr | 30 % | 44 % | 0,0 | 0,4 |
| 02–03 Uhr | 29 % | 40 % | 0,0 | 0,3 |
| 03–04 Uhr | 29 % | 38 % | 0,0 | 0,3 |
| 04–05 Uhr | 28 % | 36 % | 0,0 | 0,3 |
| 05–06 Uhr | 28 % | 35 % | 0,0 | 0,3 |
| 06–07 Uhr | 30 % | 33 % | 0,0 | 0,0 |
| 07–08 Uhr | 31 % | 30 % | 0,0 | 0,0 |
| 08–09 Uhr | 34 % | 33 % | 0,0 | 0,0 |
| 09–10 Uhr | 42 % | 36 % | 0,0 | 0,0 |
| 10–11 Uhr | 50 % | 41 % | 1,0 | 0,4 |
| 11–12 Uhr | 60 % | 50 % | 5,5 | 2,7 |
| 12–13 Uhr | 66 % | 57 % | 7,7 | 3,8 |
| 13–14 Uhr | 68 % | 61 % | 8,8 | 4,7 |
| 14–15 Uhr | 69 % | 63 % | 7,8 | 5,5 |
| 15–16 Uhr | 68 % | 65 % | 9,3 | 6,3 |
| 16–17 Uhr | 80 % | 69 % | 10,0 | 6,5 |
| 17–18 Uhr | – | 72 % | – | 6,8 |
| 18–19 Uhr | – | 74 % | – | 7,4 |
| 19–20 Uhr | – | 73 % | – | 6,8 |
| 20–21 Uhr | – | 72 % | – | 3,4 |
| 21–22 Uhr | – | 64 % | – | 1,7 |
| 22–23 Uhr | – | 55 % | – | 0,9 |
| 23–24 Uhr | – | 46 % | – | 0,3 |
<!-- /generated:stunden -->

</details>

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/0ecab54308bfbfa405c7e20ce998531d1f4d35af/docs/images/woche.svg" width="800"
       alt="Heatmap der durchschnittlichen Auslastung je Wochentag und Stunde für die Innenstadt">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/0ecab54308bfbfa405c7e20ce998531d1f4d35af/docs/images/woche-je-parkhaus.svg" width="800"
       alt="Kleine Heatmaps der durchschnittlichen Auslastung je Wochentag und Stunde, eine je Parkhaus">
</p>

### Ab wann ist welches Parkhaus voll?

Voll heißt: weniger als 5 % der Plätze sind frei. „3 von 4, ab 13:20“ heißt: an drei von vier gemessenen
Tagen voll, im Median zum ersten Mal um 13:20 Uhr. Gezählt wird ab 6 Uhr.

<!-- generated:vollab -->
| Parkhaus | heute voll ab | Mo–Fr voll | Samstag voll | Sonntag voll |
| :--- | ---: | ---: | ---: | ---: |
| Am Dom | 10:21 | 1 von 1, ab 10:41 | 1 von 1, ab 10:21 | 1 von 1, ab 10:41 |
| An Farina | 10:51 | 1 von 1, ab 11:31 | 1 von 1, ab 11:11 | 1 von 1, ab 11:21 |
| Am Neumarkt | 11:41 | 1 von 1, ab 15:51 | 1 von 1, ab 12:41 | 1 von 1, ab 18:01 |
| Philharmonie | 11:41 | 1 von 1, ab 13:11 | 1 von 1, ab 11:51 | 1 von 1, ab 10:51 |
| REWE | 12:11 | 1 von 1, ab 17:31 | 1 von 1, ab 13:31 | 1 von 1, ab 13:31 |
| Maritim | 16:11 | 1 von 1, ab 20:31 | 1 von 1, ab 14:31 | 1 von 1, ab 13:41 |
| Bazaar de Cologne | 11:01 | 1 von 1, ab 11:01 | 1 von 1, ab 11:31 | 0 von 1 |
| Theater | 11:11 | 1 von 1, ab 11:31 | 1 von 1, ab 13:51 | 0 von 1 |
| Am Friesenplatz (Alte Wallgasse) | 13:31 | 1 von 1, ab 18:31 | 1 von 1, ab 15:51 | 0 von 1 |
| Kaiser-Wilhelm-Ring | – | 1 von 1, ab 19:51 | 1 von 1, ab 18:11 | 0 von 1 |
| LANXESS arena P1 | – | 1 von 1, ab 18:11 | 0 von 1 | 1 von 1, ab 13:11 |
| Quincy | 10:51 | 0 von 1 | 1 von 1, ab 12:31 | – |
| Lungengasse | 13:21 | 0 von 1 | 1 von 1, ab 13:41 | 0 von 1 |
| Köln Arcaden | – | 0 von 1 | 1 von 1, ab 13:51 | 0 von 1 |
<!-- /generated:vollab -->

## Was machen Ereignisse aus?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/0ecab54308bfbfa405c7e20ce998531d1f4d35af/docs/images/ereignis.svg" width="800"
       alt="Liniendiagramm: Auslastung je Stunde an Tagen mit einem Ereignis wie dem Weihnachtsmarkt gegen gleiche Wochentage ohne dieses Ereignis">
</p>

Die Termine kommen aus dem Verkehrskalender der Stadt. Verglichen wird die höchste Auslastung eines Tages
mit den gleichen Wochentagen ohne das Ereignis. Bei Arena und Messe zählen die Parkhäuser in Deutz, beim
Stadion dessen Parkplätze, sonst die Innenstadt.

<!-- generated:ereignisse -->
| Ereignis | Tage | Ø Tagesspitze | Vergleichstage | Ø Tagesspitze ohne | Unterschied |
| :--- | ---: | ---: | ---: | ---: | ---: |
| LANXESS arena | 3 | 83 % | 0 | – | – |
| RheinEnergieSTADION | 0 | – | 0 | – | – |
| Laufveranstaltung | 0 | – | 0 | – | – |
| Event | 0 | – | 0 | – | – |
| Weihnachtsmarkt | 3 | 77 % | 0 | – | – |
<!-- /generated:ereignisse -->

<details>
<summary>Laufende und nächste Termine</summary>

<!-- generated:termine -->
| Wann | Art | Eintrag im Verkehrskalender |
| :--- | :--- | :--- |
| 26.11. bis 23.12. | Weihnachtsmarkt | Verkehrseinschränkungen in der Adventszeit |
| Di 22.12., 16:00–18:00 Uhr | RheinEnergieSTADION | Loss mer Weihnachtsleeder singe |
| Mi 23.12., 16:00–18:00 Uhr | RheinEnergieSTADION | RheinEnergieSTADION - Loss mer Weihnachtsleeder singe |
| 31.12. bis 1.1. | Event | Silvester auf den Rheinbrücken und in der Innenstadt |
| 9.7. bis 10.7. | Laufveranstaltung | Altstadtlauf |
<!-- /generated:termine -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/0ecab54308bfbfa405c7e20ce998531d1f4d35af/docs/images/verlauf.svg" width="800"
       alt="Balkendiagramm: höchste Auslastung der Innenstadt-Parkhäuser je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Ø belegt | Spitze | vollste Stunde | volle Parkhäuser (max.) | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 21.12. | 46 % | 80 % | 16–17 Uhr | 10 | 99 |
| So 20.12. | 50 % | 74 % | 18–19 Uhr | 6 | 149 |
| Sa 19.12. | 53 % | 79 % | 20–21 Uhr | 12 | 146 |
| Fr 18.12. | 52 % | 77 % | 19–20 Uhr | 8 | 147 |
| Do 17.12. | 57 % | 71 % | 20–21 Uhr | 0 | 23 |
<!-- /generated:verlauf -->

## So entstehen die Zahlen

* **Auslastung** ist der Anteil belegter Plätze: 1 − frei ÷ Plätze. Mehrere Parkhäuser zusammen zählen nach Größe.
* Die Gesamtzahlen gelten für die **Innenstadt**. Arena, Deutz und Stadion stehen nur in den Einzelwerten, weil sie
  bei Veranstaltungen sprunghaft voll laufen.
* Nicht jede Meldung stimmt. Aus der Statistik fallen Parkhäuser, die **geschlossen** sind, deren Meldung
  **älter als 60 Minuten** ist, die **mindestens 98 % freie Plätze** melden oder deren Zahl sich **24 Stunden lang nicht ändert**.
  In den Rohdaten bleiben alle Werte erhalten.
* „Ø Vortage“ ist der Durchschnitt der letzten 28 Tage ohne heute.
* Tage und Stunden zählen in **Berliner Zeit**.

> [!NOTE]
> Der bekannte Datensatz [Parkhausbelegung](https://offenedaten-koeln.de/dataset/parkhausbelegung) auf
> offenedaten-koeln.de ist **seit dem 18. März 2024 eingefroren** (Stand der Prüfung: 17. Dezember 2026). Er antwortet
> weiter, liefert aber immer dieselben Zahlen. Dieses Projekt nutzt deshalb den Export über mobilitaetsdaten.nrw.

Mehr dazu in [docs/methodik.md](docs/methodik.md), die Datenablage steht in [docs/daten.md](docs/daten.md).

## Selbst ausführen

Voraussetzung ist [uv](https://docs.astral.sh/uv/).

```sh
make setup     # Abhängigkeiten installieren (uv sync)
make collect   # einen Abruf machen und die Historie fortschreiben
make report    # Statistiken, Grafiken und diese README neu erzeugen
make update    # beides (wie die Pipeline)
make watch     # alle 10 Minuten abrufen, bis Strg+C
make health    # prüfen, ob der Feed aktuelle Werte liefert
make test      # Tests
make geo       # Stadtteil-Grenzen neu vom Geoportal Köln laden
```

## Automatisierung

[`.github/workflows/collect.yml`](.github/workflows/collect.yml) ist alle zehn Minuten geplant: Feed abrufen,
Historie fortschreiben, Grafiken und README neu erzeugen, committen. GitHub startet geplante Läufe oft verspätet
oder gar nicht. Für einen festen Takt muss ein externer Zeitgeber den Workflow über die GitHub-API starten.
Über *Actions → Update Parkhaus data → Run workflow* geht es auch von Hand. Liefert der Feed keine einzige aktuelle
Meldung mehr, schlägt der Lauf fehl.

## Mitmachen

Fehler gefunden oder eine Idee? Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Hilfe steht in [SUPPORT.md](SUPPORT.md),
Änderungen im [CHANGELOG.md](CHANGELOG.md).

## Quellen und Lizenz

* **Belegung:** [Parkplätze Köln](https://www.mobilitaetsdaten.nrw/api/ckan/dataset/parkplaetze-koeln/resource/efe66a57-030d-4c6d-8c81-a8920d1d93fb),
  Parkleitsystem der Stadt Köln über mobilitaetsdaten.nrw,
  [Datenlizenz Deutschland – Zero – Version 2.0](https://www.govdata.de/dl-de/zero-2-0).
* **Ereignisse und Stadtteile:** [Geoportal der Stadt Köln](https://geoportal.stadt-koeln.de/), Dienste
  *verkehr/verkehrskalender* und *Basiskarten/kgg*.
* **Code:** MIT-Lizenz, siehe [LICENSE](LICENSE).

Dieses Projekt ist privat und steht in keiner Verbindung zur Stadt Köln, zu mobilitaetsdaten.nrw oder zu den
Betreibern der Parkhäuser.
