import pandas as pd
from openpyxl import load_workbook
from data_cleaning import clean_data

df = pd.read_csv("retail-sales-raw.csv")
df = clean_data(df)

df["net_sales"] = (
    df["quantity"] * df["unit_price"]
).where(df["returned"] == 0, 0)

wb = load_workbook("dashboard-validation.xlsx")
ws = wb.active

expected = {
    "All": 699180.00,
    "North": 177930.00
}

for row in [4, 5]:
    region = ws.cell(row, 1).value

    if region == "All":
        actual = df["net_sales"].sum()
    else:
        actual = df.loc[
            df["region"] == region, "net_sales"
        ].sum()

    difference = round(actual - expected[region], 2)

    ws.cell(row, 2, expected[region])
    ws.cell(row, 3, round(actual, 2))
    ws.cell(row, 4, difference)
    ws.cell(row, 5, "PASS" if abs(difference) < 0.01 else "FAIL")

wb.save("dashboard-reconciliation.xlsx")
print("Reconciliation file created")