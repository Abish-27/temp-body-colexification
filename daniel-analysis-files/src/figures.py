"""Figure 1: latitude and HAND=ARM colexification (Brown vs. CLICS4)."""
from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd

COLOURS = {"Brown (2013), WALS": "#2F5F8F", "CLICS4": "#C8641E"}
LABELS = {"Brown (2013), WALS": "Brown (2013), WALS", "CLICS4": "CLICS4 (our reanalysis)"}


def figure1_latitude(bands: pd.DataFrame, path=None, ax=None):
    """Slope chart of % HAND=ARM in Brown's two latitude bands, for both sources.

    ``bands`` is the output of ``brown_replication.band_table``.
    Whiskers are 95% Wilson intervals (languages treated as independent,
    as in Brown's analysis).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(7, 5.2))
    else:
        fig = ax.figure
    x = {"low": 0, "high": 1}
    for source, g in bands.groupby("source", sort=False):
        g = g.set_index("band").loc[["low", "high"]]
        c = COLOURS.get(source, "0.3")
        xs = [x[b] for b in g.index]
        ys = g.pct * 100
        ax.plot(xs, ys, color=c, lw=2.5, marker="o", ms=8, zorder=3)
        ax.errorbar(
            xs, ys,
            yerr=[ys - g.ci_low * 100, g.ci_high * 100 - ys],
            fmt="none", ecolor=c, capsize=5, lw=1.5, zorder=2,
        )
        for xi, yi in zip(xs, ys):
            ha, dx = ("right", -0.06) if xi == 0 else ("left", 0.06)
            ax.text(xi + dx, yi, f"{yi:.0f}%", color=c, ha=ha, va="center",
                    fontsize=11, fontweight="bold")
        n_total = int(g.n.sum())
        ax.text(1.22, ys.iloc[-1], f"{LABELS.get(source, source)}\n{n_total} languages",
                color=c, va="center", fontsize=10)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Near the equator\n(36°N to 10°S)", "Higher latitudes"])
    ax.set_xlim(-0.35, 1.9)
    ax.set_ylim(0, 70)
    ax.set_ylabel("One word for HAND and ARM (% of languages)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    if path is not None:
        fig.savefig(path, dpi=200, bbox_inches="tight")
    return fig, ax
