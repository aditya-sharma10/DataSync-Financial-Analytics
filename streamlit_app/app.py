from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from analysis import (
    analyze_csv,
    make_financial_summary,
    make_forecast,
    prepare_financial_data,
)

BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLE_FILES = {
    "Sample Financial Model": BASE_DIR / "sample-data" / "Sample_Financial_Model.csv",
    "HUL Sample Model": BASE_DIR / "sample-data" / "HUL_Model_Sample.csv",
}

st.set_page_config(
    page_title="DataSync Financial Analytics",
    page_icon="📊",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: #0B1220;
        color: #F4F7FB;
    }
    [data-testid="stSidebar"] { background: #111D30; }
    [data-testid="stSidebar"] * { color: #E4ECF7; }
    [data-testid="stMetric"] {
        background: #17263D;
        border: 1px solid #2B4261;
        border-radius: 12px;
        padding: 16px;
    }
    .brand-banner {
        background: linear-gradient(110deg, #222A69 0%, #34317D 52%, #15566A 100%);
        border: 1px solid #3B527D;
        border-radius: 16px;
        padding: 24px 30px;
        margin-bottom: 20px;
    }
    .brand-banner h1 { color: #FFFFFF; margin: 0; font-size: 34px; }
    .brand-banner p { color: #DCE8F8; margin: 6px 0 0; }
    .demo-note {
        color: #DCE8F8;
        background: #142137;
        border: 1px solid #2F496A;
        padding: 12px 16px;
        border-radius: 10px;
        margin-bottom: 18px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="brand-banner">
        <h1>DataSync</h1>
        <p>Financial Analytics &amp; Performance Intelligence</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="demo-note">
        Public portfolio demo · Explore the included financial datasets, upload a CSV,
        compare historical performance, and adjust forecast assumptions.
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.header("Data source")
source_mode = st.sidebar.radio(
    "Choose a dataset",
    ["Sample dataset", "Upload your own CSV"],
    index=0,
)

if source_mode == "Sample dataset":
    sample_choice = st.sidebar.selectbox(
        "Sample financial data",
        list(SAMPLE_FILES.keys()),
    )
    sample_path = SAMPLE_FILES[sample_choice]
    if not sample_path.exists():
        st.error(f"The selected sample dataset was not found: {sample_path.name}")
        st.stop()
    raw_data = pd.read_csv(sample_path)
    source_label = sample_choice
else:
    uploaded_file = st.sidebar.file_uploader(
        "Upload financial CSV",
        type=["csv"],
        help="Required columns: Period, Revenue, EBITDA, CapEx",
    )
    if uploaded_file is None:
        st.info("Upload a CSV to explore your own financial data. Required columns: Period, Revenue, EBITDA, CapEx.")
        st.stop()
    try:
        raw_data, validation_summary = analyze_csv(uploaded_file.getvalue())
        st.sidebar.success(
            f"Validated {validation_summary['records']} financial records."
        )
        source_label = uploaded_file.name
    except Exception as error:
        st.error(f"Could not read the uploaded CSV: {error}")
        st.stop()

try:
    data = prepare_financial_data(raw_data)
    summary = make_financial_summary(data)
except Exception as error:
    st.error(f"Unable to prepare the financial data: {error}")
    st.stop()

st.caption(f"Data source: **{source_label}** · {len(data)} financial years")
st.markdown("### Company performance at a glance")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Latest revenue", f"{summary['latest_revenue']:,.0f}")
m2.metric("Latest EBITDA", f"{summary['latest_ebitda']:,.0f}")
m3.metric("Latest EBITDA margin", f"{summary['latest_margin']:.1f}%")
m4.metric("Latest revenue growth", f"{summary['latest_growth']:.1f}%")

overview_tab, trends_tab, forecast_tab, data_tab = st.tabs(
    ["Performance Overview", "Financial Trends", "Forecast", "Data Table"]
)

with overview_tab:
    st.markdown("#### Revenue and EBITDA over time")
    fig, ax = plt.subplots(figsize=(11, 4.5))
    ax.plot(data["Period"], data["Revenue"], marker="o", linewidth=2.5, label="Revenue")
    ax.plot(data["Period"], data["EBITDA"], marker="o", linewidth=2.5, label="EBITDA")
    ax.set_ylabel("Amount")
    ax.legend()
    ax.grid(alpha=0.25)
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    left, right = st.columns(2)
    with left:
        st.markdown("#### EBITDA margin by year")
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar(data["Period"], data["EBITDA Margin"])
        ax.set_ylabel("EBITDA margin (%)")
        ax.grid(axis="y", alpha=0.25)
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    with right:
        st.markdown("#### Capital expenditure by year")
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar(data["Period"], data["CapEx"])
        ax.set_ylabel("CapEx")
        ax.grid(axis="y", alpha=0.25)
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

with trends_tab:
    st.markdown("#### Financial trend analysis")
    st.write("Charts are calculated from the selected financial dataset.")
    left, right = st.columns(2)
    with left:
        st.markdown("##### Revenue growth")
        fig, ax = plt.subplots(figsize=(7, 4))
        growth = data.dropna(subset=["Revenue Growth"])
        ax.bar(growth["Period"], growth["Revenue Growth"])
        ax.axhline(0, linewidth=1)
        ax.set_ylabel("Growth (%)")
        ax.grid(axis="y", alpha=0.25)
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    with right:
        st.markdown("##### CapEx as a percentage of revenue")
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.plot(data["Period"], data["CapEx % Revenue"], marker="o", linewidth=2)
        ax.set_ylabel("CapEx / Revenue (%)")
        ax.grid(alpha=0.25)
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    st.markdown("#### Five-year average performance")
    grouped = data.groupby("Period Group", as_index=False).agg(
        Average_Revenue=("Revenue", "mean"),
        Average_EBITDA=("EBITDA", "mean"),
        Average_CapEx=("CapEx", "mean"),
        Average_EBITDA_Margin=("EBITDA Margin", "mean"),
        Average_Revenue_Growth=("Revenue Growth", "mean"),
    )
    st.dataframe(grouped.round(2), use_container_width=True)

with forecast_tab:
    st.markdown("#### Three-year financial forecast")
    st.write("Adjust the assumptions to see how projected figures change.")
    a, b, c = st.columns(3)
    growth = a.number_input("Revenue growth (%)", -50.0, 100.0, 7.0, 0.5)
    margin = b.number_input("EBITDA margin (%)", 0.0, 100.0, 19.5, 0.5)
    capex_rate = c.number_input("CapEx as % of revenue", 0.0, 100.0, 3.2, 0.2)
    try:
        forecast = make_forecast(data, growth, margin, capex_rate, years=3)
        st.dataframe(forecast, use_container_width=True)
        history = data[["Period", "Revenue"]].copy()
        combined = pd.concat(
            [history, forecast[["Period", "Revenue"]]], ignore_index=True
        )
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(combined["Period"], combined["Revenue"], marker="o", linewidth=2.5)
        ax.axvline(len(history) - 0.5, linestyle="--", alpha=0.6, label="Forecast starts")
        ax.set_ylabel("Revenue")
        ax.legend()
        ax.grid(alpha=0.25)
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
        st.download_button(
            "Download forecast CSV",
            forecast.to_csv(index=False).encode("utf-8"),
            file_name="DataSync_Financial_Forecast.csv",
            mime="text/csv",
        )
    except Exception as error:
        st.error(f"Forecast could not be generated: {error}")

with data_tab:
    st.markdown("#### Financial model data")
    st.dataframe(data, use_container_width=True)
    st.download_button(
        "Download analysed data",
        data.to_csv(index=False).encode("utf-8"),
        file_name="DataSync_Analysed_Financial_Data.csv",
        mime="text/csv",
    )

st.divider()
st.caption(
    "DataSync is an educational analytics project. Historical patterns and "
    "forecasts do not guarantee future performance."
)
