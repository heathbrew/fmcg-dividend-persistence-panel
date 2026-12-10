"""Integrity checks on the compiled panel. Run from the repository root:
    python scripts/verify_data.py
Exits non-zero if any check fails."""
import sys
import pandas as pd

CSV = "extended/Extended_Panel_Both_Sectors.csv"
d = pd.read_csv(CSV)
checks = []

def check(name, ok, detail=""):
    checks.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))

check("26 columns", d.shape[1] == 26, str(d.shape))
check("243 company-years", len(d) == 243, str(len(d)))
check("22 companies", d.Ticker.nunique() == 22, str(d.Ticker.nunique()))
n = d.groupby("Sector").Ticker.nunique().to_dict()
check("10 Dairy and 12 Personal Care firms", n == {"Dairy": 10, "Personal Care": 12}, str(n))
y = d.groupby("Sector").size().to_dict()
check("114 Dairy and 129 Personal Care rows", y == {"Dairy": 114, "Personal Care": 129}, str(y))
check("no duplicate firm-year", not d.duplicated(["Ticker", "Fiscal year"]).any())
check("fiscal years within 2014-2026", d["Fiscal year"].between(2014, 2026).all())
check("DPR within [0, 100]", d.DPR.dropna().between(0, 100).all())
check("SIZE finite", d.SIZE.notna().all() and (abs(d.SIZE) < 20).all())
small = d[d.SIZE <= 0][["Ticker", "Fiscal year", "SIZE"]]
if len(small):
    print("NOTE  SIZE = ln(total assets) <= 0 (total assets under Rs 1 crore); the notebook winsorises:",
          small.values.tolist())
check("exactly 2 break-flagged rows (Gillette, P&G Hygiene FY2025)", int(d.Break.sum()) == 2)
# DPR_lag must equal the previous year's DPR within company
s = d.sort_values(["Ticker", "Fiscal year"]).copy()
prev = s.groupby("Ticker").DPR.shift(1)
consec = s.groupby("Ticker")["Fiscal year"].diff() == 1
ok = ((s.DPR_lag[consec] - prev[consec]).abs().fillna(0) < 1e-6).all()
check("DPR_lag equals previous-year DPR where years are consecutive", bool(ok))
sys.exit(0 if all(checks) else 1)
