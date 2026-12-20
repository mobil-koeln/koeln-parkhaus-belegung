# Parkhaus-Belegung · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-20.%20Dezember%202026%2C%2013%3A41%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 20. Dezember 2026, 13:41 Uhr"> <img src="https://img.shields.io/badge/Innenstadt%20belegt-56%20%25-333333?style=for-the-badge&labelColor=111111" alt="Innenstadt belegt: 56 %"> <img src="https://img.shields.io/badge/Freie%20Pl%C3%A4tze-2.768-333333?style=for-the-badge&labelColor=111111" alt="Freie Plätze: 2.768"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/2dc8b19e6901140f2b6f742c2a2339bf073c5f35/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Auslastung der Innenstadt-Parkhäuser, freie Plätze, Zahl der vollen Parkhäuser und Zahl der Parkhäuser mit brauchbarer Meldung">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Auslastung Innenstadt | 56 % |
| Freie Plätze Innenstadt | 2.768 von 6.268 |
| Volle Parkhäuser Innenstadt (unter 5 % frei) | 5 von 17 |
| Parkhäuser und Parkplätze im Feed | 41 |
| … davon mit brauchbarer Meldung | 20 |
| … davon geschlossen | 9 |
| … davon veraltete Meldung | 2 |
| … davon melden leer (mindestens 98 % frei) | 3 |
| … davon ohne Daten | 1 |
| … davon Zähler hängt seit mindestens 24 Stunden | 6 |
| Abrufe seit Beginn (17. Dezember 2026) | 402 |
<!-- /generated:kennzahlen -->

</details>

## Wo ist noch Platz?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/2dc8b19e6901140f2b6f742c2a2339bf073c5f35/docs/images/karte.svg" width="800"
       alt="Karte der Kölner Innenstadt mit nummerierten Parkhäusern, eingefärbt von Dunkelgrau (leer) bis Rot (voll), daneben freie Plätze und Auslastung je Parkhaus">
</p>

<details>
<summary>Alle Parkhäuser und Parkplätze als Tabelle, auch Arena, Deutz und Stadion</summary>

<!-- generated:parkhaeuser -->
| Parkhaus | Stadtteil | frei | Plätze | belegt | Tendenz | Hinweis |
| :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| Am Dom | Altstadt/Nord | 0 | 220 | 100 % | gleich | **voll** |
| An Farina | Altstadt/Nord | 0 | 160 | 100 % | gleich | **voll** |
| LANXESS arena P1 | Deutz | 0 | 1.700 | 100 % | gleich | **voll** |
| Philharmonie | Altstadt/Nord | 0 | 279 | 100 % | gleich | **voll** |
| REWE | Altstadt/Nord | 1 | 213 | 100 % | gleich | **voll** |
| Maritim | Altstadt/Nord | 17 | 600 | 97 % | gleich | **voll** |
| Rudolfplatz | Neustadt/Süd | 65 | 405 | 84 % | voller |  |
| LANXESS arena P2 | Deutz | 31 | 140 | 78 % | gleich |  |
| Bazaar de Cologne | Altstadt/Nord | 82 | 254 | 68 % | voller |  |
| Am Neumarkt | Altstadt/Süd | 81 | 200 | 60 % | voller |  |
| Groß Sankt Martin | Altstadt/Nord | 36 | 76 | 53 % | gleich |  |
| Brückenstraße | Altstadt/Nord | 347 | 720 | 52 % | gleich |  |
| Am Friesenplatz (Alte Wallgasse) | Altstadt/Nord | 130 | 260 | 50 % | gleich |  |
| Quincy | Altstadt/Nord | 265 | 526 | 50 % | gleich |  |
| Köln Arcaden | Kalk | 1.148 | 1.810 | 37 % | gleich |  |
| Maastrichter Straße | Neustadt/Nord | 454 | 680 | 33 % | gleich |  |
| Lungengasse | Altstadt/Süd | 179 | 250 | 28 % | gleich |  |
| Kaiser-Wilhelm-Ring | Neustadt/Nord | 402 | 550 | 27 % | gleich |  |
| Wolfsstraße | Altstadt/Nord | 365 | 465 | 22 % | voller |  |
| Theater | Altstadt/Nord | 344 | 410 | 16 % | gleich |  |
| Altstadt-Nord/Hbf | Altstadt/Nord | – | 550 | – | – | Meldung veraltet |
| Am Gürzenich | Altstadt/Nord | – | 300 | – | – | Zähler hängt |
| Galeria Karstadt Kaufhof | Altstadt/Nord | – | 1.260 | – | – | geschlossen |
| Hauptbahnhof | Altstadt/Nord | – | – | – | – | keine Daten |
| Heumarkt | Altstadt/Nord | – | 391 | – | – | meldet leer |
| Im Klapperhof | Altstadt/Nord | – | 470 | – | – | meldet leer |
| Karstadt | Altstadt/Nord | – | 442 | – | – | geschlossen |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/2dc8b19e6901140f2b6f742c2a2339bf073c5f35/docs/images/stunden.svg" width="800"
       alt="Zwei Balkendiagramme auf einer gemeinsamen Stundenachse: Auslastung und Zahl der vollen Parkhäuser je Stunde heute, mit dem Durchschnitt der Vortage als helle Marke">
