from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

BROWN_WALS = pd.DataFrame(
    {
        "band": ["low", "high"],
        "identity": [170, 60],
        "differentiation": [158, 232],
    }
).assign(n=lambda d: d.identity + d.differentiation, pct=lambda d: d.identity / d.n)


def brown_band(latitude: pd.Series) -> pd.Series:
    low = (latitude < 36) & (latitude > -10)
    return pd.Series(np.where(low, "low", "high"), index=latitude.index)


def wilson_ci(k, n, z: float = 1.96):
    k = np.asarray(k, dtype=float)
    n = np.asarray(n, dtype=float)
    p = k / n
    den = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / den
    half = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / den
    return centre - half, centre + half


def band_table(df: pd.DataFrame, outcome: str = "colexified") -> pd.DataFrame:


    d = df.dropna(subset=["Latitude"]).copy()
    d["band"] = brown_band(d.Latitude)
    ours = d.groupby("band")[outcome].agg(identity="sum", n="count").reset_index()
    rows = []
    for source, t in [("Brown (2013), WALS", BROWN_WALS), ("CLICS4", ours)]:
        for _, r in t.set_index("band").loc[["low", "high"]].reset_index().iterrows():
            lo, hi = wilson_ci(r.identity, r.n)
            rows.append(
                {
                    "source": source,
                    "band": r.band,
                    "identity": int(r.identity),
                    "n": int(r.n),
                    "pct": r.identity / r.n,
                    "ci_low": float(lo),
                    "ci_high": float(hi),
                }
            )
    return pd.DataFrame(rows)


def naive_latitude_test(df: pd.DataFrame, outcome: str = "colexified") -> dict:
    d = df.dropna(subset=["Latitude"]).copy()
    d["abslat10"] = d.Latitude.abs() / 10
    m = smf.logit(f"{outcome} ~ abslat10", data=d).fit(disp=0)
    lo, hi = np.exp(m.conf_int().loc["abslat10"])
    return {
        "model": "logit, no family control",
        "n_languages": len(d),
        "OR_per_10deg": float(np.exp(m.params["abslat10"])),
        "ci_low": float(lo),
        "ci_high": float(hi),
        "p": float(m.pvalues["abslat10"]),
    }


def clustered_latitude_test(df: pd.DataFrame, outcome: str = "colexified") -> dict:
    d = df.dropna(subset=["Latitude", "Family"]).copy()
    d["abslat10"] = d.Latitude.abs() / 10
    groups = pd.factorize(d.Family)[0]
    m = smf.gee(
        f"{outcome} ~ abslat10",
        groups=groups,
        data=d,
        family=sm.families.Binomial(),
        cov_struct=sm.cov_struct.Exchangeable(),
    ).fit()
    lo, hi = np.exp(m.conf_int().loc["abslat10"])
    return {
        "model": "GEE clustered by family",
        "n_languages": len(d),
        "n_families": d.Family.nunique(),
        "OR_per_10deg": float(np.exp(m.params["abslat10"])),
        "ci_low": float(lo),
        "ci_high": float(hi),
        "p": float(m.pvalues["abslat10"]),
    }


def replication_summary(df: pd.DataFrame, outcome: str = "colexified") -> pd.DataFrame:
    return pd.DataFrame(
        [naive_latitude_test(df, outcome), clustered_latitude_test(df, outcome)]
    ).set_index("model")
