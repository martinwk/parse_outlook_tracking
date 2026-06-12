from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from .data import AttendanceData
from .report import AttendanceReport


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate an interactive attendance inspection HTML report from an Outlook export CSV."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to the exported Outlook attendance CSV file.",
    )
    parser.add_argument(
        "--output",
        default="attendance-report.html",
        help="Path to the generated HTML report.",
    )
    parser.add_argument(
        "--title",
        default="Outlook Attendance Explorer",
        help="Title for the generated report.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        print(f"Error: Input file does not exist: {input_path}")
        return 1

    try:
        df = pd.read_csv(input_path, encoding="utf-8-sig")
    except Exception as exc:
        print(f"Error reading CSV: {exc}")
        return 2

    attendance = AttendanceData.from_dataframe(df)
    report = AttendanceReport(attendance, title=args.title)
    report.save(output_path)

    print(f"Generated interactive report: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
