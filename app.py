import streamlit as st
import pandas as pd
from data_cleaning import clean_data

st.set_page_config(page_title="Retail KPI Dashboard", layout="wide")

df = pd.read_csv("retail-sales-raw.csv")

# Clean data
df = clean_data(df)
# Dashboard filters
month_options = ["All"] + sorted(df["date"].dt.strftime("%Y-%m").unique().tolist())
region_options = ["All"] + sorted(df["region"].unique().tolist())

def reset_filters():
    st.session_state["month_filter"] = "All"
    st.session_state["region_filter"] = "All"

st.sidebar.header("Dashboard Filters")

month = st.sidebar.selectbox("Month", month_options, key="month_filter")
region = st.sidebar.selectbox("Region", region_options, key="region_filter")

st.sidebar.button("Reset Filters", on_click=reset_filters)

if month != "All":
    df = df[df["date"].dt.strftime("%Y-%m") == month]

if region != "All":
    df = df[df["region"] == region]

preview_empty = st.sidebar.button("Test no-data view")

if df.empty or preview_empty:
    st.info("No data for the selected filters.")
    st.stop()
# Calculate KPIs
df["net_sales"] = (df["quantity"] * df["unit_price"]).where(df["returned"] == 0, 0)
df["cost"] = (df["quantity"] * df["unit_cost"]).where(df["returned"] == 0, 0)
df["gross_profit"] = df["net_sales"] - df["cost"]

sales = df["net_sales"].sum()
profit = df["gross_profit"].sum()
margin = profit / sales * 100 if sales else 0
return_rate = df["returned"].mean() * 100 if len(df) else 0

# Dashboard
st.title("Retail Management KPI Dashboard")
st.caption("SWYNEX Internship - Task 03 | Synthetic data")
st.caption("Amounts in source units (currency unspecified). Rates in %.") 
st.write(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Net Sales", f"{sales:,.2f}")
col2.metric("Gross Profit", f"{profit:,.2f}")
col3.metric("Gross Margin", f"{margin:.2f}%" if sales else "N/A")
col4.metric("Return Rate", f"{return_rate:.2f}%" if len(df) else "N/A")
st.subheader("Monthly Sales Trend")

monthly = df.groupby(df["date"].dt.strftime("%Y-%m"))["net_sales"].sum()

st.line_chart(monthly, alt="Monthly net sales trend")

st.subheader("Category Profitability")

category = df.groupby("category")[["gross_profit", "net_sales"]].sum()

category["margin_pct"] = (
    category["gross_profit"] /
    category["net_sales"].replace(0, float("nan"))
) * 100

st.bar_chart(
    category[["margin_pct"]],
    alt="Gross margin percentage by category"
)

st.subheader("Regional Sales Comparison")

regional = df.groupby("region")["net_sales"].sum()

st.bar_chart(regional, alt="Net sales by region")
st.subheader("KPI Reconciliation")

references = {
    ("All", "All"): (699180.00, 244662.88, 39, 483),
    ("2026-03", "North"): (57480.00, 18981.36, 2, 34)
}

selection = (month, region)

if selection in references:
    expected_sales, expected_profit, returns, count = references[selection]

    checks = [
        ("Net Sales", expected_sales, sales),
        ("Gross Profit", expected_profit, profit),
        ("Gross Margin %", expected_profit / expected_sales * 100, margin),
        ("Return Rate %", returns / count * 100, return_rate)
    ]

    results = []

    for metric, expected, actual in checks:
        difference = abs(expected - actual)

        results.append({
            "KPI": metric,
            "Expected": round(expected, 2),
            "Actual": round(actual, 2),
            "Status": "PASS" if difference < 0.01 else "FAIL"
        })

    reconciliation = pd.DataFrame(results)
    st.dataframe(reconciliation, hide_index=True)

else:
    st.info("Reference totals are available for All or March + North.")
st.subheader("Validation Tests")

normal = {
    "date": "2026-03-10",
    "category": "Home",
    "region": "North",
    "quantity": 2,
    "unit_price": 100,
    "unit_cost": 60,
    "returned": 0
}

tests = [
    ("T01", "Normal input", pd.DataFrame([normal]), 1),
    ("T02", "Empty input", pd.DataFrame([normal]).iloc[:0], 0),
    ("T03", "Negative quantity",
     pd.DataFrame([{**normal, "quantity": -2}]), 0)
]

results = []

for test_id, name, sample, expected in tests:
    observed = len(clean_data(sample))

    results.append({
        "test_id": test_id,
        "test_case": name,
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if observed == expected else "FAIL",
        "evidence": f"Cleaned rows: {observed}"
    })

validation = pd.DataFrame(results)
st.dataframe(validation, hide_index=True)
validation.to_csv("validation-results.csv", index=False)    