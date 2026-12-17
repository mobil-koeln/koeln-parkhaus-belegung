"""Social-Preview-Bild für GitHub (1280 × 640 px)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

from . import geo, stats  # noqa: E402
from .charts import CARD, KX, LINE, MAP_BOUNDS, MUTED, PANEL, TEXT, TEXT2  # noqa: E402
from .config import ROT, root  # noqa: E402

W, H = 1280, 640
ROT_CMAP = LinearSegmentedColormap.from_list("grau_rot", [PANEL, ROT])  # wie die Karten in der README


def build(path: Path | None = None) -> Path:
    path = path or root() / "docs" / "social.png"
    cur = stats.current(stats.load())
    cur = cur[cur["gut"]]
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=CARD)

    bar = fig.add_axes([0, 0, 0.012, 1])  # roter Balken links
    bar.set_axis_off()
    bar.add_patch(plt.Rectangle((0, 0), 1, 1, color=ROT, transform=bar.transAxes))

    # Textblock kompakt und vertikal mittig: GitHub schneidet das Bild oben und unten ab.
    x, top = 0.06, 0.75
    fig.text(x, top, "Parkhaus-Belegung", fontsize=40, fontweight="bold", color=TEXT, va="top")
    fig.text(x, top - 0.105, "Köln", fontsize=40, fontweight="bold", color=ROT, va="top")
    for text, color, dy in [
        ("Wann sind die Parkhäuser wirklich voll?", TEXT2, 0.0),
        ("Die Historie zu den Live-Daten.", TEXT2, 0.048),
        ("Offene Daten · alle 10 Minuten", MUTED, 0.115),
    ]:
        fig.text(x, top - 0.26 - dy, text, fontsize=17, color=color, va="top")
    fig.text(x, 0.235, "github.com/mobil-koeln/koeln-parkhaus-belegung", fontsize=13, color=MUTED, va="bottom")

    ax = fig.add_axes([0.56, 0.1, 0.41, 0.8])
    ax.set_axis_off()
    ax.set_aspect(1 / KX)
    _, geoms = geo.load()
    for g in geoms:
        for p in getattr(g, "geoms", [g]):
            ring = np.asarray(p.exterior.coords)
            ax.plot(ring[:, 0], ring[:, 1], color=LINE, linewidth=1.2)
    ax.scatter(cur["lng"], cur["lat"], s=cur["total"].astype(float) * 1.1, c=cur["occ"], cmap=ROT_CMAP, vmin=0, vmax=1,
               edgecolors=TEXT2, linewidths=1.2, alpha=0.95, zorder=3)
    ax.set_xlim(MAP_BOUNDS[0], MAP_BOUNDS[2])
    ax.set_ylim(MAP_BOUNDS[1], MAP_BOUNDS[3])

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, format="png", dpi=100, facecolor=CARD)
    plt.close(fig)
    return path
