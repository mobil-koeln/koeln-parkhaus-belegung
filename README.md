# Parkhaus-Belegung · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-30.%20Dezember%202026%2C%2022%3A01%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 30. Dezember 2026, 22:01 Uhr"> <img src="https://img.shields.io/badge/Innenstadt%20belegt-40%20%25-333333?style=for-the-badge&labelColor=111111" alt="Innenstadt belegt: 40 %"> <img src="https://img.shields.io/badge/Freie%20Pl%C3%A4tze-3.801-333333?style=for-the-badge&labelColor=111111" alt="Freie Plätze: 3.801"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/f3a4f94ec5623ae33c445fbf3c874898416f050a/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Auslastung der Innenstadt-Parkhäuser, freie Plätze, Zahl der vollen Parkhäuser und Zahl der Parkhäuser mit brauchbarer Meldung">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Auslastung Innenstadt | 40 % |
| Freie Plätze Innenstadt | 3.801 von 6.380 |
| Volle Parkhäuser Innenstadt (unter 5 % frei) | 0 von 17 |
| Parkhäuser und Parkplätze im Feed | 41 |
| … davon mit brauchbarer Meldung | 19 |
| … davon geschlossen | 10 |
| … davon veraltete Meldung | 3 |
| … davon melden leer (mindestens 98 % frei) | 4 |
| … davon ohne Daten | 1 |
| … davon Zähler hängt seit mindestens 24 Stunden | 4 |
| Abrufe seit Beginn (17. Dezember 2026) | 1.916 |
<!-- /generated:kennzahlen -->

</details>

## Wo ist noch Platz?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/f3a4f94ec5623ae33c445fbf3c874898416f050a/docs/images/karte.svg" width="800"
       alt="Karte der Kölner Innenstadt mit nummerierten Parkhäusern, eingefärbt von Dunkelgrau (leer) bis Rot (voll), daneben freie Plätze und Auslastung je Parkhaus">
</p>

<details>
<summary>Alle Parkhäuser und Parkplätze als Tabelle, auch Arena, Deutz und Stadion</summary>

<!-- generated:parkhaeuser -->
| Parkhaus | Stadtteil | frei | Plätze | belegt | Tendenz | Hinweis |
| :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| Ring Karree | Altstadt/Nord | 98 | 450 | 78 % | gleich |  |
| Maastrichter Straße | Neustadt/Nord | 263 | 680 | 61 % | gleich |  |
| Bazaar de Cologne | Altstadt/Nord | 105 | 254 | 59 % | leerer |  |
| Rudolfplatz | Neustadt/Süd | 169 | 405 | 58 % | gleich |  |
| Maritim | Altstadt/Nord | 288 | 600 | 52 % | gleich |  |
| Am Friesenplatz (Alte Wallgasse) | Altstadt/Nord | 137 | 260 | 47 % | gleich |  |
| Am Dom | Altstadt/Nord | 119 | 220 | 46 % | gleich |  |
| Kaiser-Wilhelm-Ring | Neustadt/Nord | 330 | 550 | 40 % | gleich |  |
| LANXESS arena P2 | Deutz | 86 | 140 | 39 % | gleich |  |
| REWE | Altstadt/Nord | 138 | 213 | 35 % | gleich |  |
| Philharmonie | Altstadt/Nord | 188 | 279 | 33 % | leerer |  |
| An Farina | Altstadt/Nord | 108 | 160 | 32 % | gleich |  |
| Heumarkt | Altstadt/Nord | 284 | 411 | 31 % | gleich |  |
| LANXESS arena P1 | Deutz | 1.215 | 1.700 | 29 % | gleich |  |
| Lungengasse | Altstadt/Süd | 191 | 250 | 24 % | gleich |  |
| Am Gürzenich | Altstadt/Nord | 282 | 360 | 22 % | gleich |  |
| Quincy | Altstadt/Nord | 381 | 448 | 15 % | gleich |  |
| Theater | Altstadt/Nord | 320 | 375 | 15 % | gleich |  |
| Wolfsstraße | Altstadt/Nord | 400 | 465 | 14 % | gleich |  |
| Altstadt-Nord/Hbf | Altstadt/Nord | – | 550 | – | – | Meldung veraltet |
| Am Neumarkt | Altstadt/Süd | – | 200 | – | – | meldet leer |
| Brückenstraße | Altstadt/Nord | – | 720 | – | – | Zähler hängt |
| Galeria Karstadt Kaufhof | Altstadt/Nord | – | 1.260 | – | – | geschlossen |
| Groß Sankt Martin | Altstadt/Nord | – | 76 | – | – | Meldung veraltet |
| Hauptbahnhof | Altstadt/Nord | – | – | – | – | keine Daten |
| Im Klapperhof | Altstadt/Nord | – | 470 | – | – | meldet leer |
| Karstadt | Altstadt/Nord | – | 442 | – | – | geschlossen |
| Köln Arcaden | Kalk | – | 1.810 | – | – | meldet leer |
| LANXESS arena P3 | Deutz | – | 550 | – | – | Zähler hängt |
| LANXESS arena P4 | Deutz | – | 309 | – | – | Zähler hängt |
| Mediapark | Neustadt/Nord | – | 430 | – | – | Meldung veraltet |
| Opern Passagen | Altstadt/Nord | – | 501 | – | – | meldet leer |
| Schildergasse | Altstadt/Nord | – | 362 | – | – | Zähler hängt |
| Stadion Nord P1 | Müngersdorf | – | 450 | – | – | geschlossen |
| Stadion Nord P3 | Müngersdorf | – | 1.000 | – | – | geschlossen |
| Stadion Nord P4 | Müngersdorf | – | 400 | – | – | geschlossen |
| Stadion Süd P6 | Junkersdorf | – | 1.000 | – | – | geschlossen |
| Stadion Süd P7 | Junkersdorf | – | 950 | – | – | geschlossen |
| Stadion Süd P8 Ost | Junkersdorf | – | 40 | – | – | geschlossen |
| Stadion Süd P8 West | Junkersdorf | – | 600 | – | – | geschlossen |
| Stadtmitte | Altstadt/Süd | – | 339 | – | – | geschlossen |
<!-- /generated:parkhaeuser -->

