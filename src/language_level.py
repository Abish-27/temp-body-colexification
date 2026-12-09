# Written by: Daniel Park
"""Turn Abish's variety-level export into one row per language (Glottocode).

CLICS4 can list several varieties (word lists) under one Glottocode. Counting
each variety would let a well-documented language count several times, so the
replication and the robustness checks use one row per Glottocode per pair.

Rule: a language is coded 1 (colexified) when at least half of its varieties
are coded 1. With tie_value=0, an exact 50/50 split is coded 0 instead.
"""
import pandas as pd


def one_row_per_language(df, tie_value=1):
    """Collapse Abish's export to one row per Glottocode per pair.

    Input columns (from main.ipynb): Pair, Glottocode, Colexified, Family_Cluster,
    Latitude, Longitude, and optionally Temperature_C.
    Output columns: pair, Glottocode, colexified, Family, Latitude, Longitude, temp.
    """
    d = df.dropna(subset=["Glottocode", "Family_Cluster"])
    agg = {
        "share": ("Colexified", "mean"),
        "varieties": ("Colexified", "size"),
        "Family": ("Family_Cluster", "first"),
        "Latitude": ("Latitude", "mean"),
        "Longitude": ("Longitude", "mean"),
    }
    if "Temperature_C" in d.columns:
        agg["temp"] = ("Temperature_C", "first")  # one temperature per Glottocode
    out = d.groupby(["Pair", "Glottocode"], as_index=False).agg(**agg)
    out = out.rename(columns={"Pair": "pair"})

    if tie_value == 1:
        out["colexified"] = (out.share >= 0.5).astype(int)
    else:
        out["colexified"] = (out.share > 0.5).astype(int)
    out["tie"] = out.share == 0.5
    return out
