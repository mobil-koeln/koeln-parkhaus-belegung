"""Abruf und Parsen des Parkhaus-Feeds (DATEX II als JSON) und des Verkehrskalenders der Stadt Köln."""

from __future__ import annotations

import json
import time
from datetime import datetime, timedelta, timezone

import pandas as pd
import requests

from .config import EMPTY_SHARE, EVENT_TYPES, FEED_URL, MIN_SITES, STALE_MINUTES, USER_AGENT

SITE_COLUMNS = ["id", "name", "lat", "lng", "total", "free", "trend", "open", "feed_time", "opening", "status"]
TRENDS = {"increasing", "decreasing", "stable"}


def fetch(url: str = FEED_URL, attempts: int = 4) -> bytes:
    last: Exception | None = None
    for i in range(attempts):
        try:
            r = requests.get(url, timeout=30, headers={"User-Agent": USER_AGENT})
            r.raise_for_status()
            return r.content
        except requests.RequestException as e:  # pragma: no cover - Netzwerk
            last = e
            if i < attempts - 1:
                time.sleep(5 * (i + 1))
    raise RuntimeError(f"Feed nicht erreichbar: {last}")


def _time(s: str | None) -> datetime | None:
    """ISO-Zeit mit bis zu neun Nachkommastellen; None, wenn sie fehlt oder unlesbar ist."""
    if not s:
        return None
    try:
        t = datetime.fromisoformat(s)
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def status(total: int | None, free: int | None, is_open: bool, feed_time: datetime | None, now: datetime) -> str:
    """Wie belastbar ist die Meldung? Nur 'ok' geht in die Statistik ein."""
    if total is None or total <= 0 or free is None or free < 0:
        return "no_data"
    if not is_open:
        return "closed"
    if feed_time is None or now - feed_time > timedelta(minutes=STALE_MINUTES):
        return "stale"
    # Fast kein Auto in einem offenen Parkhaus: sehr wahrscheinlich ein Zähler, der auf „leer“ steht.
    if free >= EMPTY_SHARE * total:
        return "empty"
    return "ok"


def parse(raw: bytes, now: datetime) -> tuple[datetime | None, pd.DataFrame]:
    """Liefert den Veröffentlichungszeitpunkt und eine Zeile je Parkhaus."""
    pub = json.loads(raw).get("parkingPublicationLight")
    if not pub or not pub.get("parkingSite"):
        raise ValueError("Kein parkingPublicationLight.parkingSite im Feed")
    rows = []
    for s in pub["parkingSite"]:
        c = (s.get("locationAndDimension") or {}).get("coordinatesForDisplay") or {}
        total, free = s.get("numberOfSpaces"), s.get("availableSpaces")
        ft = _time(s.get("lastUpdate"))
        is_open = s.get("isOpenNow") is not False
        trend = s.get("occupancyTrend")
        rows.append(
            {
                "id": s["id"],
                "name": " ".join((s.get("name") or s["id"]).split()),
                "lat": round(float(c["latitude"]), 5) if "latitude" in c else float("nan"),
                "lng": round(float(c["longitude"]), 5) if "longitude" in c else float("nan"),
                "total": total,
                "free": free,
                "trend": trend if trend in TRENDS else "",
                "open": is_open,
                "feed_time": ft,
                "opening": "; ".join(s.get("openingTimesDescription") or []),
                "status": status(total, free, is_open, ft, now),
            }
        )
    df = pd.DataFrame(rows, columns=SITE_COLUMNS).drop_duplicates("id", keep="first")
    if len(df) < MIN_SITES:
        raise ValueError(f"Nur {len(df)} Parkhäuser im Feed, erwartet mindestens {MIN_SITES}")
    df["total"] = df["total"].astype("Int64")
    df["free"] = df["free"].astype("Int64")
    return _time(pub.get("publicationTime")), df.sort_values("id").reset_index(drop=True)


def parse_events(raw: bytes) -> pd.DataFrame:
    """Veranstaltungen aus dem Verkehrskalender: typ, name, start, end (UTC)."""
    data = json.loads(raw)
    if "features" not in data:
        raise ValueError(f"Keine Ereignisse im Verkehrskalender: {data.get('error')}")
    rows = []
    for f in data["features"]:
        a = f["attributes"]
        if a.get("typ") not in EVENT_TYPES or not a.get("datum_von") or not a.get("datum_bis"):
            continue
        rows.append(
            (
                int(a["typ"]),
                " ".join((a.get("name") or "").split()),
                datetime.fromtimestamp(a["datum_von"] / 1000, timezone.utc),
                datetime.fromtimestamp(a["datum_bis"] / 1000, timezone.utc),
            )
        )
    return pd.DataFrame(rows, columns=["typ", "name", "start", "end"])
