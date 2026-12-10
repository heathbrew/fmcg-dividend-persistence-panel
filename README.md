# Dividend persistence and cash-flow drivers in Indian personal-care and dairy firms

[![Python](https://img.shields.io/badge/python-3.10-blue)](requirements.txt)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)

Replication package for the conference paper *Dividend Persistence and Cash-Flow Drivers in Indian Personal-Care and Dairy Firms: Evidence from Ten-Year Panels* (Ayushman, IMI Bhubaneswar, 2026). The paper is in [`docs/`](docs/).

Everything needed to reproduce every number in the paper is here: the compiled panel, the executed notebook, the result tables and the figures. Re-running the notebook on a clean environment reproduces the stored outputs exactly (checked: all 9,236 characters of printed output identical).

## Research questions

1. **Personal care.** How persistent is the dividend payout ratio, and which firm characteristics (profitability, size, leverage, growth, free cash flow) explain payout once censoring at 0 % and 100 % is respected?
2. **Dairy.** Is the cash conversion cycle (CCC) related to operating cash flow once firm and year effects are controlled, and is the inference robust to the very small number of firms?

## Main results

All estimates are associations from small panels, not causal effects. Full discussion and caveats are in the paper.

**Personal care: random-effects Tobit** (payout censored at 0 and 100; 116 company-years, 12 firms; regressors standardised, coefficients are percentage points of payout per 1 SD)

| Variable | Coefficient | Std. error | p |
|---|---|---|---|
| ROA | 58.23 | 14.54 | < 0.001 |
| SIZE | 16.58 | 4.92 | 0.001 |
| FCFTA | 12.95 | 6.02 | 0.031 |
| BLEV | 5.26 | 9.90 | 0.596 |
| GROWTH | -16.60 | 11.98 | 0.166 |

Payout persistence (115 company-years): the coefficient on last year's payout is 0.531 (Tobit, SE 0.130), 0.555 (pooled OLS, SE 0.109) and 0.392 (company fixed effects, SE 0.130, p = 0.010). The fixed-effects figure is shown only as a lower bound because of Nickell bias; it implies a speed of adjustment of about 0.47 a year.

**Dairy: fixed-effects panel for CCC** (104 company-years, 10 firms, within R² 0.518; company and year effects; wild-cluster bootstrap, Webb 6-point weights, 499 draws)

| Variable | Coefficient | Wild p |
|---|---|---|
| CFTA (operating cash flow / assets) | -0.82 (SE 0.38) | 0.084 |
| ROA | 2.12 | 0.018 |
| SIZE | 58.59 | 0.058 |
| GROWTH | -0.51 | 0.116 |
| BLEV | 1.22 | 0.186 |

The dairy cash-flow link is borderline: it is negative in every leave-one-company-out run (-0.62 to -1.17) but its significance varies, and it does not appear with lagged cash flow. Treat it as suggestive only.

## Repository layout

```
.
├── Part3_Extended_Test_Notebook.ipynb   executed notebook: all estimates, tables, figures
├── Part3_Extended_Results.xlsx          every result table
├── extended/
│   ├── Extended_Dataset_Dairy.xlsx           panel + Coverage + Notes sheets
│   ├── Extended_Dataset_Personal_Care.xlsx   panel + Coverage + Notes sheets
│   └── Extended_Panel_Both_Sectors.csv       both panels, one CSV (243 rows, 26 columns)
├── figures_ext/                         six figures used in the notebook and paper
├── docs/                                the paper (PDF)
├── scripts/
│   ├── verify_data.py                   integrity checks on the panel
│   └── run_notebook.py                  headless re-execution of the notebook
├── DATA_DICTIONARY.md                   every variable, with formula and unit
├── METHODS.md                           data collection, estimators, seeds, known issues
├── requirements.txt                     pinned versions
├── SHA256SUMS                           checksums of data and result files
├── CITATION.cff                         citation metadata
└── LICENSE
```

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/verify_data.py                          # 11 integrity checks on the panel
python scripts/run_notebook.py                         # re-runs all 23 cells, about 30 s
sha256sum -c SHA256SUMS                                # optional: confirm data files are untouched
```

The notebook reads `extended/Extended_Dataset_*.xlsx` and writes to `figures_ext/`, so keep the folder layout. Bootstrap seeds are fixed (see [METHODS.md](METHODS.md)), so results are deterministic.

## Data

| | Dairy | Personal care |
|---|---|---|
| Firms | 10 | 12 |
| Company-years | 114 | 129 |
| Fiscal years | 2014 to 2026 | 2014 to 2026 |
| Firms dropped for fewer than 4 years of data | KWIL, ANONDITA, MEDISTEP (not in panel) | |

Source: company pages on Screener.in (profit and loss, balance sheet, cash flow, ratios, yearly shareholding, year-end prices), compiled in-browser and parsed programmatically. The figures were **not audited against annual reports**. See [DATA_DICTIONARY.md](DATA_DICTIONARY.md) and [METHODS.md](METHODS.md).

## Known limitations

- Small panels (10 and 12 firms): cluster-robust inference is unreliable, which is why the dairy results use a wild-cluster bootstrap and are labelled borderline.
- Gillette India and P&G Hygiene changed their financial year end in 2025; the FY2025 rows cover a nine-month period and carry `Break = 1`.
- One row (MACOBSTE, 2021) has total assets under Rs 1 crore, so `SIZE` is negative; the notebook winsorises extreme values.
- Tobin's Q is approximate (shares inferred as net profit / EPS) and is not used in the headline models.
- Payout is the Screener-reported ratio, set missing when net profit is not positive but payout is.
- Results are associations; no instrument or natural experiment is used.

## Licence and citation

Code and original text: MIT ([LICENSE](LICENSE)). The underlying figures come from Screener.in and remain subject to its terms; the panel is provided for academic replication. Cite using [CITATION.cff](CITATION.cff) (GitHub shows a "Cite this repository" button).
