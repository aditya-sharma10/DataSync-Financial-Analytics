# DataSync — Financial Analytics Dashboard

DataSync is a financial analytics application built around a sample or user-uploaded financial model CSV. It uses Python, pandas, Matplotlib and Streamlit to explore historical company performance, calculate financial ratios, compare multi-year periods and build a basic three-year forecast. A Spring Boot REST API provides an optional CSV file-type validation endpoint.

## Features

- Read the included sample financial model or upload a CSV.
- Validate required columns and numeric fields in Python.
- Optionally call the Spring Boot CSV validation API.
- Calculate EBITDA margin, revenue growth and CapEx as a percentage of revenue.
- Display Revenue and EBITDA trends.
- Display EBITDA margin and CapEx charts.
- Compare indexed Revenue, EBITDA and CapEx performance (first year = 100).
- Summarise average performance across five-year periods.
- Visualise the Revenue vs EBITDA relationship.
- Build a three-year forecast from editable revenue growth, EBITDA margin and CapEx assumptions.
- Download forecast and analysed data as CSV.

## Technology

- Python 3
- Streamlit
- pandas
- Matplotlib
- requests
- Java 17
- Spring Boot 4
- Maven

## Repository structure

```text
.
├── .mvn/wrapper/                 # Maven wrapper configuration
├── src/
│   ├── main/java/                # Spring Boot application and CSV validation API
│   ├── main/resources/           # Backend configuration
│   └── test/java/                # Backend tests
├── sample-data/
│   ├── Sample_Financial_Model.csv
│   └── HUL_Model_Sample.csv
├── streamlit_app/
│   ├── app.py                    # Streamlit dashboard
│   ├── analysis.py               # Data cleaning, ratios and forecasting
│   ├── test_analysis.py          # Python tests
│   ├── requirements.txt
│   └── .streamlit/config.toml    # Dashboard theme
├── pom.xml
└── README_VIVA.md
```

## Run the Streamlit dashboard locally

From the repository root:

```bash
cd streamlit_app
python -m venv .venv
```

Activate the environment and install dependencies:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

**macOS / Linux**
```bash
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL displayed by Streamlit, usually `http://localhost:8501`.

The app opens directly for public portfolio visitors. It uses the included `sample-data/Sample_Financial_Model.csv` by default and supports uploading a CSV with these columns:

```csv
Period,Revenue,EBITDA,CapEx
FY24,10000,1900,320
FY25,10700,2087,342
```

## Run the Spring Boot backend

Install Java 17 and Maven. From the repository root:

```bash
mvn spring-boot:run
```

The backend listens on port `8081` and exposes:

```
POST /api/analysis/validate
```

The Streamlit app can use this endpoint when `DATASYNC_API_BASE_URL` is configured. For a local setup, set it to `http://localhost:8081`. If it is not configured or unavailable, the Python validation and analysis path still works.

**Windows PowerShell**
```powershell
$env:DATASYNC_API_BASE_URL = "http://localhost:8081"
streamlit run app.py
```

**macOS / Linux**
```bash
export DATASYNC_API_BASE_URL="http://localhost:8081"
streamlit run app.py
```

Do not set the API URL to localhost in a hosted Streamlit deployment unless the backend is running in the same network environment. For a separately hosted backend, use its reachable HTTPS base URL.

## Run tests

Python tests:

```bash
cd streamlit_app
python -m unittest -v test_analysis.py
```

Backend tests:

```bash
mvn test
```

## Deploy the public Streamlit demo

This repository is structured for Streamlit Community Cloud.

1. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with GitHub.
2. Select **Create app**.
3. Repository: `aditya-sharma10/DataSync-Financial-Analytics`.
4. Branch: `main`.
5. Main file path: `streamlit_app/app.py`.
6. Deploy.

The dependency file is `streamlit_app/requirements.txt`. The app reads the sample data from the repository's root `sample-data/` directory.

After deployment, copy the public `.streamlit.app` URL into the portfolio website's DataSync demo setting. A local address such as `http://localhost:8501/` is only accessible from the computer running Streamlit and is not a public demo URL.

## Important notes

- The forecast is a simple educational projection, not a full DCF valuation model.
- The sample CSV files are illustrative datasets, not audited company financial statements.
- Forecast outputs depend on the assumptions entered by the user.
- This project is for educational and portfolio demonstration purposes, not investment advice or a prediction of actual company performance.
