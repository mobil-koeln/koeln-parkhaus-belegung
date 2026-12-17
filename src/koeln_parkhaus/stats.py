"""Kennzahlen aus Logs und Stand. Alle Tage und Stunden in Berliner Zeit."""

from __future__ import annotations

from datetime import datetime

import numpy as np
import pandas as pd

from . import store
from .config import CITY_PREFIX, EVENT_TYPES, FULL_SHARE, REF_DAYS, STUCK_HOURS, TZ

WOCHENTAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]
HOURS = pd.Index(range(24), name="stunde")
# Ein Tag zählt für Tagesvergleiche erst, wenn so viele verschiedene Stunden gemessen sind.
MIN_DAY_HOURS = 12


def day_start(now: datetime) -> pd.Timestamp:
    return pd.Timestamp(now).tz_convert(TZ).normalize()


def mark_stuck(df: pd.DataFrame) -> pd.Series:
    """True für Meldungen aus einer Phase, in der sich die Zahl freier Plätze mindestens STUCK_HOURS lang
    nicht geändert hat. df ist nach id und Zeit sortiert."""
    if df.empty:
        return pd.Series(dtype=bool)
    free = df["free"].fillna(-1)
    run = ((df["id"] != df["id"].shift()) | (free != free.shift())).cumsum()
    g = df.groupby(run)["time"]
    return (g.transform("max") - g.transform("min")) >= pd.Timedelta(hours=STUCK_HOURS)


def load() -> pd.DataFrame:
    """Alle Meldungen mit Zeit, Auslastung (0 bis 1), 'gut' (zählt in der Statistik) und 'voll'."""
    df = store.read_log("belegung").sort_values(["id", "ts"], kind="stable").reset_index(drop=True)
    df["time"] = (store.parse_ts(df["ts"]).dt.tz_convert(TZ) if not df.empty
                  else pd.Series(dtype="datetime64[ns, Europe/Berlin]"))
    df["stuck"] = mark_stuck(df).astype(bool)
    df["gut"] = (df["status"] == "ok") & ~df["stuck"]
    total = pd.to_numeric(df["total"]).astype("Float64").to_numpy(dtype=float, na_value=np.nan)
    free = pd.to_numeric(df["free"]).astype("Float64").to_numpy(dtype=float, na_value=np.nan)
    occ = 1 - np.divide(free, total, out=np.full(len(df), np.nan), where=total > 0)
    df["occ"] = pd.Series(occ, index=df.index).where(df["gut"])
    df["voll"] = df["gut"] & (df["occ"] > 1 - FULL_SHARE)
    return df


def city(df: pd.DataFrame, prefix: str = CITY_PREFIX) -> pd.DataFrame:
    """Je Abruf: Auslastung aller Parkhäuser mit guter Meldung zusammen und Zahl der vollen Parkhäuser."""
    g = df[df["gut"] & df["id"].str.startswith(prefix)]
    out = g.groupby("time").agg(total=("total", "sum"), free=("free", "sum"), haeuser=("id", "size"),
                                voll=("voll", "sum")).reset_index()
    out["occ"] = 1 - out["free"].astype(float) / out["total"].astype(float)
    return out


def current(df: pd.DataFrame) -> pd.DataFrame:
    """Letzte Meldung je Parkhaus aus dem letzten Abruf, mit Stammdaten."""
    st = store.load_state()
    last = store.load_meta().get("last_run")
    st = st[st["last_seen"] == last] if last else st.iloc[0:0]
    cols = ["id", "occ", "gut", "voll", "stuck"]
    out = st.merge(df.loc[df["ts"] == last, cols], on="id", how="left")
    for c in ["gut", "voll", "stuck"]:
        out[c] = out[c].eq(True)
    out["occ"] = out["occ"].astype(float)
    return out


