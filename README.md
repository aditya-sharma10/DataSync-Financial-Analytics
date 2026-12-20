# DataSync Financial Analytics

DataSync is an educational financial analytics application that combines a Spring Boot CSV validation API with a Streamlit dashboard for historical analysis and assumption-driven forecasting.

## Features

- CSV input with required financial fields: `Period`, `Revenue`, `EBITDA`, and `CapEx`.
- Input validation through the Spring Boot REST endpoint.
- Python and pandas calculations for EBITDA margin, CapEx as a percentage of revenue, and revenue growth.
- Historical trend charts and five-year period summaries.
- Three-year forecast based on editable revenue growth, EBITDA margin, and CapEx assumptions.
- CSV downloads for analysed data and forecast output.

## Technology

- **Backend:** Java 17, Spring Boot 4, Maven
- **Analytics UI:** Python, Streamlit
- **Data processing:** pandas
- **Visualisation:** Matplotlib
- **Testing:** Spring Boot Test and Python unittest/pytest-compatible tests

## Repository structure

```text
.
├── src/
│   ├── main/java/                 # Spring Boot application and CSV validation API
│   ├── main/resources/            # Application configuration
│   └── test/java/                 # Backend tests
├── streamlit_app/
│   ├── app.py                     # Streamlit dashboard
│   ├── analysis.py                # Financial data preparation and forecasting
│   ├── test_analysis.py           # Python analysis tests
│   ├── requirements.txt
│   └── .streamlit/config.toml     # Streamlit theme
├── sample-data/                   # Example financial CSV files
├── pom.xml
└── README_VIVA.md                 # Viva preparation notes
```

## Run the Streamlit dashboard

From the repository root:

```bash
cd streamlit_app
python -m venv .venv
```

Activate the environment, then install dependencies:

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

The dashboard includes a sample financial dataset. You can also upload a CSV with the required columns listed above.

## Run the Spring Boot backend

Install Java 17 and Apache Maven, then run from the repository root:

```bash
mvn spring-boot:run
```

The API is configured to use port `8081`. The CSV validation endpoint is:

```
POST http://localhost:8081/api/analysis/validate
```

The Streamlit dashboard can still perform the analysis directly when the backend is unavailable.

## Run tests

Python tests:

```bash
cd streamlit_app
python -m unittest
```

Backend tests:

```bash
mvn test
```

## Sample data

Two example CSV datasets are provided in `sample-data/`. They are illustrative datasets for demonstrating the application's analysis workflow, not audited company financial statements.

## Project status

This repository represents an educational project. Forecast outputs are assumption-driven scenarios, not investment recommendations or predictions of actual company performance. Check the source code and tests for the exact implemented behaviour; ideas not present in the code should be treated as future work.


## Deploy the public Streamlit demo

This repository is configured for Streamlit Community Cloud.

1. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with GitHub.
2. Select **Create app**.
3. Choose this repository: `aditya-sharma10/DataSync-Financial-Analytics`.
4. Select branch: `main`.
5. Set the main file path to: `streamlit_app/app.py`.
6. Deploy the app.

The dependency file is `streamlit_app/requirements.txt`. The app loads the bundled CSV files from the repository's `sample-data/` directory, so no local file path or separate upload is required for the initial demo.

The public dashboard opens directly without an employee-code gate. Visitors can explore the bundled sample datasets, upload their own CSV, inspect historical charts, adjust forecast assumptions, and download generated CSVs.

After deployment, copy the public `.streamlit.app` URL and use it in the portfolio site's DataSync demo configuration. A local address such as `http://localhost:8501/` is only accessible from the computer running Streamlit and is not a public demo URL.
