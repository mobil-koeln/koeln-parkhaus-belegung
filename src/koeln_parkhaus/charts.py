"""Grafiken für die README als handgeschriebene SVG-Karten im dunklen Kartenstil.

Jede Grafik ist eine abgerundete dunkle Karte mit Kopfzeile, großen Kennzahlen und dem Diagramm bzw. der
Karte darunter. Der Stil ist derselbe wie in mobil-koeln/kvb-rad-analyse.
"""

from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
import pandas as pd
import shapely

from . import geo
from .config import ROT

# Kartenstil, abgestimmt auf die Karten in messeb/bvb-forecast; Akzent ist Rot statt Gelb.
CARD, BORDER, PANEL = "#161B22", "#30363D", "#2A3038"
TEXT, TEXT2, MUTED, FAINT = "#FFFFFF", "#C9D1D9", "#9AA4B2", "#6E7681"
AVG = "#AEB7C2"
ROT_DUNKEL = "#B3172B"
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
LAT0 = 50.94
KX = math.cos(math.radians(LAT0))  # Längengrade sind in Köln kürzer als Breitengrade

_BASE = np.array([0x2A, 0x30, 0x38])  # „keine“: dunkles Panel-Grau der Karten
LINE = "#4A525C"     # Grenzen der Stadtteile auf dunklem Grund
_RED = np.array([int(ROT[i:i + 2], 16) for i in (1, 3, 5)])


# --- Grundbausteine -------------------------------------------------------------------------------

def de(x: float | None, nd: int = 0) -> str:
    """Deutsche Zahlenschreibweise: 12.345,6"""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def ramp(t: float) -> str:
    """Dunkelgrau (0, keine) bis Rot (1, die meisten)."""
    t = min(max(float(t), 0.0), 1.0)
    r, g, b = np.rint(_BASE + (_RED - _BASE) * t).astype(int)
    return f"#{r:02X}{g:02X}{b:02X}"


def _text(x, y, s, size, fill, weight="normal", anchor="start", spacing=0.0, extra="") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}"{extra}>{escape(str(s))}</text>')


def _open(w: int, h: int, label: str) -> list[str]:
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">',
            f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{CARD}" stroke="{BORDER}"/>']


def _header(out: list[str], w: int, title: str, meta: str) -> None:
    out.append(f'<rect x="24" y="21" width="4" height="17" rx="2" fill="{ROT}"/>')
    out.append(_text(36, 35, title.upper(), 13, TEXT, "700", spacing=1.4))
    if meta:
        out.append(_text(w - 24, 35, meta.upper(), 11.5, MUTED, "600", "end", 1.1))


def _hero(out: list[str], x: float, value: str, label: str, size: float = 32, anchor="start",
          color: str = TEXT, y: float = 84) -> None:
    out.append(_text(x, y, value, size, color, "800", anchor))
    out.append(_text(x, y + 20, label, 12, MUTED, anchor=anchor))


