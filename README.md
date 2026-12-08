# Retail Sales & Margin Analysis — Submission

## Deliverables
- `Retail_Sales_Margin_Analysis.xlsx` — KPI summary, monthly/category/region analysis, row-level data quality, validation, original input, and completed template layout.
- `FINDINGS_REPORT.md` — methodology, KPIs, numerical findings, assumptions and limitations.
- `analyze_sales.py` — reproducible analysis script.
- `evidence/` — validation results and test log.
- `input/` — original practice CSV, data dictionary and supplied workbook template.
- `source_documents/` — task brief, learning guide, KPI definitions and submission checklist.

## Setup
Python 3.9+ recommended. Install packages with:
```bash
python -m pip install -r requirements.txt
```
Then run:
```bash
python analyze_sales.py
```

## Key rules
Returned transactions (`returned=1`) remain in the valid transaction population for return-rate calculation, but are excluded from net sales and cost. Net sales and cost are calculated only for valid non-returned rows. Gross profit is net sales less cost. Margin is N/A when net sales is zero.

## Validation policy
Missing/invalid dates, missing identifiers/dimensions, non-positive quantities, negative/missing prices or costs, and returned flags outside {0,1} are excluded from the KPI population. Every excluded row carries a reason in the workbook.

## Reproducibility and safety
All files are local. The data is synthetic practice data. No credentials, personal information, paid APIs or production systems are used.