</p>

<details>
<summary>Tabelle: Auslastung und volle Parkhäuser je Stunde</summary>

<!-- generated:stunden -->
| Stunde | belegt heute | belegt Vortage (3) | volle Parkhäuser heute | volle Parkhäuser Vortage |
| :--- | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 58 % | 41 % | 1,0 | 0,0 |
| 01–02 Uhr | 52 % | 39 % | 1,0 | 0,0 |
| 02–03 Uhr | 48 % | 37 % | 1,0 | 0,0 |
| 03–04 Uhr | 44 % | 35 % | 1,0 | 0,0 |
| 04–05 Uhr | 41 % | 33 % | 1,0 | 0,0 |
| 05–06 Uhr | 38 % | 33 % | 0,8 | 0,0 |
| 06–07 Uhr | 33 % | 32 % | 0,0 | 0,0 |
| 07–08 Uhr | 33 % | 29 % | 0,0 | 0,0 |
| 08–09 Uhr | 34 % | 32 % | 0,0 | 0,0 |
| 09–10 Uhr | 35 % | 36 % | 0,0 | 0,0 |
| 10–11 Uhr | 39 % | 42 % | 0,5 | 0,4 |
| 11–12 Uhr | 44 % | 53 % | 2,7 | 2,7 |
| 12–13 Uhr | 49 % | 59 % | 3,0 | 4,2 |
| 13–14 Uhr | 54 % | 63 % | 3,6 | 5,2 |
| 14–15 Uhr | – | 64 % | – | 6,0 |
| 15–16 Uhr | – | 66 % | – | 6,9 |
| 16–17 Uhr | – | 70 % | – | 7,4 |
| 17–18 Uhr | – | 73 % | – | 7,7 |
| 18–19 Uhr | – | 74 % | – | 8,4 |
| 19–20 Uhr | – | 74 % | – | 8,3 |
| 20–21 Uhr | – | 76 % | – | 4,3 |
| 21–22 Uhr | – | 70 % | – | 2,2 |
| 22–23 Uhr | – | 61 % | – | 1,2 |
| 23–24 Uhr | – | 50 % | – | 0,4 |
<!-- /generated:stunden -->

</details>

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/2dc8b19e6901140f2b6f742c2a2339bf073c5f35/docs/images/woche.svg" width="800"
       alt="Heatmap der durchschnittlichen Auslastung je Wochentag und Stunde für die Innenstadt">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/2dc8b19e6901140f2b6f742c2a2339bf073c5f35/docs/images/woche-je-parkhaus.svg" width="800"
       alt="Kleine Heatmaps der durchschnittlichen Auslastung je Wochentag und Stunde, eine je Parkhaus">
</p>

### Ab wann ist welches Parkhaus voll?

Voll heißt: weniger als 5 % der Plätze sind frei. „3 von 4, ab 13:20“ heißt: an drei von vier gemessenen
Tagen voll, im Median zum ersten Mal um 13:20 Uhr. Gezählt wird ab 6 Uhr.

