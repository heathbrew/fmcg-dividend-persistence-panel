# Data dictionary

File: `extended/Extended_Panel_Both_Sectors.csv` (243 rows, one per company-year; the same rows are split by sector in the two xlsx files). Money amounts come from Screener.in in Rs crore; ratios are percentages unless stated.

## Identifiers

| Column | Meaning |
|---|---|
| Ticker | NSE/BSE symbol used on Screener.in |
| Sector | `Dairy` or `Personal Care` |
| View | `Consolidated` or `Standalone` statements (consolidated where Screener provides them) |
| Fiscal year | Year in which the fiscal year ends (FY2024 = year ended March 2024) |
| Period | Period label as shown on Screener, for example `Mar 2024` |
| Break | 1 where the period is not comparable (Gillette India and P&G Hygiene FY2025: nine-month period after the year-end moved from June to March), else 0 |

## Variables

| Column | Definition | Unit |
|---|---|---|
| DPR | Dividend payout ratio as reported by Screener; set missing when net profit is not positive but payout is; capped at 100 | % |
| DPR_lag | Previous year's DPR within the company | % |
| INV | Investment: change in net fixed assets (fixed assets plus capital work in progress) divided by lagged total assets, times 100 | % |
| BLEV | Book leverage: borrowings / total assets, times 100 | % |
| CCC | Cash conversion cycle as reported by Screener | days |
| DD | Debtor days | days |
| ID | Inventory days | days |
| DP | Days payable | days |
| SIZE | ln(total assets), assets in Rs crore | log |
| ROA | Net profit / total assets, times 100 | % |
| GROWTH | Year-on-year sales growth | % |
| CFTA | Cash flow from operations / total assets, times 100 | % |
| FCFTA | Free cash flow / total assets, times 100 | % |
| TANG | Fixed assets / total assets, times 100 | % |
| NDTS | Depreciation / total assets, times 100 (non-debt tax shield) | % |
| TAX | Effective tax rate | % |
| LIQINV | Investments / total assets, times 100 | % |
| Q | Approximate Tobin's Q: (market cap + total assets - book equity) / total assets; market cap uses year-end price and shares inferred as net profit / EPS | ratio |
| PROM | Promoter holding at year end | % |
| RISK | Rolling three-year standard deviation of ROA | pp |

## Missing values

Structural, not imputed: `DPR_lag` and `INV`/`GROWTH` are missing in a company's first year; `RISK` needs three years; `Q` needs a price and EPS; `PROM` is missing where yearly shareholding was not available. Counts: INV 22, DPR 7, DPR_lag 29, GROWTH 22, CFTA 1, FCFTA 1, TAX 1, Q 69, PROM 103, RISK 44.

## Identity check

For Dairy, CCC is close to DD + ID - DP on the raw data (median gap 0.0 days; every row within 2 days), which is how the scrape was validated.
