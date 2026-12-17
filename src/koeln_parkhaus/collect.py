"""Ein Abruf: Feed laden, Meldungen bewerten, Logs, Stand und Ereignisse fortschreiben."""

from __future__ import annotations

import sys
from datetime import datetime, timezone

import pandas as pd

from . import feed, geo, store
from .config import EVENTS_URL, TZ

STATUSES = ["ok", "closed", "stale", "empty", "no_data"]


def merge_events(old: pd.DataFrame, new: pd.DataFrame, now: datetime) -> pd.DataFrame:
    """Bereits begonnene Ereignisse bleiben erhalten, auch wenn der Kalender sie löscht. Künftige kommen
    immer frisch aus dem Kalender, damit Absagen und Verschiebungen ankommen."""
    new = new.assign(start=new["start"].map(store.fmt_ts), end=new["end"].map(store.fmt_ts))
    started = old[old["start"] <= store.fmt_ts(now)] if not old.empty else old
    both = pd.concat([d for d in (new, started) if not d.empty] or [new], ignore_index=True)
    return both.drop_duplicates(["typ", "name", "start"], keep="first")


def update_events(now: datetime, raw: bytes | None = None) -> int:
    new = feed.parse_events(raw if raw is not None else feed.fetch(EVENTS_URL, attempts=2))
    merged = merge_events(store.load_events(), new, now)
    store.save_events(merged)
    return len(merged)


def run(now: datetime | None = None, raw: bytes | None = None, events_raw: bytes | None = None) -> dict:
    live = raw is None
    raw = feed.fetch() if live else raw
    now = (now or datetime.now(timezone.utc)).replace(second=0, microsecond=0)
    now_s = store.fmt_ts(now)
    meta = store.load_meta()
    if meta.get("last_run", "") >= now_s:
        raise RuntimeError(f"Für {now_s} gibt es schon einen Abruf")
    published, cur = feed.parse(raw, now)
    cur["ts"] = now_s
    cur["feed_ts"] = cur["feed_time"].map(store.fmt_ts)

    store.append("belegung", cur, now)
    ok = cur[cur["status"] == "ok"]
    counts = cur["status"].value_counts()
    snap = {"ts": now_s, "published": store.fmt_ts(published), "sites": len(cur),
            **{s: int(counts.get(s, 0)) for s in STATUSES},
            "total": int(ok["total"].sum()), "free": int(ok["free"].sum())}
    store.append("snapshots", pd.DataFrame([snap]), now)

    prev = store.load_state()
    first = dict(zip(prev["id"], prev["first_seen"]))
    cur["stadtteil"] = geo.assign(cur["lat"], cur["lng"])
    cur["first_seen"] = cur["id"].map(lambda i: first.get(i, now_s))
    cur["last_seen"] = now_s
    missing = prev[~prev["id"].isin(cur["id"])]  # verschwundene Parkhäuser behalten ihre letzte Meldung
    parts = [cur[store.STATE_COLUMNS], missing[store.STATE_COLUMNS]]
    store.save_state(pd.concat([p for p in parts if not p.empty], ignore_index=True))

    # Der Verkehrskalender ändert sich selten: einmal je Stunde genügt. Ein Ausfall stoppt den Abruf nicht.
    hour = now.astimezone(TZ).strftime("%Y-%m-%dT%H")
    if events_raw is not None or (live and meta.get("last_events_hour") != hour):
        try:
            update_events(now, events_raw)
            meta["last_events_hour"] = hour
        except (RuntimeError, ValueError, KeyError) as e:
            print(f"::warning::Verkehrskalender nicht aktualisiert: {e}", file=sys.stderr)

    store.compress_closed_months(now)
    meta["last_run"] = now_s
    store.save_meta(meta)
    return snap


def health() -> str | None:
    """Fehlertext, wenn der letzte Abruf keine einzige brauchbare Meldung enthielt, sonst None.

    Ein eingefrorener Feed antwortet weiter mit HTTP 200; ohne diese Prüfung fiele das nicht auf."""
    snaps = store.read_log("snapshots")
    if snaps.empty:
        return "Noch kein Abruf gespeichert"
    last = snaps.iloc[-1]
    if int(last["ok"]) == 0:
        return f"Abruf {last['ts']}: keine aktuelle Meldung ({last['stale']} veraltet, {last['no_data']} ohne Daten)"
    return None