def _write(out: list[str], path: Path) -> None:
    out.append("</svg>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def _nice(v: float) -> float:
    if not v or v <= 0 or math.isnan(v):
        return 1.0
    e = 10 ** math.floor(math.log10(v))
    for m in (1, 2, 2.5, 5, 10):
        if m * e >= v * 0.999:
            return m * e
    return 10 * e


def _bar(x: float, y: float, w: float, h: float, fill: str, r: float = 2.5) -> str:
    """Balken mit abgerundeter Oberkante, unten bündig an der Grundlinie."""
    if h <= 0:
        return ""
    r = min(r, h, w / 2)
    return (f'<path d="M{x:.1f},{y + h:.1f}V{y + r:.1f}Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f}'
            f'H{x + w - r:.1f}Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f}V{y + h:.1f}Z" fill="{fill}"/>')


def _empty(out: list[str], cx: float, cy: float, msg: str) -> None:
    out.append(_text(cx, cy, msg, 13, FAINT, "600", "middle"))


# --- Projektion und Pfade für Karten --------------------------------------------------------------

class _Proj:
    """Lineare Projektion lng/lat -> Pixel, passend in ein Rechteck (x0, y0, w, h)."""

    def __init__(self, bounds, x0: float, y0: float, w: float, h: float):
        minx, miny, maxx, maxy = bounds
        self.s = min(w / ((maxx - minx) * KX), h / (maxy - miny))
        self.minx, self.maxy = minx, maxy
        self.ox = x0 + (w - (maxx - minx) * KX * self.s) / 2
        self.oy = y0 + (h - (maxy - miny) * self.s) / 2

    def xy(self, lng, lat):
        return (self.ox + (np.asarray(lng) - self.minx) * KX * self.s,
                self.oy + (self.maxy - np.asarray(lat)) * self.s)


def _ring(coords, proj: _Proj) -> str:
    a = np.asarray(coords)[:, :2]
    x, y = proj.xy(a[:, 0], a[:, 1])
    pts, last = [], None
    for p in zip(np.round(x, 1), np.round(y, 1)):
        if p != last:
            pts.append(f"{p[0]:g},{p[1]:g}")
            last = p
    return "M" + " ".join(pts) + "Z" if len(pts) > 2 else ""


def _path(geom, proj: _Proj, simplify: float = 0.00012) -> str:
    g = geom.simplify(simplify, preserve_topology=True)
    out = []
    for p in getattr(g, "geoms", [g]):
        out.append(_ring(p.exterior.coords, proj))
        out.extend(_ring(r.coords, proj) for r in p.interiors)
    return "".join(out)


# --- Bausteine für Auslastung ---------------------------------------------------------------------

NO_DATA = "#1C2129"  # nicht gemessen, dunkler als „0 %“


def pct(x: float | None) -> str:
    return "–" if x is None or math.isnan(x) else f"{de(x * 100)} %"


def heat(v: float) -> str:
    return NO_DATA if math.isnan(v) else ramp(v)


def _heat_legend(out: list[str], x: float, y: float, w: float = 170, missing: bool = True) -> None:
    stops = "".join(f'<stop offset="{t:.2f}" stop-color="{ramp(t)}"/>' for t in np.linspace(0, 1, 6))
    out.append(f'<defs><linearGradient id="rampe" x1="0" x2="1" y1="0" y2="0">{stops}</linearGradient></defs>')
    out.append(_text(x, y, "leer", 11.5, MUTED))
    out.append(f'<rect x="{x + 30}" y="{y - 9}" width="{w}" height="10" rx="5" fill="url(#rampe)"/>')
    out.append(_text(x + 38 + w, y, "voll", 11.5, MUTED))
    if not missing:
        return
    out.append(f'<rect x="{x + 84 + w}" y="{y - 9}" width="10" height="10" rx="2" fill="{NO_DATA}" stroke="{LINE}"/>')
    out.append(_text(x + 100 + w, y, "nicht gemessen", 11.5, MUTED))


# --- Auf einen Blick ------------------------------------------------------------------------------

AT_W, AT_H = 800, 236


def overview_card(path: Path, stand: str, cols: list[tuple[str, str]], strip: list[tuple[str, float, str]],
                  footer_left: str, footer_right: str) -> None:
    """Vier große Kennzahlen und ein Streifen mit belegten und freien Plätzen."""
    out = _open(AT_W, AT_H, "Parkhäuser Köln auf einen Blick: " + ", ".join(f"{lab} {val}" for val, lab in cols))
    _header(out, AT_W, "Parkhäuser · Kölner Innenstadt", stand)
    cw = (AT_W - 48) / len(cols)
    for i, (value, label) in enumerate(cols):
        x = 24 + i * cw
        _hero(out, x, value, label, 34, y=90)
        if i:
            out.append(f'<line x1="{x - 18:.1f}" x2="{x - 18:.1f}" y1="60" y2="114" stroke="{PANEL}"/>')
    bx, by, bwid, bh, gap = 24, 138, AT_W - 48, 30, 3
    total = sum(s[1] for s in strip)
    out.append(f'<clipPath id="streifen"><rect x="{bx}" y="{by}" width="{bwid}" height="{bh}" rx="7"/></clipPath>')
    if total > 0:
        usable, x, labels = bwid - gap * (len(strip) - 1), bx, []
        out.append('<g clip-path="url(#streifen)">')
        for label, val, color in strip:
            w = usable * val / total
            out.append(f'<rect x="{x:.1f}" y="{by}" width="{w:.1f}" height="{bh}" fill="{color}"/>')
            if w >= 8 * len(label):
                labels.append(_text(x + w / 2, by + 20, label, 12.5, CARD if color == TEXT2 else TEXT, "700", "middle"))
            x += w + gap
        out.append("</g>")
        out.extend(labels)
    else:
        out.append(f'<rect x="{bx}" y="{by}" width="{bwid}" height="{bh}" rx="7" fill="{PANEL}"/>')
    out.append(_text(24, AT_H - 24, footer_left, 12, TEXT2))
    out.append(_text(AT_W - 24, AT_H - 24, footer_right, 12, MUTED, anchor="end"))
    _write(out, path)


# --- Karte ----------------------------------------------------------------------------------------

MAP_BOUNDS = (6.934, 50.9265, 6.9705, 50.9505)  # Innenstadt


def _spread(pts: np.ndarray, dist: float, box: tuple[float, float, float, float], steps: int = 200) -> np.ndarray:
    """Schiebt Punkte, die sich überdecken würden, gerade so weit auseinander, dass jede Nummer lesbar ist."""
    p = pts.astype(float).copy()
    x0, y0, w, h = box
    for _ in range(steps):
        moved = False
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                d = p[j] - p[i]
                n = float(np.hypot(*d))
                if n < dist - 0.01:
                    u = d / n if n > 0 else np.array([1.0, 0.0])
                    p[i] -= u * (dist - n) / 2
                    p[j] += u * (dist - n) / 2
                    moved = True
        p[:, 0] = p[:, 0].clip(x0 + dist / 2, x0 + w - dist / 2)
        p[:, 1] = p[:, 1].clip(y0 + dist / 2, y0 + h - dist / 2)
        if not moved:
            break
    return p


def map_card(path: Path, sites: pd.DataFrame, meta: str) -> None:
    """Innenstadt mit nummerierten Parkhäusern, rechts dieselben Nummern mit freien Plätzen.

    sites: name, lat, lng, free, occ – nach Auslastung sortiert, das vollste zuerst."""
    minx, miny, maxx, maxy = MAP_BOUNDS
    inside = sites[sites["lng"].between(minx, maxx) & sites["lat"].between(miny, maxy)].reset_index(drop=True)
    row_h = 21
    w, h = 800, max(540, 124 + row_h * len(inside))
    box = (18, 58, 468, h - 116)
    # Ausschnitt an das Seitenverhältnis der Kartenfläche anpassen, damit nichts verzerrt.
    cy, cx = (miny + maxy) / 2, (minx + maxx) / 2
    s = min(box[2] / ((maxx - minx) * KX), box[3] / (maxy - miny))
    half_w, half_h = box[2] / s / KX / 2, box[3] / s / 2
    view = (cx - half_w, cy - half_h, cx + half_w, cy + half_h)
    proj = _Proj(view, *box)
    out = _open(w, h, "Auslastung der Parkhäuser in der Innenstadt: " + ", ".join(
        f"{r.name_} {pct(r.occ)}" for r in inside.rename(columns={"name": "name_"}).itertuples()))
    _header(out, w, "Wo ist noch Platz", meta)
    out.append(f'<clipPath id="karte"><rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" rx="10"/></clipPath>')
    out.append('<g clip-path="url(#karte)">')
    out.append(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" fill="{NO_DATA}"/>')
    props, geoms = geo.load()
    window = shapely.box(*view)
    for name, g in zip(props["name"], geoms):
        part = g.intersection(window)
        if part.is_empty or part.area == 0:
            continue
        polys = [p for p in getattr(part, "geoms", [part]) if p.geom_type == "Polygon"]
        for p in polys:
            out.append(f'<path d="{_path(p, proj, 0.00002)}" fill="{NO_DATA}" stroke="{LINE}" stroke-width="1"/>')
        big = max(polys, key=lambda p: p.area)
        if big.area > window.area * 0.05:
            c = big.representative_point()
            x, y = (float(v) for v in proj.xy(c.x, c.y))
            out.append(_text(x, y, name, 11, FAINT, "600", "middle"))
    if len(inside):
        x, y = proj.xy(inside["lng"].to_numpy(), inside["lat"].to_numpy())
        pts = _spread(np.column_stack([x, y]), 22, box)
        for i, ((px, py), occ) in enumerate(zip(pts, inside["occ"])):
            out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="10" fill="{ramp(occ)}" stroke="{TEXT2}" stroke-width="1"/>')
            out.append(_text(px, py + 3.8, i + 1, 10.5, TEXT, "700", "middle"))
    else:
        _empty(out, box[0] + box[2] / 2, box[1] + box[3] / 2, "Noch keine Daten")
    out.append("</g>")
    _heat_legend(out, 24, h - 24, missing=False)

    x0, x1 = 512, 776
    out.append(_text(x0, 72, "PARKHAUS", 11, MUTED, "700", spacing=1.1))
    out.append(_text(x1 - 62, 72, "FREI", 11, MUTED, "700", "end", 1.1))
    out.append(_text(x1, 72, "BELEGT", 11, MUTED, "700", "end", 1.1))
    for i, r in enumerate(inside.itertuples(index=False)):
        y = 94 + i * row_h
        out.append(f'<circle cx="{x0 + 8}" cy="{y - 4}" r="8" fill="{ramp(r.occ)}" stroke="{LINE}"/>')
        out.append(_text(x0 + 8, y - 0.5, i + 1, 9.5, TEXT, "700", "middle"))
        label = r.name if len(r.name) <= 23 else r.name[:22].rstrip() + "…"
        out.append(_text(x0 + 24, y, label, 12, TEXT2))
        out.append(_text(x1 - 62, y, de(int(r.free)), 12, TEXT, "700", "end"))
        out.append(_text(x1, y, pct(r.occ), 12, MUTED, anchor="end"))
    _write(out, path)


# --- Stunden --------------------------------------------------------------------------------------

HOUR_W = 800
_ROW_H, _ROW_Y0 = 142, 58


def hourly_stack(path: Path, rows: list[dict], meta: str, avg_label: str, footer: str) -> None:
    """Mehrere Kennzahlen je Stunde untereinander auf einer gemeinsamen Stundenachse.

    rows: dicts mit title, value, label, side, today, avg (je 24 Werte), top (Achsenende oder None), unit.
    Heute als rote Balken, Ø der Vortage als helle Marke."""
    h_total = _ROW_Y0 + _ROW_H * len(rows) + 62
    out = _open(HOUR_W, h_total, "Wann wird es voll: " + ", ".join(f"{r['title']} {r['value']}" for r in rows))
    _header(out, HOUR_W, "Wann wird es voll", meta)
    x0, x1 = 286, HOUR_W - 24
    step = (x1 - x0) / 24
    bw = step - 4
    for k, r in enumerate(rows):
        top_y = _ROW_Y0 + k * _ROW_H
        if k:
            out.append(f'<line x1="24" x2="{HOUR_W - 24}" y1="{top_y:.1f}" y2="{top_y:.1f}" stroke="{PANEL}"/>')
        out.append(_text(24, top_y + 32, r["title"].upper(), 12, MUTED, "700", spacing=1.1))
        out.append(_text(24, top_y + 72, r["value"], 30, TEXT, "800"))
        out.append(_text(24, top_y + 93, r["label"], 12, MUTED))
        out.append(_text(24, top_y + 114, r["side"], 12, TEXT2))
        today = pd.Series(r["today"]).reindex(range(24)).astype(float)
        avg = pd.Series(r["avg"]).reindex(range(24)).astype(float)
        y0, y1 = top_y + 22, top_y + _ROW_H - 16
        biggest = max([v for v in [*today, *avg] if not math.isnan(v)] + [0.0])
        top = r.get("top") or max(_nice(biggest), 2)
        for frac in (0, 0.5, 1):
            y = y1 - (y1 - y0) * frac
            out.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{PANEL}" stroke-width="1"/>')
            tick = top * frac
            out.append(_text(x0 - 8, y + 4, de(tick, 0 if float(tick).is_integer() else 1) + r.get("unit", ""),
                             11, MUTED, anchor="end"))
        for hh in range(24):
            bx = x0 + hh * step + 2
            if today.iloc[hh] > 0:
                bh = (y1 - y0) * min(today.iloc[hh] / top, 1)
                out.append(_bar(bx, y1 - bh, bw, bh, ROT))
            if avg.iloc[hh] > 0:
                ay = y1 - (y1 - y0) * min(avg.iloc[hh] / top, 1)
                out.append(f'<line x1="{bx - 1:.1f}" x2="{bx + bw + 1:.1f}" y1="{ay:.1f}" y2="{ay:.1f}" '
                           f'stroke="{AVG}" stroke-width="2" stroke-linecap="round"/>')
        if today.isna().all() and avg.isna().all():
            _empty(out, (x0 + x1) / 2, (y0 + y1) / 2 + 4, "Noch keine Daten")
    axis_y = _ROW_Y0 + _ROW_H * len(rows) + 2
    for hh in range(0, 24, 3):
        out.append(_text(x0 + (hh + 0.5) * step, axis_y, f"{hh}", 11, MUTED, anchor="middle"))
    out.append(_text(x1, axis_y, "Uhr", 11, FAINT, anchor="end"))
    ly = h_total - 20
    out.append(f'<rect x="24" y="{ly - 9}" width="10" height="10" rx="2" fill="{ROT}"/>')
    out.append(_text(40, ly, "heute", 11.5, TEXT2))
    out.append(f'<line x1="92" x2="106" y1="{ly - 4}" y2="{ly - 4}" stroke="{AVG}" stroke-width="2" stroke-linecap="round"/>')
    out.append(_text(112, ly, avg_label, 11.5, TEXT2))
    out.append(_text(HOUR_W - 24, ly, footer, 11.5, FAINT, anchor="end"))
    _write(out, path)


# --- Wochenmuster ---------------------------------------------------------------------------------

def week_card(path: Path, grid: np.ndarray, weekdays: list[str], meta: str) -> None:
    """Heatmap Wochentag × Stunde für alle Parkhäuser der Innenstadt zusammen."""
    w, h = 800, 400
    known = not np.isnan(grid).all()
    label, value = "Noch keine Daten", "–"
    if known:
        d, hh = np.unravel_index(int(np.nanargmax(grid)), grid.shape)
        value, label = f"{weekdays[d]} {hh}–{hh + 1} Uhr", f"vollste Stunde · {pct(float(grid[d, hh]))} belegt"
    out = _open(w, h, f"Auslastung je Wochentag und Stunde: {value}, {label}")
    _header(out, w, "Das Wochenmuster", meta)
    _hero(out, 24, value, label, 28)
    x0, y0, ch = 56, 128, 28
    cw = (w - 24 - x0) / 24
    for d in range(7):
        out.append(_text(24, y0 + d * ch + 18, weekdays[d], 12, TEXT2, "600"))
        for hh in range(24):
            v = float(grid[d, hh])
            out.append(f'<rect x="{x0 + hh * cw + 1:.1f}" y="{y0 + d * ch + 1}" width="{cw - 2:.1f}" height="{ch - 2}" '
                       f'rx="3" fill="{heat(v)}"/>')
            if not math.isnan(v):
                out.append(_text(x0 + (hh + 0.5) * cw, y0 + d * ch + 18, de(v * 100), 10.5, TEXT, "600", "middle"))
    for hh in range(0, 24, 3):
        out.append(_text(x0 + (hh + 0.5) * cw, y0 + 7 * ch + 16, hh, 11, MUTED, anchor="middle"))
    out.append(_text(w - 24, y0 + 7 * ch + 16, "Uhr", 11, FAINT, anchor="end"))
    _heat_legend(out, 24, h - 20)
    out.append(_text(w - 24, h - 20, "Zahlen: Ø Auslastung in Prozent", 11.5, FAINT, anchor="end"))
    _write(out, path)


def site_weeks_card(path: Path, sites: list[tuple[str, float, np.ndarray]], weekdays: list[str], meta: str) -> None:
    """Kleine Heatmaps Wochentag × Stunde, eine je Parkhaus."""
    cols, w = 4, 800
    gap, cell_h = 20, 8
    pw = (w - 48 - gap * (cols - 1)) / cols
    ph = 7 * cell_h + 58
    rows = max(math.ceil(len(sites) / cols), 1)
    h = 62 + rows * ph + 40
    out = _open(w, h, "Wochenmuster je Parkhaus: " + ", ".join(f"{n} Ø {pct(m)}" for n, m, _ in sites))
    _header(out, w, "Wochenmuster je Parkhaus", meta)
    cw = (pw - 18) / 24
    for k, (name, mean, grid) in enumerate(sites):
        px, py = 24 + (k % cols) * (pw + gap), 62 + (k // cols) * ph
        short = name if len(name) <= 19 else name[:18].rstrip() + "…"
        out.append(_text(px, py + 12, short, 11.5, TEXT, "700"))
        out.append(_text(px + pw, py + 12, f"Ø {pct(mean)}", 11, MUTED, anchor="end"))
        for d in range(7):
            if d in (0, 5):
                out.append(_text(px, py + 27 + d * cell_h, weekdays[d], 8.5, MUTED))
            for hh in range(24):
                out.append(f'<rect x="{px + 18 + hh * cw:.1f}" y="{py + 20 + d * cell_h}" width="{cw - 0.6:.1f}" '
                           f'height="{cell_h - 0.8}" fill="{heat(float(grid[d, hh]))}"/>')
        for hh in (0, 6, 12, 18):
            out.append(_text(px + 18 + (hh + 0.5) * cw, py + 20 + 7 * cell_h + 10, hh, 8.5, MUTED, anchor="middle"))
    if not sites:
        _empty(out, w / 2, 62 + ph / 2, "Noch keine Daten")
    _heat_legend(out, 24, h - 18)
    _write(out, path)


# --- Ereignisse -----------------------------------------------------------------------------------

def event_card(path: Path, title: str, on_label: str, off_label: str, curve: dict, meta: str) -> None:
    """Auslastung je Stunde an Ereignistagen (rot) gegen gleiche Wochentage ohne Ereignis (grau)."""
    w, h = 800, 360
    on, off = curve["on"], curve["off"]
    has_on, has_off = bool(on.notna().any()), bool(off.notna().any())
    value = pct(float(on.max())) if has_on else "–"
    ref = pct(float(off.max())) if has_off else "–"
    out = _open(w, h, f"{title}: Spitze {value} an {on_label}, {ref} an {off_label}")
    _header(out, w, title, meta)

    def days(n: int) -> str:
        return f"{n} {'Tag' if n == 1 else 'Tage'}"

    _hero(out, 24, value, f"Spitze · {on_label} ({days(curve['on_days'])})", 30, color=ROT if has_on else TEXT)
    _hero(out, 412, ref, f"Spitze · {off_label} ({days(curve['off_days'])})", 30, color=TEXT2)
    x0, x1, y0, y1 = 60, w - 24, 138, 292
    for frac in (0, 0.5, 1):
        y = y1 - (y1 - y0) * frac
        out.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{PANEL}" stroke-width="1"/>')
        out.append(_text(x0 - 8, y + 4, f"{int(frac * 100)} %", 11, MUTED, anchor="end"))
    step = (x1 - x0) / 24
    for s, color, width in ((off, AVG, 2), (on, ROT, 3)):
        run: list[str] = []
        for hh in range(25):
            v = float(s.iloc[hh]) if hh < 24 else float("nan")
            if not math.isnan(v):
                run.append(f"{x0 + (hh + 0.5) * step:.1f},{y1 - (y1 - y0) * v:.1f}")
            elif run:
                if len(run) == 1:
                    cx, cy = run[0].split(",")
                    out.append(f'<circle cx="{cx}" cy="{cy}" r="{width + 1}" fill="{color}"/>')
                else:
                    out.append(f'<polyline points="{" ".join(run)}" fill="none" stroke="{color}" '
                               f'stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>')
                run = []
    if not has_on and not has_off:
        _empty(out, (x0 + x1) / 2, (y0 + y1) / 2 + 4, "Noch keine Daten")
    for hh in range(0, 24, 3):
        out.append(_text(x0 + (hh + 0.5) * step, y1 + 18, hh, 11, MUTED, anchor="middle"))
    out.append(_text(x1, y1 + 18, "Uhr", 11, FAINT, anchor="end"))
    ly = h - 18
    out.append(f'<line x1="24" x2="40" y1="{ly - 4}" y2="{ly - 4}" stroke="{ROT}" stroke-width="3" stroke-linecap="round"/>')
    out.append(_text(46, ly, on_label, 11.5, TEXT2))
    out.append(f'<line x1="412" x2="428" y1="{ly - 4}" y2="{ly - 4}" stroke="{AVG}" stroke-width="2" stroke-linecap="round"/>')
    out.append(_text(434, ly, off_label, 11.5, TEXT2))
    _write(out, path)


# --- Verlauf --------------------------------------------------------------------------------------

DAY_W, DAY_H = 800, 304


def daily_card(daily: pd.DataFrame, path: Path, meta: str, weekdays: list[str]) -> None:
    """Höchste Auslastung je Kalendertag, höchstens 90 Tage; der laufende Tag hell."""
    d = daily.tail(90).reset_index(drop=True)
    n = len(d)
    out = _open(DAY_W, DAY_H, f"Tagesspitzen der Auslastung an {n} Tagen")
    _header(out, DAY_W, "Tagesspitzen", meta)
    _hero(out, 24, pct(float(d["spitze"].mean())) if n else "–", f"Ø Tagesspitze an {n} {'Tag' if n == 1 else 'Tagen'}")
    _hero(out, 300, pct(float(d["occ"].mean())) if n else "–", "Ø Auslastung")
    if n:
        best = d.loc[d["spitze"].idxmax()]
        bd = pd.Timestamp(best["datum"])
        _hero(out, DAY_W - 24, f"{weekdays[bd.weekday()]} {bd.day}.{bd.month}.",
              f"vollster Tag · {pct(float(best['spitze']))} um {int(best['spitze_h'])} Uhr", 22, "end", TEXT2)
    x0, x1, y0, y1 = 60, DAY_W - 24, 138, 246
    for frac in (0, 0.5, 1):
        y = y1 - (y1 - y0) * frac
        out.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{PANEL}" stroke-width="1"/>')
        out.append(_text(x0 - 8, y + 4, f"{int(frac * 100)} %", 11, MUTED, anchor="end"))
    if n:
        step = (x1 - x0) / max(n, 14)
        bw = max(step - 3, 1.5)
        every = max(1, math.ceil(n / 10))
        for i, row in d.iterrows():
            bx = x0 + i * step + (step - bw) / 2
            bh = (y1 - y0) * float(row["spitze"])
            out.append(_bar(bx, y1 - bh, bw, bh, ROT if i == n - 1 else ROT_DUNKEL))
            if (n - 1 - i) % every == 0:
                t = pd.Timestamp(row["datum"])
                out.append(_text(bx + bw / 2, y1 + 17, f"{t.day}.{t.month}.", 11, MUTED, anchor="middle"))
    else:
        _empty(out, (x0 + x1) / 2, (y0 + y1) / 2 + 4, "Noch keine Daten")
    out.append(_text(24, DAY_H - 14, "Höchstens die letzten 90 Tage; der letzte Balken (hellrot) ist der laufende Tag.", 11.5, FAINT))
    _write(out, path)
