# DataSync Financial Analytics

A financial analytics application combining a Spring Boot backend with a Streamlit interface for exploring financial model data, historical performance, and forecast visualisations.

## Components

- **Backend:** Java and Spring Boot REST API
- **Analytics interface:** Streamlit
- **Analysis:** Python and pandas
- **Sample data:** CSV financial model examples
- **Tests:** Java and Python test files

## Project structure

```text
.
├── src/                      # Spring Boot application and tests
├── streamlit_app/             # Streamlit UI, analysis and Python tests
├── sample-data/               # Example CSV datasets
├── pom.xml                    # Maven project configuration
├── mvnw                       # Maven wrapper (Unix)
└── mvnw.cmd                   # Maven wrapper (Windows)
```

## Run the Streamlit application

```bash
cd streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

## Run the backend

```bash
./mvnw spring-boot:run
```

On Windows:

```powershell
.\mvnw.cmd spring-boot:run
```

## Tests

Python tests:

```bash
cd streamlit_app
pytest
```

Backend tests:

```bash
./mvnw test
```

## Sample data

Example CSV files are available in `sample-data/` for trying the analytics workflow.

## Notes

This repository documents the current project implementation. Refer to the source code and tests for the exact implemented behaviour; planned capabilities should not be treated as completed features.
