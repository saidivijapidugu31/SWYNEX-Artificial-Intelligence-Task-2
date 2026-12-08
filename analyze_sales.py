from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input" / "retail-sales-raw.csv"
OUTPUT = ROOT / "Retail_Sales_Margin_Analysis.xlsx"
raw = pd.read_csv(INPUT)
df = raw.copy()
df["date"] = pd.to_datetime(df["date"], errors="coerce")
for col in ["quantity", "unit_price", "unit_cost", "returned"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
valid_mask = (
    df.order_id.notna() & df.date.notna() & df.region.notna() & df.category.notna()
    & df.quantity.notna() & (df.quantity > 0)
    & df.unit_price.notna() & (df.unit_price >= 0)
    & df.unit_cost.notna() & (df.unit_cost >= 0)
    & df.returned.isin([0, 1])
)
df["validation_status"] = np.where(valid_mask, "VALID", "EXCLUDED")
df["exclusion_reason"] = ""
reasons = [
    ("missing order_id", df.order_id.isna()),
    ("invalid/missing date", df.date.isna()),
    ("missing region", df.region.isna()),
    ("missing category", df.category.isna()),
    ("quantity must be > 0", df.quantity.isna() | (df.quantity <= 0)),
    ("unit_price must be >= 0 and present", df.unit_price.isna() | (df.unit_price < 0)),
    ("unit_cost must be >= 0 and present", df.unit_cost.isna() | (df.unit_cost < 0)),
    ("returned must be 0 or 1", ~df.returned.isin([0, 1])),
]
for reason, mask in reasons:
    df.loc[mask, "exclusion_reason"] = df.loc[mask, "exclusion_reason"].apply(
        lambda old: (old + "; " if old else "") + reason
    )
valid = df.loc[valid_mask].copy()
valid["month"] = valid.date.dt.to_period("M").astype(str)
valid["net_sales_row"] = valid.quantity * valid.unit_price
valid["cost_row"] = valid.quantity * valid.unit_cost
valid["gross_profit_row"] = valid.net_sales_row - valid.cost_row
sales = valid.loc[valid.returned == 0]

def summary(keys):
    a = sales.groupby(keys).agg(
        net_sales=("net_sales_row", "sum"), cost=("cost_row", "sum"),
        gross_profit=("gross_profit_row", "sum"), units_sold=("quantity", "sum"),
        non_returned_transactions=("order_id", "count")
    ).reset_index()
    b = valid.groupby(keys).agg(
        valid_transactions=("order_id", "count"),
        returned_transactions=("returned", "sum")
    ).reset_index()
    out = a.merge(b, on=keys, how="outer").fillna(0)
    out["margin_pct"] = np.where(out.net_sales != 0, out.gross_profit / out.net_sales, np.nan)
    out["return_rate"] = np.where(out.valid_transactions != 0,
                                  out.returned_transactions / out.valid_transactions, np.nan)
    return out

kpis = pd.DataFrame([
    ["Net Sales", sales.net_sales_row.sum(), "Sum(quantity × unit_price), valid non-returned rows"],
    ["Cost", sales.cost_row.sum(), "Sum(quantity × unit_cost), same rows"],
    ["Gross Profit", sales.gross_profit_row.sum(), "Net sales less cost"],
    ["Gross Margin %", sales.gross_profit_row.sum()/sales.net_sales_row.sum() if sales.net_sales_row.sum() else np.nan, "Gross profit / net sales"],
    ["Return Rate", valid.returned.mean() if len(valid) else np.nan, "Returned valid transactions / all valid transactions"],
    ["Raw Rows", len(raw), "Supplied raw rows"],
    ["Valid Rows", len(valid), "Rows passing validation"],
    ["Excluded Rows", len(raw)-len(valid), "Rows excluded from KPI calculations"],
], columns=["Metric", "Value", "Definition"])

with pd.ExcelWriter(OUTPUT, engine="openpyxl") as writer:
    kpis.to_excel(writer, sheet_name="KPI_Summary", index=False)
    summary(["month", "category"]).to_excel(writer, sheet_name="Monthly_Category", index=False)
    summary(["month", "region", "category"]).to_excel(writer, sheet_name="Monthly_Region_Category", index=False)
    summary(["category"]).to_excel(writer, sheet_name="Category_Summary", index=False)
    summary(["month"]).to_excel(writer, sheet_name="Monthly_Summary", index=False)
    df.to_excel(writer, sheet_name="Data_Quality", index=False)
    raw.to_excel(writer, sheet_name="Raw_Input", index=False)
print(f"Created {OUTPUT}; raw={len(raw)}, valid={len(valid)}, excluded={len(raw)-len(valid)}")