</details>

## Wann wird es voll?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/f3a4f94ec5623ae33c445fbf3c874898416f050a/docs/images/stunden.svg" width="800"
       alt="Zwei Balkendiagramme auf einer gemeinsamen Stundenachse: Auslastung und Zahl der vollen Parkhäuser je Stunde heute, mit dem Durchschnitt der Vortage als helle Marke">
</p>

<details>
<summary>Tabelle: Auslastung und volle Parkhäuser je Stunde</summary>

<!-- generated:stunden -->
| Stunde | belegt heute | belegt Vortage (13) | volle Parkhäuser heute | volle Parkhäuser Vortage |
| :--- | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 44 % | 38 % | 0,0 | 0,1 |
| 01–02 Uhr | 41 % | 36 % | 0,0 | 0,1 |
| 02–03 Uhr | 38 % | 34 % | 0,0 | 0,1 |
| 03–04 Uhr | 37 % | 33 % | 0,0 | 0,1 |
| 04–05 Uhr | 37 % | 32 % | 0,0 | 0,1 |
| 05–06 Uhr | 37 % | 32 % | 0,0 | 0,1 |
| 06–07 Uhr | 30 % | 30 % | 0,0 | 0,0 |
| 07–08 Uhr | 27 % | 28 % | 0,0 | 0,0 |
| 08–09 Uhr | 26 % | 30 % | 0,0 | 0,0 |
| 09–10 Uhr | 30 % | 33 % | 0,0 | 0,0 |
| 10–11 Uhr | 34 % | 38 % | 0,0 | 0,3 |
| 11–12 Uhr | 44 % | 45 % | 0,8 | 1,8 |
| 12–13 Uhr | 54 % | 51 % | 2,3 | 3,4 |
| 13–14 Uhr | 61 % | 55 % | 5,0 | 4,6 |
| 14–15 Uhr | 63 % | 57 % | 6,3 | 5,2 |
| 15–16 Uhr | 64 % | 60 % | 6,5 | 5,6 |
| 16–17 Uhr | 62 % | 64 % | 5,3 | 5,8 |
| 17–18 Uhr | 68 % | 64 % | 4,0 | 5,1 |
| 18–19 Uhr | 62 % | 64 % | 0,2 | 4,3 |
| 19–20 Uhr | 56 % | 62 % | 0,0 | 3,2 |
| 20–21 Uhr | 48 % | 58 % | 0,0 | 1,5 |
| 21–22 Uhr | 43 % | 51 % | 0,0 | 0,6 |
| 22–23 Uhr | 40 % | 46 % | 0,0 | 0,4 |
| 23–24 Uhr | – | 40 % | – | 0,2 |
<!-- /generated:stunden -->

</details>

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/f3a4f94ec5623ae33c445fbf3c874898416f050a/docs/images/woche.svg" width="800"
       alt="Heatmap der durchschnittlichen Auslastung je Wochentag und Stunde für die Innenstadt">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/f3a4f94ec5623ae33c445fbf3c874898416f050a/docs/images/woche-je-parkhaus.svg" width="800"
       alt="Kleine Heatmaps der durchschnittlichen Auslastung je Wochentag und Stunde, eine je Parkhaus">
</p>

### Ab wann ist welches Parkhaus voll?

Voll heißt: weniger als 5 % der Plätze sind frei. „3 von 4, ab 13:20“ heißt: an drei von vier gemessenen
Tagen voll, im Median zum ersten Mal um 13:20 Uhr. Gezählt wird ab 6 Uhr.

