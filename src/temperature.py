# Written by: Daniel Park
"""D-PLACE temperature data and merging.

Annual mean temperature (ecoClimate, D-PLACE variable ``AnnualMeanTemperature``)
is stored per society. Several societies can share a Glottocode, so values are
averaged per Glottocode before merging onto CLICS4 languages.

D-PLACE's data.csv is about 75 MB, so the extracted temperatures are cached in
``data/dplace_temperature.csv``. Delete that file to rebuild it from source.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

# Pinned D-PLACE release (commit), so results are reproducible.
DPLACE_COMMIT = "d82fbb6e955d3b33317b80ddc49455fe8a8b1b68"
DPLACE_BASE = (
    "https://raw.githubusercontent.com/D-PLACE/dplace-cldf/"
    f"{DPLACE_COMMIT}/cldf/"
)
TEMPERATURE_VAR = "AnnualMeanTemperature"

REPO_ROOT = Path(__file__).resolve().parent.parent
CACHE = REPO_ROOT / "data" / "dplace_temperature.csv"


def load_temperature(base: str = DPLACE_BASE, cache: Path | None = CACHE) -> pd.DataFrame:
    """Return one row per Glottocode with mean annual temperature in °C.

    Columns: Glottocode, temp, n_societies.
    """
    if cache is not None and Path(cache).exists():
        return pd.read_csv(cache)

    societies = pd.read_csv(base + "societies.csv", usecols=["ID", "Glottocode"])
    data = pd.read_csv(base + "data.csv", usecols=["Soc_ID", "Var_ID", "Value"])
    temp = data[data.Var_ID == TEMPERATURE_VAR].copy()
    temp["temp"] = pd.to_numeric(temp.Value, errors="coerce")
    temp = temp.merge(societies, left_on="Soc_ID", right_on="ID")
    out = (
        temp.dropna(subset=["temp", "Glottocode"])
        .groupby("Glottocode")
        .agg(temp=("temp", "mean"), n_societies=("temp", "size"))
        .reset_index()
    )
    if cache is not None:
        Path(cache).parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(cache, index=False)
    return out


def merge_temperature(df: pd.DataFrame, temperature: pd.DataFrame | None = None) -> pd.DataFrame:
    """Add a ``temp`` column (°C) to a table with a ``Glottocode`` column.

    Languages without a D-PLACE match are dropped (inner join). Also adds
    ``t10`` = temp / 10, so model coefficients read as "per 10 °C".
    """
    if temperature is None:
        temperature = load_temperature()
    out = df.merge(temperature[["Glottocode", "temp"]], on="Glottocode", how="inner")
    out["t10"] = out["temp"] / 10
    return out


def coverage_report(df: pd.DataFrame, temperature: pd.DataFrame | None = None) -> dict:
    """How many languages and families survive the merge."""
    merged = merge_temperature(df, temperature)
    return {
        "languages_before": df.Glottocode.nunique(),
        "languages_after": merged.Glottocode.nunique(),
        "families_after": merged.Family.nunique() if "Family" in merged else None,
    }
