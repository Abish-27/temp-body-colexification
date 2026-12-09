# Daniel Park's analyses (COG260, with Abish Kulkarni)

Run `main.ipynb` (repo root) first, then `daniel_final_analysis.ipynb` in this folder. It reads Abish's exports in `../analysis_outputs/data/`.

| Path | What |
|---|---|
| `daniel_final_analysis.ipynb` | A: Brown (2013) replication and Figure 1. B: D-PLACE temperature file. C: robustness checks |
| `src/language_level.py` | One row per Glottocode from Abish's variety-level export (tie rule) |
| `src/brown_replication.py` | Brown's latitude test as he ran it, then clustered by family (GEE) |
| `src/temperature.py` | D-PLACE annual mean temperature per Glottocode, pinned commit `d82fbb6` |
| `src/robustness.py` | Family-level Spearman, within-family sign test, language-level GEE, dress-norm control, BH adjustment |
| `data/dplace_temperature.csv` | Cached temperatures (read by `main.ipynb` cell 7; delete to rebuild) |
| `data/muslim_majority_countries.csv` | Countries over 50% Muslim in 2010, from Pew Research Center (2011) |

Install: `pip install -r requirements.txt`
