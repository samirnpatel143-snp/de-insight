# Automated CSV Data Cleaner

A Python-based data cleaning tool that automatically processes CSV files using Pandas. It standardizes column names, removes unwanted whitespace, handles missing values, eliminates duplicate records, standardizes dates, and saves cleaned datasets.

## Project Overview

Data cleaning is an essential step in every data engineering pipeline. This project automates common data quality tasks and processes multiple CSV files from an input folder.

## Features

- Automatically detects and processes multiple CSV files.
- Standardizes column names.
- Removes leading and trailing whitespace.
- Handles missing values.
- Removes duplicate records.
- Standardizes date formats to `YYYY-MM-DD`.
- Removes records with missing customer IDs.
- Saves cleaned CSV files into an output folder.
- Maintains execution logs.
- Includes automated unit and integration tests using pytest.

## Tech Stack

- Python
- Pandas
- Pytest
- Logging
- pathlib

## Project Structure

```text
automated-csv-data-cleaner/
│
├── data/
│   ├── input/
│   └── output/
│
├── src/
│   ├── __init__.py
│   └── cleaner.py
│
├── tests/
│   └── test_cleaner.py
│
├── logs/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd automated-csv-data-cleaner
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

macOS / Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run

1. Place your CSV files inside `data/input/`.
2. Run the application:

```bash
python3 main.py
```

3. Find the cleaned CSV files inside `data/output/`.
4. Check execution logs inside `logs/data_cleaner.log`.

## Run Automated Tests

Execute:

```bash
python3 -m pytest -v
```

The project currently includes **7 automated tests**, covering individual cleaning functions and the complete cleaning pipeline.

## Example Data Cleaning Operations

| Operation | Before | After |
|---|---|---|
| Column names | Customer ID | customer_id |
| Whitespace | " Rahul " | "Rahul" |
| Missing email | Empty | Unknown |
| Duplicate records | Repeated rows | Unique rows |
| Date format | 12/01/2025 | 2025-01-12 |

## Future Enhancements

- Data quality validation reports.
- Configurable missing-value handling.
- Support for Excel files.
- Database integration.
- Data profiling and summary reports.
- Pipeline scheduling and automation.

## Author

**DE Insight**

Exploring Python, Data Engineering, ETL pipelines, and real-world data engineering projects.