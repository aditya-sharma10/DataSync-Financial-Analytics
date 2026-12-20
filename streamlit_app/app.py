import os
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests

from analysis import analyze_csv, make_forecast, prepare_financial_data, make_financial_summary

st.set_page_config(page_title="DataSync Financial Analytics", page_icon="◼", layout="wide")


# Unified dark monochrome design system: charcoal surfaces, readable off-white text.
st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: #0B1220 !important;
    color: #F4F7FB !important;
}
[data-testid="stHeader"] { background: #0B1220 !important; }
.block-container {
    max-width: 1440px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1, h2, h3, h4, h5, h6,
p, li, label, span, small, strong, em, code,
[data-testid="stMarkdownContainer"] { color: #EAF0F8; }
[data-testid="stCaptionContainer"] { color: #AFC0D5 !important; }
[data-testid="stSidebar"] {
    background: #111D30 !important;
    border-right: 1px solid #263852;
}
[data-testid="stSidebar"] * { color: #E4ECF7 !important; }
[data-testid="stMetric"] {
    background: #17263D !important;
    border: 1px solid #2B4261 !important;
    border-radius: 12px !important;
    padding: 17px 18px !important;
    box-shadow: 0 8px 22px rgba(0,0,0,.14);
}
[data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(1) [data-testid="stMetric"] { border-top: 3px solid #55C7F3 !important; }
[data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(2) [data-testid="stMetric"] { border-top: 3px solid #49D6B5 !important; }
[data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(3) [data-testid="stMetric"] { border-top: 3px solid #F5B85B !important; }
[data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(4) [data-testid="stMetric"] { border-top: 3px solid #A995F7 !important; }
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p { color: #B9C9DD !important; }
[data-testid="stMetricValue"], [data-testid="stMetricValue"] div { color: #FFFFFF !important; font-weight: 650 !important; }
[data-testid="stMetricDelta"] { color: #62D6C8 !important; }
.stTabs [data-baseweb="tab-list"] {
    background: #111D30;
    border-bottom: 1px solid #2B4261;
    gap: 8px;
}
.stTabs [data-baseweb="tab"] {
    color: #B9C9DD !important;
    background: transparent !important;
    border-radius: 7px 7px 0 0;
    padding: 12px 16px;
}
.stTabs [aria-selected="true"] {
    color: #FFFFFF !important;
    border-bottom: 3px solid #48C7B7 !important;
}
.stButton > button, .stDownloadButton > button, button[kind="primary"] {
    background: #48C7B7 !important;
    color: #071A25 !important;
    border: 1px solid #48C7B7 !important;
    border-radius: 7px !important;
    font-weight: 650 !important;
    min-height: 40px;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: #78E0D3 !important;
    border-color: #78E0D3 !important;
    color: #071A25 !important;
}
.stTextInput label, .stTextArea label, .stSelectbox label,
.stFileUploader label, .stRadio label, .stCheckbox label {
    color: #E4ECF7 !important;
    font-weight: 600 !important;
}
.stTextInput input, .stTextArea textarea,
[data-baseweb="select"] > div, [data-baseweb="input"] > div {
    background: #17263D !important;
    color: #F5F7FA !important;
    border: 1px solid #3B5575 !important;
    border-radius: 7px !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder { color: #AFC0D5 !important; }
[data-baseweb="select"] *, [role="listbox"] *, [data-baseweb="popover"] * {
    color: #F4F7FB !important;
}
[data-testid="stFileUploader"] {
    background: #17263D !important;
    border: 1px solid #35506F !important;
    border-radius: 9px !important;
    padding: 12px !important;
}
[data-testid="stFileUploader"] section {
    background: #17263D !important;
    border: 1px dashed #52718F !important;
}
[data-testid="stFileUploader"] small, [data-testid="stFileUploader"] span { color: #D5E2F1 !important; }
[data-testid="stAlert"] {
    background: #17263D !important;
    border: 1px solid #35506F !important;
    color: #F0F2F4 !important;
    border-radius: 8px !important;
}
[data-testid="stAlert"] * { color: #F0F2F4 !important; }
[data-testid="stDataFrame"], [data-testid="stTable"] {
    background: #142137 !important;
    color: #F4F7FB !important;
}
[data-testid="stDataFrame"] *, [data-testid="stTable"] *,
table, thead, tbody, tr, th, td {
    color: #EAF0F8;
}
[data-testid="stDataFrame"] [role="grid"] {
    background: #142137 !important;
}
[data-testid="stExpander"] {
    background: #142137 !important;
    border: 1px solid #2B4261 !important;
    border-radius: 8px !important;
}
hr, [data-testid="stDivider"] { border-color: #2B4261 !important; }

@media (max-width: 700px) {
    .block-container { padding: 1rem 1rem 2rem; }
}
</style>
""", unsafe_allow_html=True)


# Distinct, color-blind-conscious accents on a dark chart canvas.
plt.rcParams.update({
    "axes.prop_cycle": plt.cycler(color=["#55C7F3", "#49D6B5", "#F5B85B", "#A995F7", "#F28F9B"]),
    "figure.facecolor": "#142137",
    "axes.facecolor": "#142137",
    "axes.edgecolor": "#526985",
    "axes.labelcolor": "#E4ECF7",
    "xtick.color": "#C7D5E7",
    "ytick.color": "#C7D5E7",
    "text.color": "#F4F7FB",
    "grid.color": "#334A68",
})


st.markdown("""
<style>
.datasync-dashboard-brand {
    background: linear-gradient(110deg, #222A69 0%, #34317D 52%, #15566A 100%);
    border: 1px solid #3B527D;
    border-radius: 16px;
    padding: 27px 32px 24px;
    margin: 0 0 22px 0;
    box-shadow: 0 12px 32px rgba(0,0,0,.18);
}
.datasync-dashboard-brand h1 {
    color: #FFFFFF !important;
    font-size: 36px;
    font-weight: 750;
    letter-spacing: -1px;
    margin: 0;
}
.datasync-dashboard-brand p {
    color: #DCE8F8 !important;
    font-size: 14px;
    margin: 7px 0 0 0;
}
.demo-note {
    color: #DCE8F8 !important;
    background: #142137;
    border: 1px solid #2F496A;
    border-radius: 10px;
    padding: 12px 16px;
    margin-bottom: 18px;
}
</style>
<div class="datasync-dashboard-brand">
  <h1>DataSync</h1>
  <p>Financial Analytics &amp; Performance Intelligence</p>
</div>
<div class="demo-note">Public portfolio demo · Explore the included sample financial model, upload a CSV, review historical performance and adjust forecast assumptions.</div>
""", unsafe_allow_html=True)

st.caption("Explore historical company performance, compare financial metrics and build a simple forecast.")

sample_path = os.path.join(os.path.dirname(__file__), "..", "sample-data", "Sample_Financial_Model.csv")
sample_data = pd.read_csv(sample_path)

st.sidebar.header("Data source")
uploaded_file = st.sidebar.file_uploader(
    "Upload financial CSV",
    type="csv",
    help="Required columns: Period, Revenue, EBITDA, CapEx"
)

if uploaded_file is not None:
    file_bytes = uploaded_file.getvalue()
    try:
        api_base_url = os.getenv("DATASYNC_API_BASE_URL", "").strip().rstrip("/")
        if api_base_url:
            response = requests.post(
                f"{api_base_url}/api/analysis/validate",
                files={"file": (uploaded_file.name, file_bytes, "text/csv")},
                timeout=5
            )
            if response.ok:
                st.sidebar.success("Spring Boot validated the CSV.")
            else:
                st.sidebar.error(response.text)
                st.stop()
        else:
            st.sidebar.info("Spring Boot API is not configured in this deployment. Python will validate and analyse the CSV directly.")
    except requests.RequestException:
        st.sidebar.info("Spring Boot API is unavailable. Python will read and validate the CSV directly.")

    try:
        raw_data, _ = analyze_csv(file_bytes)
        source_label = uploaded_file.name
    except Exception as error:
        st.error(str(error))
        st.stop()
else:
    raw_data = sample_data.copy()
    source_label = "Included sample financial data"
    st.sidebar.info("Using the included sample dataset.")

try:
    data = prepare_financial_data(raw_data)
except Exception as error:
    st.error(str(error))
    st.stop()

summary = make_financial_summary(data)

st.caption(f"Data source: **{source_label}** · {len(data)} financial years")
st.markdown("### Company performance at a glance")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Latest revenue", f"{data.iloc[-1]['Revenue']:,.0f}")
m2.metric("Latest EBITDA", f"{data.iloc[-1]['EBITDA']:,.0f}")
m3.metric("Latest EBITDA margin", f"{data.iloc[-1]['EBITDA Margin']:.1f}%")
m4.metric("Latest revenue growth", f"{data.iloc[-1]['Revenue Growth']:.1f}%")

st.divider()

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
    st.markdown("### Financial trend analysis")
    st.write("These charts use values calculated from the uploaded financial model.")

    left, right = st.columns(2)
    with left:
        st.markdown("#### 1. Revenue growth")
        fig, ax = plt.subplots(figsize=(7, 4))
        growth_data = data.dropna(subset=["Revenue Growth"])
        ax.bar(growth_data["Period"], growth_data["Revenue Growth"])
        ax.axhline(0, linewidth=1)
        ax.set_ylabel("Growth (%)")
        ax.grid(axis="y", alpha=0.25)
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with right:
        st.markdown("#### 2. CapEx as a percentage of revenue")
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.plot(data["Period"], data["CapEx % Revenue"], marker="o", linewidth=2)
        ax.set_ylabel("CapEx / Revenue (%)")
        ax.grid(alpha=0.25)
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    st.markdown("#### 3. Indexed financial performance")
    st.caption("Each metric starts at 100 in the first year. This makes differently sized values easier to compare.")
    indexed = data[["Period", "Revenue", "EBITDA", "CapEx"]].copy()
    for column in ["Revenue", "EBITDA", "CapEx"]:
        first_value = indexed[column].iloc[0]
        indexed[column] = indexed[column] / first_value * 100 if first_value else 0
    fig, ax = plt.subplots(figsize=(11, 4))
    for column in ["Revenue", "EBITDA", "CapEx"]:
        ax.plot(indexed["Period"], indexed[column], marker="o", label=column)
    ax.set_ylabel("Index (first year = 100)")
    ax.legend()
    ax.grid(alpha=0.25)
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("#### 4. Average performance by five-year period")
    grouped = data.groupby("Period Group", as_index=True).agg(
        Average_Revenue=("Revenue", "mean"),
        Average_EBITDA=("EBITDA", "mean"),
        Average_CapEx=("CapEx", "mean"),
        Average_EBITDA_Margin=("EBITDA Margin", "mean"),
        Average_Revenue_Growth=("Revenue Growth", "mean")
    )
    st.dataframe(grouped.round(2), use_container_width=True)

    fig, ax = plt.subplots(figsize=(10, 4))
    grouped[["Average_Revenue", "Average_EBITDA", "Average_CapEx"]].plot(
        kind="bar", ax=ax, width=0.75
    )
    ax.set_ylabel("Average amount")
    ax.set_xlabel("Financial period")
    ax.legend(["Revenue", "EBITDA", "CapEx"])
    ax.grid(axis="y", alpha=0.25)
    plt.xticks(rotation=0)
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("#### 5. Revenue vs EBITDA relationship")
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.scatter(data["Revenue"], data["EBITDA"], s=65)
    for _, row in data.iterrows():
        ax.annotate(row["Period"], (row["Revenue"], row["EBITDA"]), fontsize=8, alpha=0.8)
    ax.set_xlabel("Revenue")
    ax.set_ylabel("EBITDA")
    ax.grid(alpha=0.25)
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("#### 6. Financial metric summary by period")
    st.caption("Pandas groupby() and agg() calculate the averages for each five-year period.")
    st.dataframe(grouped[["Average_Revenue_Growth", "Average_EBITDA_Margin"]].round(2), use_container_width=True)

with forecast_tab:
    st.markdown("### Three-year financial forecast")
    st.write("Change the assumptions below. The projected figures update automatically.")

    a, b, c = st.columns(3)
    growth = a.number_input("Revenue growth (%)", min_value=-50.0, max_value=100.0, value=7.0, step=0.5)
    margin = b.number_input("EBITDA margin (%)", min_value=0.0, max_value=100.0, value=19.5, step=0.5)
    capex_rate = c.number_input("CapEx as % of revenue", min_value=0.0, max_value=100.0, value=3.2, step=0.2)

    try:
        forecast = make_forecast(data, growth, margin, capex_rate, years=3)
        st.dataframe(forecast, use_container_width=True)

        history = data[["Period", "Revenue"]].copy()
        combined = pd.concat([history, forecast[["Period", "Revenue"]]], ignore_index=True)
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
            data=forecast.to_csv(index=False).encode("utf-8"),
            file_name="DataSync_Financial_Forecast.csv",
            mime="text/csv"
        )
    except Exception as error:
        st.error(str(error))

with data_tab:
    st.markdown("### Financial model data")
    st.dataframe(data, use_container_width=True)
    st.download_button(
        "Download analysed financial data",
        data=data.to_csv(index=False).encode("utf-8"),
        file_name="DataSync_Analysed_Financial_Data.csv",
        mime="text/csv"
    )

st.divider()
st.caption("DataSync is an educational analytics project. Historical patterns and forecasts do not guarantee future performance.")
