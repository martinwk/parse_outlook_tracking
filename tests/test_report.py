from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.data import AttendanceData
from src.report import AttendanceReport


def test_report_generates_html_and_saves(tmp_path: Path):
    data = {
        "Name": ["Alice"],
        "Email Address": ["alice@example.com"],
        "Status": ["Accepted"],
        "Join Time": ["2026-06-12 09:00:00"],
        "Leave Time": ["2026-06-12 09:20:00"],
        "Meeting Subject": ["Team demo"],
    }
    attendance = AttendanceData.from_dataframe(pd.DataFrame(data))
    report = AttendanceReport(attendance, title="Test Report")

    html = report.to_html()
    assert "Plotly" in html
    assert "Test Report" in html

    output_file = tmp_path / "attendance.html"
    report.save(output_file)
    assert output_file.exists()
    assert output_file.read_text(encoding="utf-8").startswith("<!DOCTYPE html>")
