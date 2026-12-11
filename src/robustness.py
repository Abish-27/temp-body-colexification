from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import binomtest, spearmanr
from statsmodels.stats.multitest import multipletests

REPO_ROOT = Path(__file__).resolve().parent.parent
COUNTRY_LIST = REPO_ROOT / "data" / "muslim_majority_countries.csv"


def family_level_spearman(
    df: pd.DataFrame, outcome: str = "colexified", min_languages: int = 3
) -> dict:
    fam = (
        df.groupby("Family")
        .filter(lambda g: len(g) >= min_languages)
        .groupby("Family")
        .agg(rate=(outcome, "mean"), temp=("temp", "mean"), n=(outcome, "size"))
    )
    r = spearmanr(fam.temp, fam.rate)
    return {
        "n_families": len(fam),
        "rho": float(r[0]),
        "p": float(r[1]),
    }


def within_family_sign_test(
    df: pd.DataFrame, outcome: str = "colexified", min_languages: int = 5
) -> dict:


    signs = []
    for _, g in df.groupby("Family"):
        if len(g) >= min_languages and g[outcome].nunique() > 1 and g.temp.nunique() > 1:
            signs.append(np.sign(spearmanr(g.temp, g[outcome])[0]))
    neg = int(sum(s < 0 for s in signs))
    pos = int(sum(s > 0 for s in signs))
    p = binomtest(neg, neg + pos).pvalue if neg + pos else np.nan
    return {"families_tested": neg + pos, "negative": neg, "positive": pos, "p": float(p)}


def load_country_list(path: Path = COUNTRY_LIST) -> set:
    return set(pd.read_csv(path, comment="#").iso2)


def add_muslim_majority(df: pd.DataFrame, countries: set | None = None) -> pd.DataFrame:


    import reverse_geocoder as rg
    if countries is None:
        countries = load_country_list()
    d = df.dropna(subset=["Latitude", "Longitude"]).copy()
    hits = rg.search(list(zip(d.Latitude, d.Longitude)), mode=1, verbose=False)
    d["country"] = [h["cc"] for h in hits]
    d["muslim"] = d.country.isin(countries).astype(int)
    return d


def clothing_norm_sensitivity(df: pd.DataFrame, outcome: str = "colexified") -> dict:

    d = add_muslim_majority(df)
    if "t10" not in d:
        d["t10"] = d.temp / 10
    groups = pd.factorize(d.Family)[0]

    def fit(formula):
        try:
            m = smf.gee(
                formula,
                groups=groups,
                data=d,
                family=sm.families.Binomial(),
                cov_struct=sm.cov_struct.Exchangeable(),
            ).fit()
            return m
        except Exception:
            return None

    base, adj = fit(f"{outcome} ~ t10"), fit(f"{outcome} ~ t10 + muslim")

    def odds(m, term):
        coef = m.params.get(term, np.nan) if m is not None else np.nan
        if not np.isfinite(coef) or abs(coef) > 10:
            return np.nan, np.nan
        return float(np.exp(coef)), float(m.pvalues[term])

    or0, p0 = odds(base, "t10")
    or1, p1 = odds(adj, "t10")
    orm, pm = odds(adj, "muslim")
    return {
        "n_languages": len(d),
        "n_muslim_majority": int(d.muslim.sum()),
        "temp_OR": or0,
        "temp_p": p0,
        "temp_OR_adjusted": or1,
        "temp_p_adjusted": p1,
        "muslim_OR": orm,
        "muslim_p": pm,
    }


def language_level_gee(df: pd.DataFrame, outcome: str = "colexified") -> dict:
    d = df.dropna(subset=["temp", "Family"]).copy()
    d["t10"] = d.temp / 10
    m = smf.gee(
        f"{outcome} ~ t10",
        groups=pd.factorize(d.Family)[0],
        data=d,
        family=sm.families.Binomial(),
        cov_struct=sm.cov_struct.Exchangeable(),
    ).fit()
    coef = m.params["t10"]
    rho = float(m.cov_struct.dep_params)
    largest_family = d["Family"].value_counts().max()
    valid_rho = np.isfinite(rho) and (
        largest_family == 1 or -1 / (largest_family - 1) < rho < 1
    )
    if not np.isfinite(coef) or abs(coef) > 10 or not valid_rho:
        return {"n_languages": len(d), "n_families": d.Family.nunique(),
                "OR": np.nan, "ci_low": np.nan, "ci_high": np.nan, "p": np.nan}
    lo, hi = np.exp(m.conf_int().loc["t10"])
    return {
        "n_languages": len(d),
        "n_families": d.Family.nunique(),
        "OR": float(np.exp(coef)),
        "ci_low": float(lo),
        "ci_high": float(hi),
        "p": float(m.pvalues["t10"]),
    }


def holm_adjust(p_values: pd.Series) -> pd.Series:

    if p_values.empty:
        return p_values.copy()
    filled = p_values.fillna(1.0)
    out = pd.Series(multipletests(filled, method="holm")[1], index=p_values.index)
    out[p_values.isna()] = np.nan
    return out
