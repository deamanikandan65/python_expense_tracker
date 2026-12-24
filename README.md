# Expense Tracker

A simple command-line expense tracker written in Python. Log what you spend, categorise it, set a budget, and see spending insights. Data is stored in a plain CSV file, so you can open it in Excel or Google Sheets.

## Features

- Add expenses with automated day and date defaults (`DD-MM-YYYY`), item, category, and amount
- View all expenses with a running total
- Search expenses by day or by category
- Set a budget limit with a visual progress bar, 80% heads-up alerts, and overspending warnings
- Spending insights showing total count, average expense, biggest purchase, and top spending category
- Undo the most recent expense (updates the CSV file cleanly)
- Input validation for amounts (re-prompts on non-numeric or non-positive values)

## Requirements

Python 3.x (no third-party packages needed—uses `csv`, `os`, and `datetime`).

## Usage

```bash
python expense_tracker.py
