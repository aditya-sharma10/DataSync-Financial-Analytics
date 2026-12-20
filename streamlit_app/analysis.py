import pandas as pd
from io import BytesIO


def analyze_csv(file):
    data = pd.read_csv(BytesIO(file))

    required = ["Period", "Revenue", "EBITDA", "CapEx"]
    for column in required:
        if column not in data.columns:
            raise ValueError("Missing column: " + column)

    data = data[required].copy()
    for column in ["Revenue", "EBITDA", "CapEx"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    if data.empty:
        raise ValueError("The CSV file has no data.")
    if data[["Revenue", "EBITDA", "CapEx"]].isna().any().any():
        raise ValueError("Revenue, EBITDA and CapEx must contain valid numbers.")

    return data, {
        "records": len(data),
        "average_revenue": data["Revenue"].mean(),
        "average_ebitda": data["EBITDA"].mean(),
        "missing_values": int(data.isna().sum().sum())
    }


def prepare_financial_data(data):
    required = ["Period", "Revenue", "EBITDA", "CapEx"]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    result = data[required].copy()
    for column in ["Revenue", "EBITDA", "CapEx"]:
        result[column] = pd.to_numeric(result[column], errors="coerce")

    result = result.dropna(subset=required).copy()
    if result.empty:
        raise ValueError("No valid financial rows were found.")
    if (result["Revenue"] == 0).any():
        raise ValueError("Revenue cannot be zero because financial ratios use revenue.")

    result["EBITDA Margin"] = result["EBITDA"] / result["Revenue"] * 100
    result["CapEx % Revenue"] = result["CapEx"] / result["Revenue"] * 100
    result["Revenue Growth"] = result["Revenue"].pct_change() * 100

    # Group years into five-year buckets, e.g. FY15-FY19.
    def period_bucket(period):
        digits = "".join(character for character in str(period) if character.isdigit())
        if not digits:
            return "Other"
        year = int(digits)
        # Two-digit FY labels are sufficient for grouping into five-year ranges.
        start = (year // 5) * 5
        end = start + 4
        return f"FY{start:02d}-FY{end:02d}"

    result["Period Group"] = result["Period"].apply(period_bucket)
    return result.reset_index(drop=True)


def make_financial_summary(data):
    return {
        "years": len(data),
        "latest_revenue": float(data.iloc[-1]["Revenue"]),
        "latest_ebitda": float(data.iloc[-1]["EBITDA"]),
        "latest_margin": float(data.iloc[-1]["EBITDA Margin"]),
        "latest_growth": float(data.iloc[-1]["Revenue Growth"]) if pd.notna(data.iloc[-1]["Revenue Growth"]) else 0.0
    }


def make_forecast(data, revenue_growth, ebitda_margin, capex_percent, years=3):
    complete = data.dropna(subset=["Revenue", "EBITDA", "CapEx"])
    if complete.empty:
        raise ValueError("At least one complete historical financial year is required.")

    last = complete.iloc[-1]
    revenue = float(last["Revenue"])
    last_period = str(last["Period"])
    digits = "".join(ch for ch in last_period if ch.isdigit())
    if not digits:
        raise ValueError("Period values should look like FY25 or 2025.")
    year_number = int(digits)

    forecast_rows = []
    for i in range(1, years + 1):
        revenue = revenue * (1 + revenue_growth / 100)
        ebitda = revenue * (ebitda_margin / 100)
        capex = revenue * (capex_percent / 100)
        forecast_rows.append({
            "Period": f"FY{(year_number + i) % 100:02d}",
            "Revenue": round(revenue, 2),
            "EBITDA": round(ebitda, 2),
            "CapEx": round(capex, 2)
        })

    return pd.DataFrame(forecast_rows)
