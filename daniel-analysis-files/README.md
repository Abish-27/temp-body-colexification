# Does clothing shape body-part words?

COG260 project (Abish Kulkarni and Daniel Park). We reanalyse Brown's (2013) claim that languages using one word for HAND and ARM cluster near the equator because cold-climate clothing marks the wrist. We test a competing concealment account: body parts that clothing hides are named with the word of a visible neighbour or counterpart, so colder climates should show more HAND=ARM and FINGER=TOE colexification, and no change for FOOT/LEG.

## Data

- [CLICS4](https://github.com/clics/clics4) v1.0: word lists and colexifications
- [D-PLACE](https://github.com/D-PLACE/dplace-cldf), pinned commit `d82fbb6`: annual mean temperature (ecoClimate) per society

Both are read directly from GitHub; nothing needs downloading by hand.

## Layout

| Path | What | Owner |
|---|---|---|
| `main.ipynb` | CLICS4 extraction and cleaning, primary and region-adjusted GEE models, Figure 2, Table 1 | Abish |
| `daniel_analysis.ipynb` | Runs Daniel's analyses end to end | Daniel |
| `brown_replication.ipynb` | Step-by-step reproduction of the interim slide (Brown replication, Figure 1) | Daniel |
| `src/temperature.py` | D-PLACE temperature extraction and merging onto languages | Daniel |
| `src/brown_replication.py` | Brown's latitude test as he ran it, then with family clustering | Daniel |
| `src/robustness.py` | Family-level Spearman, within-family sign test, clothing-norm sensitivity | Daniel |
| `src/figures.py` | Figure 1: latitude and HAND=ARM colexification | Daniel |
| `src/interim_coding.py` | **Temporary** colexification coder (see below) | Daniel |
| `data/dplace_temperature.csv` | Cached temperatures per Glottocode (delete to rebuild) | generated |
| `data/muslim_majority_countries.csv` | **Provisional** country list, to be replaced with Pew data | Daniel |
| `figures/` | Saved figures | generated |

## How the two parts connect

The analysis functions in `src/` take one table with one row per language and pair, with these columns:

`pair, Glottocode, Name, Family, Macroarea, Latitude, Longitude, colexified`

`src/interim_coding.py` builds that table for now (identical normalized forms, one row per Glottocode, isolates as their own family). Once the cleaned CLICS4 output from `main.ipynb` exists, swap it in and rerun `daniel_analysis.ipynb`.

## Running

```bash
pip install -r requirements.txt
jupyter notebook daniel_analysis.ipynb
```

Tested with Python 3.9+.

## Open items

- Replace `data/muslim_majority_countries.csv` with Pew Research Center country-level data and cite it.
- Swap the interim coder for the cleaned CLICS4 table from `main.ipynb`.
- Coding decision for the cleaning step: the interim coder compares forms only within one source and keeps diacritics such as the length mark, so it misses some real colexifications. Example: Russian *ruka* (hand and arm) is split across two CLICS4 word lists (HAND = *kistʲ*, ARM = *rukaˑ* in one; HAND = *ruka*, no ARM in the other) and is coded 0. Pooling forms across sources per language and stripping length marks would catch it, but changes all numbers, so decide it once for the whole project.
- The GEE for MOUTH/LIP does not converge in the clothing-norm check (too few colexified languages in some groups); it is reported as missing.
