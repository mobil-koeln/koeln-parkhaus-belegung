from datetime import timedelta

import pytest

from koeln_parkhaus import collect, store
from conftest import events_json, feed_json, site, utc

T0 = utc(2026, 12, 17, 19, 0)


def test_logs_and_state(project):
    collect.run(T0, feed_json(T0, [site("PH01", 20), site("PH02", 60)]))
    t1 = T0 + timedelta(minutes=10)
    snap = collect.run(t1, feed_json(t1, [site("PH01", 10)]))  # PH02 fehlt im Feed
    assert (snap["ok"], snap["closed"], snap["free"], snap["total"]) == (1, 10, 10, 100)
    log = store.read_log("belegung")
    assert log[log["id"] == "PH01"]["free"].tolist() == [20, 10]
    state = store.load_state().set_index("id")
    assert state.loc["PH01", "first_seen"] == "2026-12-17T19:00Z"
    assert state.loc["PH02", "last_seen"] == "2026-12-17T19:00Z"  # verschwundenes Haus bleibt erhalten
    assert state.loc["PH01", "stadtteil"] != ""


def test_same_minute_is_rejected(project):
    collect.run(T0, feed_json(T0, [site("PH01", 20)]))
    with pytest.raises(RuntimeError):
        collect.run(T0, feed_json(T0, [site("PH01", 20)]))
    assert len(store.read_log("snapshots")) == 1


def test_month_rollover_compresses(project):
    a, b = utc(2026, 11, 30, 22, 0), utc(2026, 11, 30, 23, 10)  # b ist in Berlin schon Dezember
    collect.run(a, feed_json(a, [site("PH01", 20)]))
    collect.run(b, feed_json(b, [site("PH01", 30)]))
    assert sorted(p.name for p in (project / "data" / "belegung").iterdir()) == ["2026-11.csv.gz", "2026-12.csv"]
    assert len(store.read_log("snapshots")) == 2


def test_health(project):
    assert collect.health()
    collect.run(T0, feed_json(T0, [site("PH01", 20)]))
    assert collect.health() is None
    t1 = T0 + timedelta(hours=3)
    collect.run(t1, feed_json(T0, [site("PH01", 20)]))  # Feed eingefroren
    assert "keine aktuelle Meldung" in collect.health()


def test_events_keep_started_and_replace_future(project):
    day = timedelta(days=1)
    collect.run(T0, feed_json(T0, [site("PH01", 20)]), events_json(
        (15, "Advent", T0 - day, T0 + day), (8, "Konzert", T0 + day, T0 + day)))
    t1 = T0 + timedelta(hours=1)
    collect.run(t1, feed_json(t1, [site("PH01", 21)]), events_json((8, "Konzert", T0 + 2 * day, T0 + 2 * day)))
    e = store.load_events()
    assert e["name"].tolist() == ["Advent", "Konzert"]
    assert e["start"].tolist()[1] == "2026-12-19T19:00Z"


def test_broken_calendar_does_not_stop_collect(project):
    collect.run(T0, feed_json(T0, [site("PH01", 20)]), b'{"error": {"code": 500}}')
    assert len(store.read_log("snapshots")) == 1
