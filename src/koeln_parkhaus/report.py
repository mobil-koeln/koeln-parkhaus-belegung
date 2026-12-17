"""Erzeugt Grafiken und füllt die generierten Blöcke der README."""

from __future__ import annotations

import math
import re
from datetime import datetime, timezone
from urllib.parse import quote

import pandas as pd

from . import charts, geo, stats, store
from .charts import de, pct
from .config import CITY_PREFIX, EVENT_TYPES, TZ, images_dir, root

RAW = "https://raw.githubusercontent.com/mobil-koeln/koeln-parkhaus-belegung/"
_IMG_SRC = re.compile(r'src="(?:docs/images/|' + re.escape(RAW) + r'[0-9a-f]{40}/docs/images/)([\w.-]+\.(?:svg|png))"')
TREND = {"increasing": "voller", "decreasing": "leerer", "stable": "gleich", "": "–"}
HINWEIS = {"closed": "geschlossen", "stale": "Meldung veraltet", "empty": "meldet leer", "no_data": "keine Daten"}


def when(ts) -> str:
    if ts is None:
        return "noch kein Abruf"
    t = pd.Timestamp(ts).tz_convert(TZ)
    return f"{t.day}. {stats.MONATE[t.month - 1]} {t.year}, {t:%H:%M} Uhr"


def short_when(ts) -> str:
    """Kurzer Stand für Kartenköpfe: 12. Dez 2026 · 07:37 Uhr"""
    if ts is None:
        return "noch kein Abruf"
    t = pd.Timestamp(ts).tz_convert(TZ)
    return f"{t.day}. {stats.MONATE[t.month - 1][:3]} {t.year} · {t:%H:%M} Uhr"


def clock(minute: float) -> str:
    return "–" if math.isnan(minute) else f"{int(minute) // 60:02d}:{int(minute) % 60:02d}"


def pin_images(text: str, sha: str) -> str:
    """Verlinkt jedes Bild der README auf einen festen Commit im Branch images:
    raw.githubusercontent.com/…/<sha>/docs/images/x.svg.

    Eine URL mit Commit-SHA ändert sich nie, GitHubs CDN kann also weder eine alte Grafik noch ein
    404 ausliefern. Unter …/main/… cacht das CDN bis zu fünf Minuten."""
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError(f"keine Commit-SHA: {sha!r}")
    return _IMG_SRC.sub(lambda m: f'src="{RAW}{sha}/docs/images/{m.group(1)}"', text)


def replace_block(text: str, name: str, body: str) -> str:
    pat = re.compile(rf"(<!-- generated:{name} -->).*?(<!-- /generated:{name} -->)", re.S)
    if not pat.search(text):
        raise KeyError(f"Block {name} fehlt in README.md")
    return pat.sub(lambda m: m.group(1) + "\n" + body.strip("\n") + "\n" + m.group(2), text)


def badge(label: str, message: str, color: str = "E2001A") -> str:
    def esc(s: str) -> str:
        return quote(s.replace("-", "--").replace("_", "__"), safe="")

    return (f'<img src="https://img.shields.io/badge/{esc(label)}-{esc(message)}-{color}'
            f'?style=for-the-badge&labelColor=111111" alt="{label}: {message}">')


def table(rows: list[tuple], headers: list[str], align: str) -> str:
    sep = {"l": ":---", "r": "---:"}
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(sep[a] for a in align) + " |"]
    lines += ["| " + " | ".join(str(v).replace("|", "\\|") for v in row) + " |" for row in rows]
    return "\n".join(lines)


def _ref_label(days: int) -> str:
    if not days:
        return "Ø Vortage (noch keine)"
    return f"Ø {days} {'Tag' if days == 1 else 'Tage'}"


def _full_cell(tage: int, voll: int, ab: float) -> str:
    if not tage:
        return "–"
    return f"{voll} von {tage}" + (f", ab {clock(ab)}" if voll else "")


