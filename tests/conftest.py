import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

import pytest

from koeln_parkhaus import geo

REPO = Path(__file__).resolve().parents[1]


@pytest.fixture
def project(tmp_path, monkeypatch):
    """Leeres Projektverzeichnis mit Stadtteil-Geometrie und README-Vorlage."""
    (tmp_path / "data" / "geo").mkdir(parents=True)
    shutil.copy(REPO / "data" / "geo" / "stadtteile.geojson", tmp_path / "data" / "geo")
    shutil.copy(REPO / "README.md", tmp_path / "README.md")
    monkeypatch.setenv("KOELN_PARKHAUS_ROOT", str(tmp_path))
    geo.load.cache_clear()
    geo.city_outline.cache_clear()
    yield tmp_path
    geo.load.cache_clear()
    geo.city_outline.cache_clear()


def site(id, free, total=100, is_open=True, updated=None, lat=50.9364, lng=6.9614, name=None, trend="stable"):
    s = {
        "id": id, "type": "carPark", "name": name or f"Haus {id}", "isOpenNow": is_open,
        "openingTimesDescription": ["00:00:00 - 00:00:00"], "numberOfSpaces": total, "availableSpaces": free,
        "occupancyTrend": trend,
        "locationAndDimension": {"coordinatesForDisplay": {"latitude": lat, "longitude": lng}},
    }
    if updated:
        s["lastUpdate"] = updated
    return s


def feed_json(now, sites, pad=True):
    """sites: Liste von site(...) ohne 'lastUpdate' (dann: gerade eben gemeldet). Mit pad kommen geschlossene
    Füllhäuser dazu, damit der Feed die Mindestgröße erreicht."""
    stamp = now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.123456789Z")
    filler = [site(f"X{i:02d}", 5, is_open=False) for i in range(10)] if pad else []
    allsites = [{"lastUpdate": stamp, **s} for s in [*sites, *filler]]
    return json.dumps({"modelBaseVersion": "3", "parkingPublicationLight": {
        "publicationTime": stamp, "parkingSite": allsites}}).encode()


def events_json(*events):
    """events: (typ, name, start, end) mit datetimes."""
    ms = lambda d: int(d.timestamp() * 1000)  # noqa: E731
    return json.dumps({"features": [{"attributes": {"typ": t, "name": n, "datum_von": ms(a), "datum_bis": ms(b)}}
                                    for t, n, a, b in events]}).encode()


def utc(*a):
    return datetime(*a, tzinfo=timezone.utc)
