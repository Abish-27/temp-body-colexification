from __future__ import annotations

from pathlib import Path

import pandas as pd

DPLACE_COMMIT = "d82fbb6e955d3b33317b80ddc49455fe8a8b1b68"
DPLACE_BASE = (
    "https://raw.githubusercontent.com/D-PLACE/dplace-cldf/"
    f"{DPLACE_COMMIT}/cldf/"
)
TEMPERATURE_VAR = "AnnualMeanTemperature"

REPO_ROOT = Path(__file__).resolve().parent.parent
CACHE = REPO_ROOT / "data" / "dplace_temperature.csv"


def load_temperature(base: str = DPLACE_BASE, cache: Path | None = CACHE) -> pd.DataFrame:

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


    if temperature is None:
        temperature = load_temperature()
    out = df.merge(temperature[["Glottocode", "temp"]], on="Glottocode", how="inner")
    out["t10"] = out["temp"] / 10
    return out


def coverage_report(df: pd.DataFrame, temperature: pd.DataFrame | None = None) -> dict:
    merged = merge_temperature(df, temperature)
    return {
        "languages_before": df.Glottocode.nunique(),
        "languages_after": merged.Glottocode.nunique(),
        "families_after": merged.Family.nunique() if "Family" in merged else None,
    }
