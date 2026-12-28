# IQR Outlier Review

Use interquartile-range fences to identify values that may deserve closer review.

## Live Streamlit app

[Open IQR Outlier Review](https://iqr-outlier-review-hbun2xwjzmnisktcnjsrwu.streamlit.app/)

## Overview

The IQR is the distance between the 75th and 25th percentiles. Fences based on the IQR are less affected by extreme observations than mean-and-standard-deviation rules.

## Features

- Upload a CSV or use the bundled sample.
- Choose a numeric field and adjust the IQR multiplier.
- See quartiles, fences, a box plot, and flagged rows.
- Download the candidate rows for review.

## Method

IQR fences: Q1 - multiplier x IQR and Q3 + multiplier x IQR.

## Flow diagram

```mermaid
flowchart TD
  A[Load retail CSV] --> B[Choose numeric column and multiplier]
  B --> C[Calculate Q1, Q3, and IQR]
  C --> D[Build lower and upper fences]
  D --> E[Plot and review flagged rows]
```

**In simple English:** Follow the arrows from the CSV input through the analysis to the report or visualization.

## Concepts and tools in simple English

- **Quartiles:** values that split ordered data into four parts.
- **IQR:** the middle-half spread, calculated as Q3 minus Q1.
- **Fences:** adjustable limits used to find values that may need review.

- **Python:** the programming language used for the app and analysis.
- **Streamlit:** turns Python code into an interactive web page.
- **Pandas:** reads CSV files and works with rows and columns.
- **NumPy:** supports numeric calculations.
- **Matplotlib and Seaborn:** create charts where the project needs them.

## Dataset and input requirements

`retail_customer_orders.csv` contains 1,200 **synthetic** retail-order records created for learning; it is not real customer data. The app loads the copy in this project folder when no upload is provided.

At least one numeric column with valid values is needed.

Sample columns: `CustomerAge`, `AnnualIncome`, `ItemsCount`, `DiscountRate`, `DeliveryDays`, `City`, `OrderChannel`, `ProductCategory`, `Membership`, and `OrderValue`.

## Technology

Python, Streamlit, Pandas, NumPy, Matplotlib, and Seaborn

## Run locally

Python 3.10 or later is recommended.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate` instead of the PowerShell activation command. Streamlit prints the local URL when the app starts.

Open `app.ipynb` in VS Code or Jupyter for the project guide, sample data, data preview, and code arranged in setup, input, and analysis cells. Use `app.py` as the runnable Streamlit entry point.

## Repository contents

```text
.
|-- app.py
|-- app.ipynb
|-- retail_customer_orders.csv
|-- requirements.txt
|-- README.md
`-- .gitignore
```

## Interpretation and limitations

Fence results are candidates for investigation, not proof of errors. The choice of multiplier and context matter.

This is an educational example. Review data quality and domain context before using results to make decisions.
