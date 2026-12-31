# 🎓 Synthetic Campus Event Expenses & Budgets (PKR)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Dataset](https://img.shields.io/badge/Dataset-Synthetic-success?style=for-the-badge)
![Currency](https://img.shields.io/badge/Currency-PKR-006600?style=for-the-badge)
[![Dataset License: CC0](https://img.shields.io/badge/Dataset_License-CC0_1.0-brightgreen?style=for-the-badge)](./LICENSE-DATA.md)
[![Kaggle](https://img.shields.io/badge/Download_Dataset-Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/muhammadhamza2127/synthetic-campus-event-expenses-and-budgets-pkr)

## 📖 Overview

A synthetic dataset simulating university campus event budgets and expenses in Pakistani Rupees (PKR).

This project provides a practical environment for learning data cleaning, exploratory data analysis (EDA), financial analysis, and data visualization using Python and Pandas.

All records are fictional and generated for educational purposes.

## 📊 Dataset Summary

| Feature | Details |
|---|---|
| Total Events | 18 |
| Total Expense Records | 312 |
| Unique Transactions | 300 |
| Duplicate Records | 12 |
| Missing Expense Amounts | 8 |
| Missing Vendor Codes | 10 |
| Currency | PKR |
| File Format | CSV |
| Dataset Type | Synthetic |
| Random Seed | 2026 |

## 📂 Repository Structure

```text
synthetic-campus-event-expenses-pkr/
│
├── README.md
├── campus_events.csv
├── campus_expenses_raw.csv
├── generate_dataset.py
├── Campus-Event-Expenses-EDA.ipynb
├── expense-summary.png
├── event-budgets.png
└── missing-receipts.png
```

## 📋 Data Dictionary

### 1. campus_events.csv

Contains information about 18 simulated university events.

| Column | Description |
|---|---|
| event_id | Unique event identifier |
| event_type | Category of the event |
| event_date | Scheduled event date |
| planned_budget_pkr | Allocated event budget in PKR |
| expected_attendees | Expected number of attendees |

### 2. campus_expenses_raw.csv

Contains expense requests associated with campus events.

| Column | Description |
|---|---|
| transaction_id | Transaction identifier |
| event_id | Reference to the associated event |
| expense_date | Expense request date |
| expense_category | Category of expenditure |
| amount_pkr | Requested expense amount in PKR |
| payment_method | Method of payment |
| approval_status | Approved, pending or rejected |
| receipt_available | Receipt availability |
| vendor_code | Fictional vendor identifier |

## 🧹 Data Cleaning Challenges

The dataset intentionally includes common data quality issues to provide practical learning opportunities.

- Duplicate transaction records
- Missing expense amounts
- Missing vendor identifiers
- Inconsistent capitalization
- Extra whitespace in categorical values

## 🚀 Getting Started

### Install Dependencies

```bash
pip install pandas matplotlib seaborn
```

### Load the Dataset

```python
import pandas as pd

events = pd.read_csv("campus_events.csv")
expenses = pd.read_csv("campus_expenses_raw.csv")

print(events.head())
print(expenses.head())
```

### Explore Data Quality

```python
print(expenses.info())

print(expenses.isnull().sum())

print("Duplicate records:", expenses.duplicated().sum())
```

### Clean and Merge Data

```python
expenses = expenses.drop_duplicates().copy()

expenses["expense_category"] = (
    expenses["expense_category"]
    .str.strip()
    .str.title()
)

df = expenses.merge(
    events,
    on="event_id",
    how="left",
    validate="many_to_one"
)

print(df.head())
```

## 🔍 Exploratory Data Analysis

Potential research questions include:

- Which expense categories have the highest approved costs?
- Which events exceed their planned budgets based on known approved amounts?
- Which event types have the most missing receipts?
- How are expenses distributed across payment methods?
- What percentage of expense requests are approved?
- How does expected attendance relate to planned budgets?

Missing amounts should be treated as unknown. Approved expenses do not necessarily represent completed payments.

## 📈 Analysis & Visualizations

[![View Notebook](https://img.shields.io/badge/View_EDA_Notebook-Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](./Campus-Event-Expenses-EDA.ipynb)

### 1. Expense Summary

![Expense Summary](./expense-summary.png)

- 244 approved expense requests
- 47 pending expense requests
- 9 rejected expense requests
- Equipment Rental has the highest known approved
  amount at PKR 150,000.

### 2. Event Budget Comparison

![Budget Comparison](./event-budgets.png)

A comparison of planned event budgets against
known approved expense amounts across all 18 events.

### 3. Missing Receipts Analysis

![Missing Receipts](./missing-receipts.png)

Percentage of expense requests without recorded
receipts across different event types.

## 💡 Key Findings

| Metric | Result |
|---|---|
| Unique Transactions | 300 |
| Approved Requests | 244 |
| Approval Rate | 81.33% |
| Pending Requests | 47 |
| Rejected Requests | 9 |
| Highest Approved Expense Category | Equipment Rental |
| Equipment Rental Amount | PKR 150,000 |

All findings are based on synthetic data.
## 🛠️ Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Kaggle

## 💡 Potential Applications

- Data Cleaning Practice
- Exploratory Data Analysis
- Budget Monitoring
- Financial Data Visualization
- Feature Engineering
- Educational Machine Learning Experiments
- Dashboard Development

## 🔄 Reproducibility

The dataset was generated using an AI-assisted Python script with a fixed random seed of 2026.

The generation script is included in this repository.

```bash
python generate_dataset.py
```

## 📥 Download Dataset

The dataset is publicly available on Kaggle.

[Download from Kaggle](https://www.kaggle.com/datasets/muhammadhamza2127/synthetic-campus-event-expenses-and-budgets-pkr)

## ⚠️ Disclaimer

This dataset is entirely synthetic and created for educational purposes.

It contains no actual university, student, organization, vendor or financial transaction records. It should not be used for real-world financial decisions.

## 👨‍💻 Author

**Muhammad Hamza**

[![GitHub](https://img.shields.io/badge/GitHub-Hamza--2107-181717?style=for-the-badge&logo=github)](https://github.com/Hamza-2107)

[![Kaggle](https://img.shields.io/badge/Kaggle-Muhammad_Hamza-20BEFF?style=for-the-badge&logo=kaggle)](https://www.kaggle.com/muhammadhamza2127)

---

⭐ If you find this dataset useful, consider starring this repository.
