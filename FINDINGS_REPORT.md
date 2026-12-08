# Findings — Retail Sales and Margin Analysis

## Executive summary
This is a simulated retail profitability exercise using the supplied fictional practice data. The raw file contains **525 rows and 8 fields**. After applying the documented quality checks, **504 rows were valid** and **21 rows were excluded**. Returned transactions are included in the return-rate denominator but excluded from net sales and cost, as directed in the learning guide.

## Headline KPIs
| KPI | Result |
|---|---:|
| Net sales | 734,120.00 |
| Cost of goods | 476,218.68 |
| Gross profit | 257,901.32 |
| Gross margin | 35.13% |
| Return rate | 7.94% |
| Valid transactions | 504 |
| Returned transactions | 40 |
| Excluded raw rows | 21 |

## Numerical findings
1. **Category leader:** Electronics generated the highest net sales at 189,070.00, with gross profit of 66,014.70.
2. **Lowest-sales category:** office  recorded the lowest net sales at 240.00; gross profit was 124.44.
3. **Strongest month by net sales:** 2026-03 recorded net sales of 161,680.00 and gross profit of 53,064.29.
4. **Returns:** 40 of 504 valid transactions were marked returned, giving a return rate of 7.94%.

## Method
- Parse `date` as a date and derive `month` in YYYY-MM format.
- A row is valid only when order ID, date, region, category, quantity, unit price, unit cost and returned flag are present/valid; quantity must be greater than zero, prices/costs must be non-negative, and returned must be 0 or 1.
- Net sales = quantity × unit_price for valid rows where returned=0.
- Cost = quantity × unit_cost for those same non-returned rows.
- Gross profit = net sales − cost.
- Gross margin % = gross profit / net sales; shown as N/A when net sales is zero.
- Return rate = count of returned valid transactions / count of all valid transactions.
- Results are grouped by month and category, and also by month, region and category. Category and monthly rollups are included.

## Data quality and exclusions
The raw data contains 0 missing dates and 10 missing unit prices. Rows failing one or more validation rules are excluded from KPI calculations. Some rows may fail multiple checks; the excluded-row count is the count of unique rows, not the sum of issue counts. See `Data_Quality` in the workbook for row-level status and reasons.

## Validation
Three scenarios are documented in the workbook and `evidence/validation-results.csv`: a normal run on the supplied dataset, an empty input, and a constraint-violation case (`returned=2`). Expected and observed outcomes are recorded separately.

## Limitations and assumptions
- The dataset is explicitly a fictional practice case, not real client data.
- No Task 01 cleaned file was included in the supplied uploads, so this analysis applies transparent local validation to the provided raw file.
- The supplied data dictionary describes fields and units; no additional business assumptions or external data were introduced.
- No real accounts, production systems, paid APIs or external services were accessed.
- Monetary values are shown in the dataset's numeric units; no currency symbol was supplied.

## Reproduction
Run `python analyze_sales.py` from this folder after installing Python 3 and the packages listed in `requirements.txt`. The script reads `input/retail-sales-raw.csv` and writes the analysis workbook and findings into the project folder.
