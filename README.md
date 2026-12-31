# Synthetic Campus Event Expenses & Budgets

A beginner-friendly, fully fictional dataset for practicing data cleaning, exploratory data analysis, joins, spending summaries, and visualization in Python/Pandas.

## Provenance
Generated for educational practice with an AI-assisted Python script and random seed 2026. **No actual university, society, student, company, vendor or payment records are included.** Values and relationships are simulated and should not be interpreted as real financial activity or used for real-world predictions. Apply the **Synthetic** tag if publishing on Kaggle.

## Files

- `campus_events.csv`: 18 simulated events.
- `campus_expenses_raw.csv`: 312 expense records, representing 300 unique fictional transactions plus 12 intentional exact duplicate rows.
- `generate_dataset.py`: Reproducible data generation and basic validation.
- `README.md`: Data dictionary and analysis questions.

## Data dictionary

### campus_events.csv
| Column | Meaning |
|---|---|
| event_id | Unique fictional event ID |
| event_type | Event category, e.g. seminar or workshop |
| event_date | Scheduled event date (YYYY-MM-DD) |
| planned_budget_pkr | Fictional allocated event budget in Pakistani rupees |
| expected_attendees | Simulated expected attendance, not actual turnout |

### campus_expenses_raw.csv
| Column | Meaning |
|---|---|
| transaction_id | Fictional transaction ID; repeated for duplicates |
| event_id | Join key to campus_events.csv |
| expense_date | Fictional date on which the expense request was recorded |
| expense_category | Spending category; some entries intentionally contain inconsistent formatting |
| amount_pkr | Requested expense amount in Pakistani rupees; some entries blank |
| payment_method | Cash, bank transfer, or mobile wallet |
| approval_status | Approved, pending, or rejected; approval does not establish payment |
| receipt_available | Whether a receipt is recorded in this fictional example |
| vendor_code | Anonymous fictional supplier identifier; some entries blank |

## Intentional quality issues
- 12 exact duplicates.
- 8 missing amounts.
- 10 missing vendor codes.
- Some lowercased categories and extra whitespace.

## Beginner questions
1. How many records and unique transactions are there?
2. What missing values and exact duplicates exist?
3. Which categories have the highest total approved expense amounts?
4. Which events' known approved amounts exceed their planned budgets? Identify unknown amounts as a limitation.
5. Which event types have the most missing receipts?
6. How do expense amounts and categories vary across events?

Clean duplicate rows and standardize category text before computing totals. Missing amounts are unknown, not necessarily zero. Do not mix pending or rejected expense requests into an approved-expense total.

## Suggested Kaggle metadata
Title: Synthetic Campus Event Expenses and Budgets (PKR)
Tags: Synthetic, Education, Data Cleaning, Exploratory Data Analysis, Finance
Description: A reproducible, synthetic campus event finance dataset with 18 fictional events and 312 expense records. Includes deliberate duplicates, missing values and inconsistent category labels for beginner data cleaning, exploratory analysis and budget comparisons in Python and Pandas. No real people or institutions are represented.

The files are generated from fictional values; choose a dataset license in line with Kaggle's terms and your sharing preference. For open educational reuse, CC0 is one option if you choose to dedicate the original generated data under it.