<!-- generated:vollab -->
| Parkhaus | heute voll ab | Mo–Fr voll | Samstag voll | Sonntag voll |
| :--- | ---: | ---: | ---: | ---: |
| Am Dom | 10:41 | 1 von 1, ab 10:41 | 1 von 1, ab 10:21 | – |
| Philharmonie | 10:51 | 1 von 1, ab 13:11 | 1 von 1, ab 11:51 | – |
| An Farina | 11:21 | 1 von 1, ab 11:31 | 1 von 1, ab 11:11 | – |
| REWE | 13:31 | 1 von 1, ab 17:31 | 1 von 1, ab 13:31 | – |
| Maritim | 13:41 | 1 von 1, ab 20:31 | 1 von 1, ab 14:31 | – |
| Am Friesenplatz (Alte Wallgasse) | – | 1 von 1, ab 18:31 | 1 von 1, ab 15:51 | – |
| Am Neumarkt | – | 1 von 1, ab 15:51 | 1 von 1, ab 12:41 | – |
| Bazaar de Cologne | – | 1 von 1, ab 11:01 | 1 von 1, ab 11:31 | – |
| Kaiser-Wilhelm-Ring | – | 1 von 1, ab 19:51 | 1 von 1, ab 18:11 | – |
| Theater | – | 1 von 1, ab 11:31 | 1 von 1, ab 13:51 | – |
| LANXESS arena P1 | 13:11 | 1 von 1, ab 18:11 | 0 von 1 | – |
| Köln Arcaden | – | 0 von 1 | 1 von 1, ab 13:51 | – |
| Lungengasse | – | 0 von 1 | 1 von 1, ab 13:41 | – |
| Quincy | – | 0 von 1 | 1 von 1, ab 12:31 | – |
<!-- /generated:vollab -->

## Was machen Ereignisse aus?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/2dc8b19e6901140f2b6f742c2a2339bf073c5f35/docs/images/ereignis.svg" width="800"
       alt="Liniendiagramm: Auslastung je Stunde an Tagen mit einem Ereignis wie dem Weihnachtsmarkt gegen gleiche Wochentage ohne dieses Ereignis">
</p>

Die Termine kommen aus dem Verkehrskalender der Stadt. Verglichen wird die höchste Auslastung eines Tages
mit den gleichen Wochentagen ohne das Ereignis. Bei Arena und Messe zählen die Parkhäuser in Deutz, beim
Stadion dessen Parkplätze, sonst die Innenstadt.

<!-- generated:ereignisse -->
| Ereignis | Tage | Ø Tagesspitze | Vergleichstage | Ø Tagesspitze ohne | Unterschied |
| :--- | ---: | ---: | ---: | ---: | ---: |
| LANXESS arena | 2 | 92 % | 0 | – | – |
| RheinEnergieSTADION | 0 | – | 0 | – | – |
| Laufveranstaltung | 0 | – | 0 | – | – |
| Event | 0 | – | 0 | – | – |
| Weihnachtsmarkt | 2 | 78 % | 0 | – | – |
<!-- /generated:ereignisse -->

<details>
<summary>Laufende und nächste Termine</summary>

<!-- generated:termine -->
| Wann | Art | Eintrag im Verkehrskalender |
| :--- | :--- | :--- |
| 26.11. bis 23.12. | Weihnachtsmarkt | Verkehrseinschränkungen in der Adventszeit |
| So 20.12., 12:30–14:00 Uhr | LANXESS arena | LANXESS Arena (Deutz) |
| Di 22.12., 16:00–18:00 Uhr | RheinEnergieSTADION | Loss mer Weihnachtsleeder singe |
| Mi 23.12., 16:00–18:00 Uhr | RheinEnergieSTADION | RheinEnergieSTADION - Loss mer Weihnachtsleeder singe |
| 31.12. bis 1.1. | Event | Silvester auf den Rheinbrücken und in der Innenstadt |
| 9.7. bis 10.7. | Laufveranstaltung | Altstadtlauf |
<!-- /generated:termine -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/2dc8b19e6901140f2b6f742c2a2339bf073c5f35/docs/images/verlauf.svg" width="800"
       alt="Balkendiagramm: höchste Auslastung der Innenstadt-Parkhäuser je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Ø belegt | Spitze | vollste Stunde | volle Parkhäuser (max.) | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 20.12. | 43 % | 58 % | 0–1 Uhr | 5 | 86 |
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
