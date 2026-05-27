# Personal Finance Tracker CLI

A simple command-line Personal Finance Tracker built with Python, Typer, and SQLAlchemy.

Track your income and expenses directly from the terminal using a clean and user-friendly CLI interface.

---

## Features

- Add income transactions
- Add expense transactions
- Store transaction data using SQLite
- Categorize transactions
- View all transactions
- Colorized terminal output
- Error handling and validation
- Lightweight and beginner-friendly

---

## Tech Stack

- Python
- Typer
- SQLAlchemy
- SQLite

---

## Project Structure

```bash
personal-finance-tracker/
│
├── budget/
│   ├── __init__.py
│   ├── main.py
│   ├── db.py
│   ├── models.py
│
├── pyproject.toml
├── .gitignore
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/personal-finance-tracker.git
cd personal-finance-tracker
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -e .
```

---

## Usage

### Add Income

```bash
python -m budget.main add 5000 salary --note "May Salary"
```

### Add Expense

```bash
python -m budget.main add -- -450 food --note "Groceries"
```

### View Transactions

```bash
python -m budget.main list
```

---

## Categories

### Income Categories

- salary
- freelance
- investment

### Expense Categories

- food
- transport
- rent
- utilities
- entertainment
- health
- medicine
- other

---

## Example

```bash
python -m budget.main add 5000 salary --note "May Salary"

python -m budget.main add -- -450 food --note "Groceries"

python -m budget.main list
```

---

## Future Improvements

- Monthly summaries
- Expense analytics
- CSV export
- Budget goals
- Charts and graphs
- Flask/React web dashboard

---

## Author

Vedant Patil
