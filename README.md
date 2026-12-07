# Personal Expense & Budget Tracker

A command-line Python app to record income and expenses and view a balance report. Records are kept in memory only.

## Setup (Fedora / Linux)

```bash
cd expense-tracker
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python expense_tracker.py
```

If `venv` or `pip` is missing: `sudo dnf install python3-pip`

If you use fish: `source .venv/bin/activate.fish`

Leave the environment with `deactivate`.
