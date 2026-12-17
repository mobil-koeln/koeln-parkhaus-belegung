"""Ablage: aktueller Stand und monatliche, nur angehängte CSV-Logs.

data/current/parkhaeuser.csv  Stammdaten und letzte Meldung je Parkhaus (wird bei jedem Abruf neu geschrieben)
data/belegung/YYYY-MM.csv     eine Zeile je Parkhaus und Abruf
data/snapshots/YYYY-MM.csv    eine Zeile je Abruf (Summen und Datenqualität)
data/events/ereignisse.csv    Veranstaltungen aus dem Verkehrskalender der Stadt
data/state/meta.json          letzter Abruf

Abgeschlossene Monate werden zu YYYY-MM.csv.gz komprimiert. Der laufende Monat bleibt
reines CSV, damit Git nur angehängte Zeilen speichern muss.
"""

from __future__ import annotations

import gzip
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .config import TS_FORMAT, TZ, data_dir

STATE_COLUMNS = ["id", "name", "lat", "lng", "stadtteil", "total", "free", "trend", "status", "feed_ts",
                 "opening", "first_seen", "last_seen"]
BELEGUNG_COLUMNS = ["ts", "id", "free", "total", "trend", "status", "feed_ts"]
SNAPSHOT_COLUMNS = ["ts", "published", "sites", "ok", "closed", "stale", "empty", "no_data", "total", "free"]
EVENT_COLUMNS = ["typ", "name", "start", "end"]

LOGS = {"belegung": BELEGUNG_COLUMNS, "snapshots": SNAPSHOT_COLUMNS}
DTYPES = {"id": str, "name": str, "stadtteil": str, "trend": str, "status": str, "feed_ts": str, "opening": str}
NUMERIC = ["free", "total"]


def fmt_ts(dt: datetime | None) -> str:
    return "" if dt is None or pd.isna(dt) else dt.astimezone(timezone.utc).strftime(TS_FORMAT)


def parse_ts(s: pd.Series) -> pd.Series:
    return pd.to_datetime(s, format=TS_FORMAT, utc=True)


def state_path() -> Path:
    return data_dir() / "current" / "parkhaeuser.csv"


def events_path() -> Path:
    return data_dir() / "events" / "ereignisse.csv"


def meta_path() -> Path:
    return data_dir() / "state" / "meta.json"


def _read(p: Path) -> pd.DataFrame:
    df = pd.read_csv(p, dtype=DTYPES, keep_default_na=False, na_values={c: [""] for c in NUMERIC + ["lat", "lng"]})
    for c in NUMERIC:
        if c in df:
            df[c] = df[c].astype("Int64")
    return df


def load_state() -> pd.DataFrame:
    p = state_path()
    return _read(p) if p.exists() else pd.DataFrame(columns=STATE_COLUMNS)


def save_state(df: pd.DataFrame) -> None:
    p = state_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    df[STATE_COLUMNS].sort_values("id").to_csv(p, index=False)


def load_events() -> pd.DataFrame:
    p = events_path()
    if not p.exists():
        return pd.DataFrame(columns=EVENT_COLUMNS)
    return pd.read_csv(p, keep_default_na=False)


def save_events(df: pd.DataFrame) -> None:
    p = events_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    df[EVENT_COLUMNS].sort_values(["start", "typ", "name"]).to_csv(p, index=False)


def load_meta() -> dict:
    p = meta_path()
    return json.loads(p.read_text()) if p.exists() else {}


def save_meta(meta: dict) -> None:
    p = meta_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(meta, indent=2, sort_keys=True) + "\n")


def month_key(dt: datetime) -> str:
    return dt.astimezone(TZ).strftime("%Y-%m")


def append(log: str, rows: pd.DataFrame, now: datetime) -> None:
    if rows.empty:
        return
    p = data_dir() / log / f"{month_key(now)}.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    rows[LOGS[log]].to_csv(p, mode="a", header=not p.exists(), index=False)


def read_log(log: str) -> pd.DataFrame:
    d = data_dir() / log
    files = sorted(list(d.glob("*.csv.gz")) + list(d.glob("*.csv"))) if d.exists() else []
    if not files:
        return pd.DataFrame(columns=LOGS[log])
    return pd.concat([_read(f) for f in files], ignore_index=True)


def compress_closed_months(now: datetime) -> list[Path]:
    current = month_key(now)
    done = []
    for log in LOGS:
        d = data_dir() / log
        if not d.exists():
            continue
        for f in d.glob("*.csv"):
            if f.stem < current:
                gz = f.with_suffix(".csv.gz")
                with f.open("rb") as src, gzip.GzipFile(gz, "wb", mtime=0) as dst:
                    shutil.copyfileobj(src, dst)
                f.unlink()
                done.append(gz)
    return done
