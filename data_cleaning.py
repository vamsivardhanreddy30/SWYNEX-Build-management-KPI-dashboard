import pandas as pd

def clean_data(data):
    data = data.drop_duplicates().copy()

    data["date"] = pd.to_datetime(data["date"], errors="coerce")

    for col in ["quantity", "unit_price", "unit_cost", "returned"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    data = data.dropna(
        subset=["date", "quantity", "unit_price", "unit_cost", "returned"]
    )

    data = data[
        (data["quantity"] > 0)
        & (data["unit_price"] > 0)
        & (data["unit_cost"] > 0)
        & (data["returned"].isin([0, 1]))
    ].copy()

    data["category"] = data["category"].astype("string").str.strip().str.title()

    return data