<!-- generated:vollab -->
| Parkhaus | heute voll ab | Mo–Fr voll | Samstag voll | Sonntag voll |
| :--- | ---: | ---: | ---: | ---: |
| Am Dom | 11:11 | 8 von 8, ab 10:46 | 2 von 2, ab 10:46 | 2 von 2, ab 11:16 |
| Philharmonie | 12:41 | 8 von 8, ab 12:16 | 2 von 2, ab 13:01 | 2 von 2, ab 12:01 |
| An Farina | 12:41 | 6 von 8, ab 11:36 | 2 von 2, ab 11:56 | 2 von 2, ab 12:21 |
| REWE | 16:41 | 6 von 8, ab 13:11 | 1 von 2, ab 13:31 | 2 von 2, ab 14:26 |
| Bazaar de Cologne | 12:21 | 6 von 8, ab 11:31 | 1 von 2, ab 11:31 | 0 von 2 |
| Theater | 13:01 | 6 von 6, ab 11:31 | 1 von 1, ab 13:51 | 0 von 1 |
| Quincy | 14:21 | 5 von 7, ab 12:31 | 1 von 1, ab 12:31 | – |
| Am Neumarkt | 14:31 | 4 von 6, ab 13:21 | 1 von 1, ab 12:41 | 1 von 2, ab 18:01 |
| LANXESS arena P1 | – | 5 von 8, ab 18:41 | 0 von 2 | 1 von 2, ab 13:11 |
| Am Friesenplatz (Alte Wallgasse) | – | 4 von 8, ab 13:56 | 1 von 2, ab 15:51 | 0 von 2 |
| Maritim | – | 3 von 8, ab 16:11 | 1 von 2, ab 14:31 | 1 von 2, ab 13:41 |
| Lungengasse | – | 3 von 8, ab 13:51 | 1 von 2, ab 13:41 | 0 von 2 |
| Köln Arcaden | 16:11 | 2 von 8, ab 17:31 | 1 von 2, ab 13:51 | 0 von 2 |
| Kaiser-Wilhelm-Ring | – | 1 von 8, ab 19:51 | 2 von 2, ab 19:56 | 0 von 2 |
| Ring Karree | – | 1 von 1, ab 13:51 | – | – |
| Heumarkt | 14:31 | – | – | – |
<!-- /generated:vollab -->

## Was machen Ereignisse aus?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/f3a4f94ec5623ae33c445fbf3c874898416f050a/docs/images/ereignis.svg" width="800"
       alt="Liniendiagramm: Auslastung je Stunde an Tagen mit einem Ereignis wie dem Weihnachtsmarkt gegen gleiche Wochentage ohne dieses Ereignis">
</p>

Die Termine kommen aus dem Verkehrskalender der Stadt. Verglichen wird die höchste Auslastung eines Tages
mit den gleichen Wochentagen ohne das Ereignis. Bei Arena und Messe zählen die Parkhäuser in Deutz, beim
Stadion dessen Parkplätze, sonst die Innenstadt.

<!-- generated:ereignisse -->
| Ereignis | Tage | Ø Tagesspitze | Vergleichstage | Ø Tagesspitze ohne | Unterschied |
| :--- | ---: | ---: | ---: | ---: | ---: |
| LANXESS arena | 5 | 86 % | 5 | 39 % | +48 Punkte |
| RheinEnergieSTADION | 0 | – | 0 | – | – |
| Laufveranstaltung | 0 | – | 0 | – | – |
| Event | 0 | – | 0 | – | – |
| Weihnachtsmarkt | 5 | 78 % | 5 | 63 % | +16 Punkte |
<!-- /generated:ereignisse -->

<details>
<summary>Laufende und nächste Termine</summary>

<!-- generated:termine -->
| Wann | Art | Eintrag im Verkehrskalender |
| :--- | :--- | :--- |
| 31.12. bis 1.1. | Event | Silvester auf den Rheinbrücken und in der Innenstadt |
| Do 31.12., 11:00–13:00 Uhr | LANXESS arena | LANXESS arena (Deutz) |
| Sa 2.1., 16:30–18:30 Uhr | LANXESS arena | LANXESS arena (Deutz) |
| So 3.1., 14:00–16:00 Uhr | LANXESS arena | LANXESS arena (Deutz) |
| 9.7. bis 10.7. | Laufveranstaltung | Altstadtlauf |
<!-- /generated:termine -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/f3a4f94ec5623ae33c445fbf3c874898416f050a/docs/images/verlauf.svg" width="800"
       alt="Balkendiagramm: höchste Auslastung der Innenstadt-Parkhäuser je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Ø belegt | Spitze | vollste Stunde | volle Parkhäuser (max.) | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 30.12. | 45 % | 68 % | 17–18 Uhr | 8 | 134 |
| Di 29.12. | 51 % | 84 % | 16–17 Uhr | 11 | 147 |
| Mo 28.12. | 47 % | 80 % | 16–17 Uhr | 8 | 146 |
| So 27.12. | 42 % | 61 % | 18–19 Uhr | 4 | 147 |
| Sa 26.12. | 33 % | 53 % | 18–19 Uhr | 3 | 147 |
| Fr 25.12. | 29 % | 35 % | 0–1 Uhr | 2 | 148 |
| Do 24.12. | 33 % | 38 % | 15–16 Uhr | 2 | 147 |
| Mi 23.12. | 47 % | 66 % | 19–20 Uhr | 7 | 147 |
| Di 22.12. | 53 % | 81 % | 16–17 Uhr | 9 | 142 |
| Mo 21.12. | 50 % | 80 % | 16–17 Uhr | 10 | 146 |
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
