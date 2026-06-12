# Outlook Attendance Explorer

A small Python project that reads an Outlook attendance export CSV and builds an interactive HTML dashboard for exploring meeting attendance, response status, and session duration.

## Setup

Install dependencies with `uv`:

```bash
uv run python -m pip install pandas plotly pytest
```

## Run

Generate a report from your attendance CSV:

```bash
uv run python src/main.py --input "Attendance report.csv" --output attendance-report.html
```

Open `attendance-report.html` in a browser to explore the interactive charts and table.

## Tests

```bash
uv run python -m pytest tests
```
