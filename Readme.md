# Rebel Foods - Kitchen Level PNL & Variance Analysis Dashboard

## Project Overview

This project is an interactive Business Intelligence dashboard developed using Python, Streamlit, Pandas, and Plotly for analyzing Kitchen Level Profit & Loss (PNL) data and operational variance trends across multiple kitchen stores.

The dashboard was built as part of a Data Analyst assignment and focuses on providing business insights related to:

* Revenue performance
* EBITDA analysis
* Store-level profitability
* Variance analysis
* Operational efficiency
* Revenue cohort analysis
* Monthly trend analysis

The application enables users to interactively explore the data using filters and visualizations.

---

# Objective of the Project

The main objective of this project is to:

* Analyze kitchen-level business performance
* Identify high-performing and low-performing stores
* Monitor revenue and EBITDA trends
* Analyze variance distribution across stores
* Provide operational insights using interactive dashboards

---

# Technologies Used

| Technology       | Purpose                           |
| ---------------- | --------------------------------- |
| Python           | Core programming language         |
| Pandas           | Data cleaning and analysis        |
| Streamlit        | Interactive dashboard development |
| Plotly           | Interactive visualizations        |
| OpenPyXL         | Reading Excel files               |
| Jupyter Notebook | Exploratory Data Analysis (EDA)   |

---

# Project Structure

```bash
rebel_foods_dashboard/
│
├── Data/
│   └── Kittchen PNL Data.xlsx
│
├── app.py
├── requirements.txt
├── README.md
└── Notebook/analysis.ipynb
```

---

# Dashboard Architecture

The Streamlit application is divided into multiple tabs for better business analysis and user experience.

---

# Dashboard 1 - Kitchen Level PNL Dashboard

This dashboard focuses on overall kitchen performance analysis.

## Features Included

### KPI Cards

* Total Revenue
* Total Orders
* Average EBITDA
* Average Gross Margin

### Revenue Analysis

* Monthly Revenue Trend
* Revenue by City

### EBITDA Analysis

* Average EBITDA by City

### Store Performance Analysis

* Top 10 Stores by Revenue
* Revenue vs EBITDA Scatter Plot

### Interactive Features

* Month Filter
* City Filter
* Store Filter
* Revenue Cohort Filter
* Download Filtered Data Button

---

# Dashboard 2 - Variance Analysis Dashboard

This dashboard focuses on operational variance analysis and store categorization.

## Variance Buckets Created

Stores were categorized into:

* Low Variance
* Medium Variance
* High Variance

based on variance values.

---

## Features Included

### KPI Cards

* Average Variance
* Highest Variance
* Total Stores

### Variance Analysis

* Average Variance by Revenue Cohort
* Store Count by Variance Bucket
* Monthly Variance Trend

### Summary Analysis

* Variance Summary Pivot Table

---

# Data Analysis Workflow

The project workflow included:

1. Data Loading
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Variance Bucket Creation
5. KPI Calculation
6. Data Visualization
7. Dashboard Development
8. Business Insight Generation

---

# Key Business Insights

* Ahmedabad generated the highest revenue among all cities.
* Most stores consistently fall under the Medium Variance category.
* High Variance stores increased during Jan-Feb 2024.
* March 2024 showed improvement in Low Variance store count.
* Revenue distribution remained relatively stable across revenue cohorts.

---

# Installation & Setup

## Step 1 - Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 2 - Run Streamlit Application

```bash
streamlit run app.py
```

---

# Requirements

The project uses the following Python libraries:

```text
pandas==2.3.0
streamlit==1.45.1
plotly==6.1.2
openpyxl==3.1.5
jupyter==1.1.1
```

---

# Author

Chandraprakash Gupta

---
<img width="1900" height="1025" alt="image" src="https://github.com/user-attachments/assets/a8590afb-1621-4f1b-9793-11600399c097" />

# Conclusion

This project demonstrates:

* Data cleaning and preprocessing
* Exploratory Data Analysis
* KPI development
* Interactive dashboard creation
* Business insight generation
* Operational analytics using Python

The dashboard provides a complete analytical view of kitchen-level performance and operational variance trends.
