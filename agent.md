# Outlook Attendance Explorer
> **Maintenance:** Keep this file and `README.md` in sync. Update both whenever the project design, architecture, data flow, or feature set changes.
>
> **Agent note:** Ensure `agent.md` and `README.md` are kept in sync; mirror any documentation changes to both files before finishing work.

## What this is

A lightweight Python tool that reads an Outlook attendance report CSV and generates an interactive HTML dashboard for exploring and filtering attendance data.

This project is for analysts and event owners who need to inspect attendee participation, response status, and attendance trends from Outlook meeting exports.

**Language:** English
**Timezone:** UTC
**Locale:** en-US

---

## Architecture

The project is a simple Python-based data processing and visualization pipeline.

- `pandas` is used to load, clean, and filter the exported attendance CSV.
- `plotly` is used to build interactive charts and tables.
- A generated offline HTML page is the primary user interface, so the tool can be opened directly in a browser.

```text
parse_outlook_tracking/
  agent.md
  agent.md.template
  Attendance report.csv
  src/
    main.py
    data.py
    report.py
  tests/
    test_data.py
    test_report.py
```

---

## Data flow

The main flow is:

1. Load the exported Outlook attendance CSV.
2. Clean and normalize columns like participant name, email, status, join/leave times.
3. Apply filters for date, meeting subject, attendee status, or other metadata.
4. Build interactive charts and tables with Plotly.
5. Export the result as a standalone HTML dashboard.

```text
CSV input -> pandas DataFrame -> filtering/aggregation -> Plotly figures -> HTML output
```

---

## Core models

| Model | Purpose |
| --- | --- |
| `AttendanceRecord` | Holds one attendee row from the Outlook report. |
| `AttendanceData` | Encapsulates the parsed DataFrame and filter helpers. |
| `AttendanceReport` | Renders the interactive Plotly HTML report. |

---

## Design decisions

- Use `pandas` for CSV parsing and data transformation because it is robust for tabular Outlook exports.
- Use `plotly` for interactive exploration so users can filter and inspect results in the browser.
- Generate a standalone HTML file to avoid requiring a complex frontend framework.
- Use `uv` as the preferred command runner instead of `pip` for commands and dependency execution.

---

## Current state

**Complete:**
- Project concept defined.
- Core data flow and visualization approach selected.

**In progress:**
- Implementation of the CSV parser and filter layer.
- HTML report generation.
- Automated tests for data parsing and filtering.

**API contract (if applicable):**

- `GET /` — not yet implemented; the current product is a generated HTML report.

**Test coverage:**
- Not available yet; tests should be added alongside implementation.

Key TODO:
- Create `src/main.py` to read `Attendance report.csv` and generate the HTML dashboard.
- Add `src/data.py` for parsing and filtering logic.
- Add `src/report.py` for Plotly report generation.
- Add tests in `tests/` for CSV parsing and data filtering.

---

## Development guidelines

**Test-driven development:** Write tests before implementing new functionality whenever possible. Start with failing tests, make them pass, then refactor.

**Commit messages:** Always write in English.

**Pre-commit quality check:** Review changes before committing by checking `git diff HEAD` and assessing:

1. Code quality — readability, simplicity, robustness, consistency.
2. Test coverage — ensure new logic has tests for happy path and edge cases.

**If any findings are reported:** do not commit without user approval.

## Terminal

Preferred shell: bash

## Running the project

**Development:**

```bash
uv run python src/main.py --input "Attendance report.csv" --output report.html
```

**Tests:**

```bash
uv run python -m pytest tests
```

---

## Key files

- `src/main.py` — entry point for generating the interactive attendance report.
- `src/data.py` — CSV parsing and filter helpers.
- `src/report.py` — Plotly HTML report generation.
- `tests/` — unit tests for data parsing and report generation.