def hourly(c: pd.DataFrame, now: datetime) -> pd.DataFrame:
    """Je Stunde: Auslastung und volle Parkhäuser heute und im Mittel der Vortage."""
    day = day_start(now)
    today = c[c["time"] >= day]
    ref = c[(c["time"] < day) & (c["time"] >= day - pd.DateOffset(days=REF_DAYS))]
    out = pd.DataFrame(index=HOURS)
    for name, part in (("heute", today), ("schnitt", ref)):
        g = part.groupby(part["time"].dt.hour)
        out[f"{name}_occ"] = g["occ"].mean().reindex(HOURS).astype(float)
        out[f"{name}_voll"] = g["voll"].mean().reindex(HOURS).astype(float)
    out["ref_tage"] = ref["time"].dt.date.nunique()
    return out


def week_grid(d: pd.DataFrame) -> np.ndarray:
    """Mittlere Auslastung als Matrix Wochentag × Stunde (NaN ohne Messung)."""
    if d.empty:
        return np.full((7, 24), np.nan)
    g = d.groupby([d["time"].dt.day_of_week.rename("w"), d["time"].dt.hour.rename("h")])["occ"].mean()
    return g.unstack().reindex(index=range(7), columns=range(24)).to_numpy(dtype=float)


def site_grids(df: pd.DataFrame) -> list[tuple[str, float, np.ndarray]]:
    """(id, mittlere Auslastung, Matrix) je Parkhaus, das am stärksten ausgelastete zuerst."""
    g = df[df["gut"]]
    out = [(str(i), float(d["occ"].mean()), week_grid(d)) for i, d in g.groupby("id")]
    return sorted(out, key=lambda x: (-x[1], x[0]))


def full_by(df: pd.DataFrame, now: datetime) -> pd.DataFrame:
    """Ab wann ist ein Parkhaus voll? Je Parkhaus und Tagesart (Mo–Fr, Sa, So): gemessene Tage, Tage mit
    vollem Parkhaus und Median der ersten vollen Meldung ab 6 Uhr in Minuten nach Mitternacht. Heute separat."""
    g = df[df["gut"] & (df["time"].dt.hour >= 6)]
    columns = ["id", "heute", "wt_tage", "wt_voll", "wt_ab", "sa_tage", "sa_voll", "sa_ab", "so_tage", "so_voll", "so_ab"]
    if g.empty:
        return pd.DataFrame(columns=columns)
    g = g.assign(tag=g["time"].dt.normalize(), stunde=g["time"].dt.hour,
                 minute=g["time"].dt.hour * 60 + g["time"].dt.minute)
    days = g.groupby(["id", "tag"]).agg(stunden=("stunde", "nunique")).reset_index()
    first = g[g["voll"]].groupby(["id", "tag"])["minute"].min().rename("ab").reset_index()
    days = days.merge(first, on=["id", "tag"], how="left")
    today = day_start(now)
    rows = []
    for i, d in days.groupby("id"):
        row: dict = {"id": i}
        t = d.loc[d["tag"] == today, "ab"]
        row["heute"] = float(t.iloc[0]) if len(t) else float("nan")
        past = d[(d["tag"] < today) & (d["stunden"] >= MIN_DAY_HOURS)]
        wd = past["tag"].dt.day_of_week
        for key, mask in (("wt", wd < 5), ("sa", wd == 5), ("so", wd == 6)):
            p = past[mask]
            row[f"{key}_tage"] = len(p)
            row[f"{key}_voll"] = int(p["ab"].notna().sum())
            row[f"{key}_ab"] = float(p["ab"].median()) if p["ab"].notna().any() else float("nan")
        rows.append(row)
    return pd.DataFrame(rows, columns=columns)


def _hour_means(c: pd.DataFrame) -> pd.Series:
    """Mittlere Auslastung je Kalendertag und Stunde."""
    return c.groupby([c["time"].dt.date.rename("datum"), c["time"].dt.hour.rename("stunde")])["occ"].mean()


