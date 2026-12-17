import json

import pytest

from koeln_parkhaus import feed
from conftest import events_json, feed_json, site, utc

NOW = utc(2026, 12, 17, 19, 0)


def test_status_per_site():
    _, df = feed.parse(feed_json(NOW, [
        site("PH01", 20),
        site("PH02", 0),
        site("PH03", 100),                                    # offen, aber angeblich ganz leer
        site("PH04", 20, is_open=False),
        site("PH05", 20, updated="2026-12-17T17:30:00.5Z"),   # 90 Minuten alt
        site("PH06", 20, total=None),
        site("PH07", -1),
        site("PH08", 440, total=442),                         # Zähler praktisch auf „leer“
        site("PH09", 97),
    ]), NOW)
    got = df.set_index("id")["status"]
    assert got[["PH01", "PH02", "PH03", "PH04", "PH05", "PH06", "PH07", "PH08", "PH09"]].tolist() == [
        "ok", "ok", "empty", "closed", "stale", "no_data", "no_data", "empty", "ok"]


def test_frozen_feed_is_not_ok():
    """Genau der Fehler von parking.php: HTTP 200, aber alte Werte."""
    _, df = feed.parse(feed_json(utc(2024, 3, 18, 8, 44), [site("PH01", 20)]), NOW)
    assert (df["status"] == "ok").sum() == 0


def test_broken_feed_raises():
    with pytest.raises(ValueError):
        feed.parse(b"{}", NOW)
    with pytest.raises(ValueError, match="Nur 1"):
        feed.parse(feed_json(NOW, [site("PH01", 20)], pad=False), NOW)


def test_parse_events_filters_types():
    raw = events_json((15, "Advent", NOW, NOW), (3, "Baustelle", NOW, NOW))
    assert feed.parse_events(raw)["typ"].tolist() == [15]
    with pytest.raises(ValueError):
        feed.parse_events(json.dumps({"error": {"code": 500}}).encode())