def build(now: datetime | None = None) -> None:
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=TZ)
    img = images_dir()
    df = stats.load()
    c = stats.city(df)
    snaps = store.read_log("snapshots")
    events = store.load_events()
    cur = stats.current(df).sort_values(["occ", "name"], ascending=[False, True], na_position="last")
    good = cur[cur["gut"]]
    inner = good[good["id"].str.startswith(CITY_PREFIX)]
    stand = store.parse_ts(snaps["ts"]).max() if len(snaps) else None
    kurz = short_when(stand)
    blocks: dict[str, str] = {}

    total, free = int(inner["total"].sum()), int(inner["free"].sum())
    occ = 1 - free / total if total else float("nan")
    n_voll, n_inner = int(inner["voll"].sum()), len(inner)
    n_city = int(cur["id"].str.startswith(CITY_PREFIX).sum())

    # --- Stand ---------------------------------------------------------------
    blocks["lastrun"] = ('<p align="center">' + badge("Stand", when(stand)) + " "
                         + badge("Innenstadt belegt", pct(occ), "333333") + " "
                         + badge("Freie Plätze", de(free) if total else "–", "333333") + "</p>")
    if len(snaps) and good.empty:
        blocks["lastrun"] += ("\n\n> [!WARNING]\n> Der Feed liefert zurzeit keine aktuellen Meldungen. "
                              "Die Auswertungen unten beruhen auf den letzten brauchbaren Werten.")

    counts = cur["status"].value_counts()
    blocks["kennzahlen"] = table(
        [
            ("Auslastung Innenstadt", pct(occ)),
            ("Freie Plätze Innenstadt", f"{de(free)} von {de(total)}" if total else "–"),
            ("Volle Parkhäuser Innenstadt (unter 5 % frei)", f"{n_voll} von {n_inner}"),
            ("Parkhäuser und Parkplätze im Feed", de(len(cur))),
            ("… davon mit brauchbarer Meldung", de(len(good))),
            ("… davon geschlossen", de(int(counts.get("closed", 0)))),
            ("… davon veraltete Meldung", de(int(counts.get("stale", 0)))),
            ("… davon melden leer (mindestens 98 % frei)", de(int(counts.get("empty", 0)))),
            ("… davon ohne Daten", de(int(counts.get("no_data", 0)))),
            ("… davon Zähler hängt seit mindestens 24 Stunden", de(int(((cur["status"] == "ok") & cur["stuck"]).sum()))),
            ("Abrufe seit Beginn" + (f" ({when(store.parse_ts(snaps['ts']).min()).split(',')[0]})" if len(snaps) else ""),
             de(len(snaps))),
        ],
        ["Kennzahl", "Wert"], "lr",
    )
    frei_meist = inner.sort_values("free", ascending=False).head(1)
    charts.overview_card(
        img / "auf-einen-blick.svg", f"Stand {kurz}",
        [(pct(occ), "belegt"), (de(free) if total else "–", "Plätze frei"),
         (f"{n_voll} von {n_inner}", "Parkhäusern voll"), (f"{n_inner} von {n_city}", "mit brauchbarer Meldung")],
        [(f"belegt {de(total - free)}", total - free, charts.ROT), (f"frei {de(free)}", free, charts.TEXT2)],
        (f"Am meisten Platz: {frei_meist['name'].iloc[0]} ({de(int(frei_meist['free'].iloc[0]))} frei)"
         if len(frei_meist) else "Noch keine Daten"),
        "voll = weniger als 5 % frei",
    )

    # --- Wo ist noch Platz -----------------------------------------------------
    uhr = f"Stand {kurz}"
    charts.map_card(img / "karte.svg", good, uhr)
    props, _ = geo.load()
    veedel = dict(zip(props["nummer"], props["name"]))
    rows = []
    for r in cur.itertuples():
        note = HINWEIS.get(r.status, "Zähler hängt" if r.stuck else ("**voll**" if r.voll else ""))
        rows.append((r.name, veedel.get(r.stadtteil, "–"),
                     de(int(r.free)) if r.gut else "–",
                     de(int(r.total)) if not pd.isna(r.total) else "–",
                     pct(r.occ), TREND.get(r.trend, "–") if r.gut else "–", note))
    blocks["parkhaeuser"] = (table(rows, ["Parkhaus", "Stadtteil", "frei", "Plätze", "belegt", "Tendenz", "Hinweis"], "llrrrll")
                             if rows else "_Noch keine Daten._")

    # --- Stunden --------------------------------------------------------------
    hr = stats.hourly(c, now)
    ref_days = int(hr["ref_tage"].max())
    avg_label = _ref_label(ref_days)
    ho, hv = hr["heute_occ"], hr["heute_voll"]
    has_today = bool(ho.notna().any())
    peak = int(ho.idxmax()) if has_today else None
    ref_peak = int(hr["schnitt_occ"].idxmax()) if hr["schnitt_occ"].notna().any() else None
    today_c = c[c["time"] >= stats.day_start(now)]
    charts.hourly_stack(
        img / "stunden.svg",
        [
            dict(title="Auslastung", value=pct(float(ho.max())) if has_today else "–",
                 label=f"Spitze heute · {peak}–{peak + 1} Uhr" if has_today else "heute noch keine Daten",
                 side=(f"Vortage: {pct(float(hr['schnitt_occ'].max()))} um {ref_peak} Uhr" if ref_peak is not None else "Vortage: noch keine"),
                 today=ho * 100, avg=hr["schnitt_occ"] * 100, top=100, unit=" %"),
            dict(title="Volle Parkhäuser", value=de(int(today_c["voll"].max())) if len(today_c) else "–",
                 label="höchstens gleichzeitig heute",
                 side=(f"Vortage: Ø {de(float(hr['schnitt_voll'].max()), 1)} zur vollsten Stunde"
                       if hr["schnitt_voll"].notna().any() else "Vortage: noch keine"),
                 today=hv, avg=hr["schnitt_voll"]),
        ],
        uhr, avg_label, "Innenstadt; voll = weniger als 5 % frei",
    )
    blocks["stunden"] = table(
        [(f"{i:02d}–{i + 1:02d} Uhr", pct(float(ho[i])), pct(float(hr["schnitt_occ"][i])),
          de(float(hv[i]), 1), de(float(hr["schnitt_voll"][i]), 1)) for i in range(24)],
        ["Stunde", "belegt heute", f"belegt Vortage ({ref_days})", "volle Parkhäuser heute", "volle Parkhäuser Vortage"], "lrrrr",
    )

    # --- Wochenmuster ---------------------------------------------------------
    n_days = c["time"].dt.date.nunique()
    messtage = f"{n_days} {'Messtag' if n_days == 1 else 'Messtage'}"
    charts.week_card(img / "woche.svg", stats.week_grid(c), stats.WOCHENTAGE, messtage)
    state = store.load_state()
    names = dict(zip(state["id"], state["name"]))
    charts.site_weeks_card(img / "woche-je-parkhaus.svg",
                           [(names.get(i, i), m, g) for i, m, g in stats.site_grids(df)], stats.WOCHENTAGE, messtage)

    fb = stats.full_by(df, now)
    if not fb.empty:
        seen = fb[(fb[["wt_voll", "sa_voll", "so_voll"]].sum(axis=1) > 0) | fb["heute"].notna()]
        seen = seen.assign(oft=seen["wt_voll"] + seen["sa_voll"] + seen["so_voll"], name=seen["id"].map(names))
        seen = seen.sort_values(["oft", "heute", "name"], ascending=[False, True, True])
    if fb.empty or seen.empty:
        blocks["vollab"] = "_Noch kein Parkhaus war voll._"
    else:
        blocks["vollab"] = table(
            [(r.name, clock(r.heute), _full_cell(r.wt_tage, r.wt_voll, r.wt_ab), _full_cell(r.sa_tage, r.sa_voll, r.sa_ab),
              _full_cell(r.so_tage, r.so_voll, r.so_ab)) for r in seen.itertuples()],
            ["Parkhaus", "heute voll ab", "Mo–Fr voll", "Samstag voll", "Sonntag voll"], "lrrrr",
        )

    # --- Ereignisse -----------------------------------------------------------
    typ = stats.featured_event(events, now)
    name = EVENT_TYPES[typ][0]
    # Der Weihnachtsmarkt dauert Wochen: Dort ist der Samstag interessant. Karneval zählt mit allen Tagen.
    weekday = 5 if typ == 15 else None
    on_label = "Samstage mit Weihnachtsmarkt" if typ == 15 else f"Tage mit {name}"
    off_label = "Samstage ohne" if typ == 15 else "gleiche Wochentage ohne"
    charts.event_card(img / "ereignis.svg", f"{name} in der Innenstadt", on_label, off_label,
                      stats.event_curve(df, events, typ, weekday), messtage)
    eff = stats.event_effect(df, events, now)
    blocks["ereignisse"] = (
        table([(r.name, r.tage, pct(r.spitze), r.vergleichstage, pct(r.vergleich),
                f"{'+' if r.spitze >= r.vergleich else '−'}{de(abs(r.spitze - r.vergleich) * 100)} Punkte"
                if not math.isnan(r.spitze - r.vergleich) else "–") for r in eff.itertuples()],
              ["Ereignis", "Tage", "Ø Tagesspitze", "Vergleichstage", "Ø Tagesspitze ohne", "Unterschied"], "lrrrrr")
        if len(eff) else "_Noch keine Ereignisse erfasst._"
    )
    ahead = events[events["end"] >= store.fmt_ts(now)].sort_values("start").head(10) if len(events) else events
    lines = []
    for e in ahead.itertuples():
        a, b = (pd.Timestamp(t).tz_convert(TZ) for t in (e.start, e.end))
        span = (f"{stats.WOCHENTAGE[a.weekday()]} {a.day}.{a.month}., {a:%H:%M}–{b:%H:%M} Uhr" if a.date() == b.date()
                else f"{a.day}.{a.month}. bis {b.day}.{b.month}.")
        lines.append((span, EVENT_TYPES[e.typ][0], e.name))
    blocks["termine"] = table(lines, ["Wann", "Art", "Eintrag im Verkehrskalender"], "lll") if lines else "_Keine Einträge._"

    # --- Verlauf --------------------------------------------------------------
    d = stats.daily(c)
    charts.daily_card(d, img / "verlauf.svg", kurz, stats.WOCHENTAGE)
    rows = []
    for r in d.tail(14).iloc[::-1].itertuples():
        t = pd.Timestamp(r.datum)
        rows.append((f"{stats.WOCHENTAGE[t.weekday()]} {t.day}.{t.month}.", pct(r.occ), pct(r.spitze),
                     f"{int(r.spitze_h)}–{int(r.spitze_h) + 1} Uhr", int(r.voll_max), de(int(r.abrufe))))
    blocks["verlauf"] = (table(rows, ["Tag", "Ø belegt", "Spitze", "vollste Stunde", "volle Parkhäuser (max.)", "Abrufe"], "lrrrrr")
                         if rows else "_Noch keine Daten._")

    readme = root() / "README.md"
    text = readme.read_text(encoding="utf-8")
    for key, body in blocks.items():
        text = replace_block(text, key, body)
    readme.write_text(text, encoding="utf-8")