def daily(c: pd.DataFrame) -> pd.DataFrame:
    """Je Kalendertag: mittlere und höchste Auslastung (Stundenmittel), Stunde der Spitze, Abrufe."""
    columns = ["datum", "occ", "spitze", "spitze_h", "voll_max", "abrufe"]
    if c.empty:
        return pd.DataFrame(columns=columns)
    h = _hour_means(c).reset_index()
    peak = h.loc[h.groupby("datum")["occ"].idxmax()].set_index("datum")
    g = c.groupby(c["time"].dt.date.rename("datum"))
    out = pd.DataFrame({"occ": h.groupby("datum")["occ"].mean(), "spitze": peak["occ"], "spitze_h": peak["stunde"],
                        "voll_max": g["voll"].max(), "abrufe": g.size()})
    return out.reset_index()[columns]


# --- Ereignisse -----------------------------------------------------------------------------------

def event_days(events: pd.DataFrame, typ: int) -> set:
    """Kalendertage (Berlin) eines Ereignistyps. Endet ein Ereignis bis 4 Uhr früh, zählt dieser Tag nicht."""
    days: set = set()
    for e in events[events["typ"] == typ].itertuples():
        start = pd.Timestamp(e.start).tz_convert(TZ)
        end = max(pd.Timestamp(e.end).tz_convert(TZ) - pd.Timedelta(hours=4), start)
        days.update(pd.date_range(start.date(), end.date(), freq="D").date)
    return days


def _peaks(c: pd.DataFrame) -> pd.Series:
    """Spitze der Stundenmittel je Tag, nur für ausreichend gemessene Tage."""
    if c.empty:
        return pd.Series(dtype=float)
    g = _hour_means(c).groupby(level="datum")
    return g.max()[g.size() >= MIN_DAY_HOURS]


def event_effect(df: pd.DataFrame, events: pd.DataFrame, now: datetime) -> pd.DataFrame:
    """Je Ereignistyp: Ø Tagesspitze an Ereignistagen gegen gleiche Wochentage ohne dieses Ereignis.
    Der laufende Tag zählt nicht mit."""
    rows = []
    past = df[df["time"] < day_start(now)]
    for typ, (name, prefix) in EVENT_TYPES.items():
        days = event_days(events, typ)
        if not days:
            continue
        p = _peaks(city(past, prefix))
        is_event = np.array([d in days for d in p.index], dtype=bool)
        on = p[is_event]
        wd = {d.weekday() for d in on.index}
        off = p[~is_event & np.array([d.weekday() in wd for d in p.index], dtype=bool)]
        rows.append({"typ": typ, "name": name, "tage": len(on), "spitze": on.mean() if len(on) else float("nan"),
                     "vergleichstage": len(off), "vergleich": off.mean() if len(off) else float("nan")})
    return pd.DataFrame(rows, columns=["typ", "name", "tage", "spitze", "vergleichstage", "vergleich"])


def event_curve(df: pd.DataFrame, events: pd.DataFrame, typ: int, weekday: int | None = None) -> dict:
    """Mittlere Auslastung je Stunde an Ereignistagen und an gleichen Wochentagen ohne Ereignis."""
    c = city(df, EVENT_TYPES[typ][1])
    days = event_days(events, typ)
    if c.empty:
        empty = pd.Series(np.nan, index=HOURS)
        return {"on": empty, "off": empty, "on_days": 0, "off_days": 0}
    date = c["time"].dt.date
    on = date.isin(days)
    if weekday is not None:
        on &= c["time"].dt.day_of_week == weekday
    wd = {weekday} if weekday is not None else set(c.loc[on, "time"].dt.day_of_week)
    off = ~date.isin(days) & c["time"].dt.day_of_week.isin(wd)

    def curve(mask):
        part = c[mask]
        return part.groupby(part["time"].dt.hour)["occ"].mean().reindex(HOURS).astype(float)

    return {"on": curve(on), "off": curve(off), "on_days": date[on].nunique(), "off_days": date[off].nunique()}


def featured_event(events: pd.DataFrame, now: datetime) -> int:
    """Karneval oder Weihnachtsmarkt, je nachdem, was zuletzt begonnen hat; sonst Weihnachtsmarkt."""
    e = events[events["typ"].isin([13, 15])]
    e = e[e["start"] <= store.fmt_ts(now)] if not e.empty else e
    return int(e.sort_values("start")["typ"].iloc[-1]) if len(e) else 15
