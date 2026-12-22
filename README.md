# SWYNEX Task 03 - Management KPI Dashboard

## Objective
Build an interactive retail profitability dashboard.

## Tools
- Python 3.12
- Streamlit
- Pandas
- VS Code

## Dataset
Synthetic retail sales data.
525 raw records and 483 cleaned transactions.

## Dashboard Features
- Net sales
- Gross profit
- Gross margin percentage
- Return rate
- Month and region filters
- Monthly sales trend
- Category profitability
- Regional comparison
- Reset filters

## Results
- Net sales: 699,180.00
- Gross profit: 244,662.88
- Gross margin: 34.99%
- Return rate: 8.07%

## Workflow
1. Load the original CSV.
2. Remove duplicates and invalid records.
3. Calculate KPIs.
4. Apply selected filters.
5. Display charts and reconciliation.
6. Run synthetic validation tests.

## Setup
Create a virtual environment using Python 3.12.
Install streamlit, pandas, openpyxl and plotly.

## Run
./.venv/Scripts/python.exe -m streamlit run app.py

## Validation
Three test cases cover normal input, empty input
and negative quantity.
Results are saved in validation-results.csv.

## Assumptions and Limitations
- Returned transactions contribute zero sales and cost.
- Return rate uses all valid transactions.
- Currency is unspecified.
- Data is synthetic and covers January to May 2026.
