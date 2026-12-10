# Methods, provenance and reproducibility notes

## Data collection

Company pages on Screener.in were opened in a signed-in browser and each section (profit and loss, balance sheet, cash flow, ratios, yearly shareholding) was fetched and parsed in the page with DOMParser; year-end prices came from the site's chart endpoint. 25 companies were scraped (Dairy and Personal Care lists from the course sector-matching file). Three were dropped for having fewer than four usable years, leaving 22. Parsed blocks were checked for equal length per company before being written to the panel. The figures are as published by Screener.in and were not audited against annual reports.

## Estimators

**Personal care (payout).** Random-effects Tobit with a company-level normal effect, left-censored at 0 and right-censored at 100. The likelihood integrates the effect out with 15-node Gauss-Hermite quadrature and is maximised with BFGS; standard errors come from the numerical Hessian. Regressors are standardised. A likelihood-ratio test against pooled Tobit gives p = 0.031 (sigma_u 10.68, sigma_e 27.55, rho 0.131). Persistence adds `DPR_lag` and compares Tobit, pooled OLS and company fixed effects (fixed effects are biased downward in short panels, Nickell 1981, so they bound the coefficient from below).

**Dairy (cash cycle).** Within estimator with company and year effects on CCC, regressors SIZE, GROWTH, ROA, BLEV, CFTA. With 10 clusters, conventional cluster-robust p-values are unreliable, so p-values come from a wild-cluster bootstrap with Webb six-point weights (499 draws; Webb 2023; Cameron, Gelbach and Miller 2008). Robustness: 2022 to 2026 only, no year effects, and leave-one-company-out.

## Determinism

- Variables with extreme values are winsorised at the 1st and 99th percentiles (`wins` in the notebook).
- Bootstrap generator: `numpy.random.default_rng(seed + 100*j)` for coefficient index `j`, with `seed = 1`, so each coefficient has its own reproducible stream.
- Re-running `scripts/run_notebook.py` on Python 3.10 with `requirements.txt` reproduced the stored outputs character for character.

## Known issues

- Panels are small (10 and 12 firms); see the limitations in the README.
- Dairy CFTA effect is borderline (wild p = 0.084) and not significant with lagged cash flow (+0.29, p = 0.20).
- Tests that did not support the original hypotheses (growth-sign test, splitting the cash cycle into debtor, inventory and payable days) are in the notebook; they are not reported as findings in the paper.
- The `Notes` sheet in the xlsx files words the Q definition awkwardly; the definition in `DATA_DICTIONARY.md` is the authoritative one.

## References for the estimators

Nickell (1981) Econometrica; Cameron, Gelbach and Miller (2008) Review of Economics and Statistics; Webb (2023) Canadian Journal of Economics; MacKinnon and Webb (2017) Journal of Applied Econometrics; Lintner (1956) American Economic Review. Full list in the paper.
