# DataSync - Financial Analytics Viva Notes

## What does the project do?
DataSync reads a company's historical financial data from a CSV file. It displays charts, calculates financial ratios, groups years to compare performance and creates a simple three-year forecast.

## Which technologies are used?
- Python performs the calculations.
- Pandas reads and analyses the CSV data.
- Matplotlib creates the graphs.
- Streamlit displays the dashboard.
- Spring Boot checks the uploaded file type.

## What are the input columns?
Period, Revenue, EBITDA and CapEx.

## What is groupby?
`groupby()` divides rows into groups based on a common value. In this project, financial years are grouped into five-year periods so their average performance can be compared.

## What is agg?
`agg()` applies summary calculations to each group. We use it to calculate average Revenue, EBITDA, CapEx, EBITDA margin and revenue growth.

## What does pct_change do?
`pct_change()` calculates the percentage change between the current row and the previous row. We use it to calculate year-on-year revenue growth.

## What is EBITDA margin?
EBITDA Margin = EBITDA / Revenue × 100. It shows how much EBITDA the company earns from each unit of revenue, expressed as a percentage.

## What is CapEx as a percentage of revenue?
CapEx / Revenue µ 100. It shows how much of revenue is spent on capital expenditure.

## Why use an indexed chart?
Revenue, EBITDA and CapEx have different scales. The indexed chart sets each metric's first year to 100, making their growth trends easier to compare.

## How does the forecast work?
The user enters revenue growth, EBITDA margin and CapEx percentage. Python uses these assumptions to calculate the next three years.

## Is this a DCF model?
No. It is a simple financial forecast, not a complete DCF valuation model.

## What does Spring Boot do?
Spring Boot checks whether an uploaded file is a CSV. Pandas and Python perform the financial analysis.
