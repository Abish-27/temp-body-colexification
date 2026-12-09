# Does clothing shape body-part words?

COG260 project by Abish Kulkarni and Daniel Park. We test whether colder climates go with more colexification of body parts that clothing hides (HAND/ARM, FINGER/TOE), using CLICS4 word lists and D-PLACE temperature data, and we re-examine Brown's (2013) latitude finding for HAND/ARM.

## How to run

```
pip install -r requirements.txt
```

1. `main.ipynb` (Abish): loads and cleans CLICS4, codes colexification, joins temperature, fits the primary and region-adjusted GEE models. Writes `analysis_outputs/`.
2. `daniel_final_analysis.ipynb` (Daniel): Brown (2013) replication and Figure 1, the D-PLACE temperature file, and the robustness checks. Reads `analysis_outputs/data/`.

Run both from the repository root, in that order.

## Files

| Path | What | Author |
|---|---|---|
| `main.ipynb` | Data cleaning, coding, primary and region-adjusted GEE, Figure 2, Table 1 | Abish |
| `analysis_outputs/` | Exported data, model results, figures, tables | Abish |
| `daniel_final_analysis.ipynb` | Brown replication, temperature file, robustness checks | Daniel |
| `src/language_level.py` | One row per Glottocode from the variety-level export (tie rule) | Daniel |
| `src/brown_replication.py` | Brown's latitude test, then clustered by family | Daniel |
| `src/temperature.py` | D-PLACE annual mean temperature per Glottocode (pinned commit `d82fbb6`) | Daniel |
| `src/robustness.py` | Family-level Spearman, within-family sign test, language-level GEE, dress-norm control | Daniel |
| `data/dplace_temperature.csv` | Cached temperatures, read by `main.ipynb` cell 7 | Daniel |
| `data/muslim_majority_countries.csv` | Countries over 50% Muslim in 2010 (Pew Research Center, 2011) | Daniel |
