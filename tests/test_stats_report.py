import math
import re
import xml.etree.ElementTree as ET
from datetime import timedelta

import pandas as pd
import pytest

from koeln_parkhaus import charts, collect, report, stats, store
from conftest import events_json, feed_json, site, utc

IMAGES = ["auf-einen-blick", "karte", "stunden", "woche", "woche-je-parkhaus", "ereignis", "verlauf"]


def fill(start, hours, free_fn, events=None):
    """Stündliche Abrufe; free_fn(Berliner Zeit) liefert die freien Plätze von PH01."""
    for i in range(hours):
        t = start + timedelta(hours=i)
        local = pd.Timestamp(t).tz_convert("Europe/Berlin")
        collect.run(t, feed_json(t, [site("PH01", free_fn(local)), site("PH02", 50)]),
                    events if i == 0 else None)


def test_stuck_counter_is_excluded(project):
    fill(utc(2026, 12, 14, 0, 0), 30, lambda t: 10 + t.hour)
    df = stats.load()
    assert not df.loc[df["id"] == "PH02", "gut"].any()  # 29 Stunden lang immer 50
    assert df.loc[df["id"] == "PH01", "gut"].all()


def test_short_constant_phase_is_kept(project):
    fill(utc(2026, 12, 14, 0, 0), 20, lambda t: 10 + t.hour)
    assert stats.load().query("id == 'PH02'")["gut"].all()


def test_city_weights_by_size_and_ignores_arena(project):
    t = utc(2026, 12, 14, 12, 0)
    collect.run(t, feed_json(t, [site("PH01", 0, 300), site("PH02", 50, 100), site("D_P001", 0, 1700)]))
    c = stats.city(stats.load())
    assert c["occ"].iloc[0] == pytest.approx(1 - 50 / 400)
    assert c["voll"].iloc[0] == 1


def test_full_threshold_is_below_five_percent(project):
    t = utc(2026, 12, 14, 12, 0)
    collect.run(t, feed_json(t, [site("PH01", 5), site("PH02", 4)]))
    v = stats.load().set_index("id")["voll"]
    assert not v["PH01"] and v["PH02"]


def test_full_by_saturday(project):
    # Samstag, 12. Dezember 2026 ab 0 Uhr Berlin: ab 13 Uhr voll
    fill(utc(2026, 12, 11, 23, 0), 24, lambda t: 2 if t.hour >= 13 else 40 + t.hour)
    row = stats.full_by(stats.load(), utc(2026, 12, 13, 10, 0)).set_index("id").loc["PH01"]
    assert (row["sa_tage"], row["sa_voll"], row["sa_ab"]) == (1, 1, 13 * 60)
    assert row["wt_tage"] == 0 and math.isnan(row["heute"])


def test_event_days_ignore_early_morning_end():
    e = pd.DataFrame([(14, "Silvester", "2026-12-31T01:00Z", "2027-01-01T00:00Z"),
                      (15, "Advent", "2026-11-26T01:00Z", "2026-11-28T00:00Z")], columns=store.EVENT_COLUMNS)
    assert [str(d) for d in stats.event_days(e, 14)] == ["2026-12-31"]
    assert sorted(str(d) for d in stats.event_days(e, 15)) == ["2026-11-26", "2026-11-27"]


def test_event_effect_compares_same_weekday(project):
    ev = events_json((13, "Karneval", utc(2026, 12, 8, 8, 0), utc(2026, 12, 8, 20, 0)))
    start = utc(2026, 11, 30, 23, 0)  # Dienstag, 1. Dezember, 0 Uhr Berlin
    fill(start, 24 * 9, lambda t: (10 if t.day == 8 else 60) + t.hour % 7, ev)
    r = stats.event_effect(stats.load(), store.load_events(), utc(2026, 12, 10, 12, 0)).iloc[0]
    assert (r["tage"], r["vergleichstage"]) == (1, 1)  # nur Dienstag gegen Dienstag
    assert r["spitze"] == pytest.approx(0.9) and r["vergleich"] == pytest.approx(0.4)


def test_report_fills_readme(project):
    fill(utc(2026, 12, 11, 23, 0), 40, lambda t: 2 if t.hour >= 13 else 40 + t.hour,
         events_json((15, "Advent", utc(2026, 11, 26, 1, 0), utc(2026, 12, 23, 0, 0))))
    report.build(now=utc(2026, 12, 13, 15, 0))
    text = (project / "README.md").read_text()
    assert "| Haus PH01 | 13:00 | – | 1 von 1, ab 13:00 | – |" in text
    assert "Zähler hängt" in text  # PH02
    assert "Weihnachtsmarkt" in text
    for name in IMAGES:
        ET.parse(project / "docs" / "images" / f"{name}.svg")  # gültiges XML


def test_report_without_history(project):
    """Keine Logs, kein Zustand: Der Bericht darf nicht abbrechen."""
    report.build(now=utc(2026, 12, 11, 7, 0))
    text = (project / "README.md").read_text()
    assert "Noch keine Daten" in text and "nan" not in text.lower().split("## so entstehen")[0]
    for name in IMAGES:
        svg = (project / "docs" / "images" / f"{name}.svg").read_text()
        ET.fromstring(svg)
        assert "nan" not in svg


def test_report_warns_when_feed_is_frozen(project):
    t = utc(2026, 12, 17, 19, 0)
    collect.run(t, feed_json(utc(2024, 3, 18, 8, 44), [site("PH01", 20)]))
    report.build(now=t)
    assert "> [!WARNING]" in (project / "README.md").read_text()


def test_every_readme_image_is_generated():
    from conftest import REPO

    used = set(re.findall(r"docs/images/([\w-]+)\.svg", (REPO / "README.md").read_text()))
    assert used == set(IMAGES)


def test_pin_images_to_commit():
    sha = "a" * 40
    text = f'<img src="docs/images/karte.svg"><img src="{report.RAW}{"b" * 40}/docs/images/verlauf.svg">'
    out = report.pin_images(text, sha)
    assert out.count(f"{report.RAW}{sha}/docs/images/") == 2 and "b" * 40 not in out
    assert report.pin_images(out, sha) == out
    with pytest.raises(ValueError):
        report.pin_images(text, "main")


def test_formats():
    assert charts.de(12345.678, 1) == "12.345,7"
    assert charts.pct(0.704) == "70 %" and charts.pct(float("nan")) == "–"
    assert report.clock(800) == "13:20"
