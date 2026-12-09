"""TEMPORARY colexification coder.

CLICS4 extraction and cleaning belongs to the main pipeline (main.ipynb).
This module only exists so the analysis modules can run before that output is
ready. It reproduces the coding used in the Stage I appendix:

- a language scores 1 for a pair if both concepts share an identical form
  (segments with spaces, morpheme boundaries and underscores removed;
  one-segment forms dropped);
- duplicate CLICS entries are collapsed to one row per Glottocode
  (colexified if at least half of its entries are).

Once the cleaned table exists, replace ``code_pairs`` with a loader for it.
The analysis modules only need the columns listed in OUTPUT_COLUMNS.
"""
from __future__ import annotations

import pandas as pd

CLICS_BASE = "https://raw.githubusercontent.com/clics/clics4/v1.0/cldf/"

TARGET_PAIRS = [("HAND", "ARM"), ("FINGER", "TOE"), ("FOOT", "LEG")]
CONTROL_PAIRS = [("MOUTH", "LIP"), ("NECK", "THROAT")]

OUTPUT_COLUMNS = [
    "pair", "Glottocode", "Name", "Family", "Macroarea",
    "Latitude", "Longitude", "colexified",
]


def load_clics(base: str = CLICS_BASE):
    languages = pd.read_csv(base + "languages.csv", dtype={"ID": str})
    concepts = pd.read_csv(base + "concepts.csv.zip", compression="zip", dtype={"ID": str})
    forms = pd.read_csv(
        base + "forms.csv.zip",
        compression="zip",
        usecols=["Language_ID", "Parameter_ID", "Form", "Segments"],
        dtype=str,
    )
    return languages, concepts, forms


def code_pairs(languages, concepts, forms, pairs=None) -> pd.DataFrame:
    """Long table: one row per (pair, language) with a 0/1 ``colexified`` column."""
    if pairs is None:
        pairs = TARGET_PAIRS + CONTROL_PAIRS
    needed = {c for p in pairs for c in p}
    f = forms.merge(
        concepts[["ID", "Concepticon_Gloss"]], left_on="Parameter_ID", right_on="ID"
    )
    f = f[f.Concepticon_Gloss.isin(needed)].copy()
    f["key"] = f.Segments.fillna(f.Form).astype(str).str.replace(r"[ +_]", "", regex=True)
    f = f[f.key.str.len() > 1]

    lang = languages.set_index("ID")[
        ["Glottocode", "Name", "Family", "Macroarea", "Latitude", "Longitude"]
    ]
    out = []
    for a, b in pairs:
        s = (
            f[f.Concepticon_Gloss.isin([a, b])]
            .groupby(["Language_ID", "Concepticon_Gloss"])
            .key.apply(set)
            .unstack()
            .dropna()
        )
        s["colexified"] = s.apply(lambda r: len(r[a] & r[b]) > 0, axis=1).astype(int)
        s = s[["colexified"]].join(lang)
        per_lang = (
            s.groupby("Glottocode")
            .agg(
                colexified=("colexified", "mean"),
                Name=("Name", "first"),
                Family=("Family", "first"),
                Macroarea=("Macroarea", "first"),
                Latitude=("Latitude", "mean"),
                Longitude=("Longitude", "mean"),
            )
            .reset_index()
        )
        per_lang["colexified"] = (per_lang.colexified >= 0.5).astype(int)
        per_lang["Family"] = per_lang.Family.fillna(per_lang.Glottocode)  # isolates
        per_lang["pair"] = f"{a}/{b}"
        out.append(per_lang)
    return pd.concat(out, ignore_index=True)[OUTPUT_COLUMNS]
