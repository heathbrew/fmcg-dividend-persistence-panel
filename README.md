# Dividend persistence and cash-flow drivers in Indian personal-care and dairy firms

Code and data for the conference paper *Dividend Persistence and Cash-Flow Drivers in Indian Personal-Care and Dairy Firms: Evidence from Ten-Year Panels* (Ayushman, IMI Bhubaneswar).

## Contents
- `Part3_Extended_Test_Notebook.ipynb`: executed notebook (fixed effects with wild-cluster bootstrap for dairy; random-effects Tobit and payout persistence for personal care).
- `extended/Extended_Dataset_Dairy.xlsx`, `extended/Extended_Dataset_Personal_Care.xlsx` (and `extended/Extended_Panel_Both_Sectors.csv`, the same panel as one CSV): ten-year company panels (sheets Panel, Coverage, Notes), 114 and 129 company-years.
- `Part3_Extended_Results.xlsx`: all result tables and charts.
- `figures_ext/`: figures used in the notebook and paper.

## Run
Keep the folder layout as is (the notebook reads `extended/Extended_Dataset_*.xlsx` and writes to `figures_ext/`) and run all cells. Requires pandas, numpy, scipy, statsmodels, matplotlib, xlsxwriter, openpyxl.

## Data note
Figures were compiled from Screener.in company pages and were not audited against annual reports. Gillette India and P&G Hygiene changed their financial year end in 2025.
