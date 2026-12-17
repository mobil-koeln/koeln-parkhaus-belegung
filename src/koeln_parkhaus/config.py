"""Konstanten und Pfade."""

from __future__ import annotations

import os
from pathlib import Path
from zoneinfo import ZoneInfo

# Nicht parking.php / parking-ts.php von stadt-koeln.de: Diese Endpunkte antworten zwar noch mit HTTP 200,
# liefern aber seit dem 18. März 2024 unveränderte Werte (siehe docs/methodik.md).
FEED_URL = "https://www.mobilitaetsdaten.nrw/api/systemadapter-mobilithek-exporter/parkplaetze-koeln.json"
EVENTS_URL = (
    "https://geoportal.stadt-koeln.de/arcgis/rest/services/verkehr/verkehrskalender/MapServer/0/query"
    "?where=typ+%3E%3D+8+AND+typ+%3C%3D+15&outFields=name,datum_von,datum_bis,typ"
    "&returnGeometry=false&f=json"
)
GEO_URL = (
    "https://geoportal.stadt-koeln.de/arcgis/rest/services/Basiskarten/kgg/MapServer/3/query"
    "?where=objectid+is+not+null&outFields=nummer,name,nr_stadtbezirk,stadtbezirk"
    "&returnGeometry=true&outSR=4326&f=geojson"
)
USER_AGENT = "koeln-parkhaus-belegung (open data research)"

TZ = ZoneInfo("Europe/Berlin")
TS_FORMAT = "%Y-%m-%dT%H:%MZ"  # UTC, minutengenau

# Weniger Parkhäuser im Feed als das: Der Abruf gilt als kaputt und bricht ab.
MIN_SITES = 10
# Meldung eines Parkhauses älter als das: Der Wert zählt nicht mehr.
STALE_MINUTES = 60
# Unveränderte Zahl freier Plätze über diese Dauer: Der Zähler hängt.
STUCK_HOURS = 24
# Unter diesem Anteil freier Plätze gilt ein Parkhaus als voll.
FULL_SHARE = 0.05
# Ab diesem Anteil freier Plätze gilt ein offenes Parkhaus als „meldet leer“ (Zähler vermutlich defekt).
EMPTY_SHARE = 0.98
# Vergleichszeitraum für „Ø Vortage“.
REF_DAYS = 28

# Kennungen der Innenstadt-Parkhäuser. Sie bilden die Gesamtzahlen; Arena und Deutz (D_) sowie Stadion (W_)
# springen bei Veranstaltungen und würden sie verzerren.
CITY_PREFIX = "PH"

# Ereignistypen des städtischen Verkehrskalenders: Name und die Parkhäuser (Präfix der Kennung), die zählen.
EVENT_TYPES = {
    8: ("LANXESS arena", "D_"),
    9: ("RheinEnergieSTADION", "W_"),
    10: ("Messe", "D_"),
    11: ("RheinEnergieSTADION: Fußball", "W_"),
    12: ("Laufveranstaltung", "PH"),
    13: ("Karneval", "PH"),
    14: ("Event", "PH"),
    15: ("Weihnachtsmarkt", "PH"),
}

ROT = "#E2001A"


def root() -> Path:
    return Path(os.environ.get("KOELN_PARKHAUS_ROOT", Path.cwd())).resolve()


def data_dir() -> Path:
    return root() / "data"


def images_dir() -> Path:
    return root() / "docs" / "images"
