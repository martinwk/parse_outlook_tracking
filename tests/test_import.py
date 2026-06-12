from __future__ import annotations

import pandas as pd
from pathlib import Path

from src.data import AttendanceData


def test_import_extracts_invite_and_fields_from_dataframe():
    data = {
        "Meeting Subject": ["Project Kickoff"],
        "Name": ["Alice"],
        "Email Address": ["alice@dept.example.com"],
        "Status": ["Accepted"],
        "Required/Optional": ["Required"],
        "Join Time": ["2026-06-12 10:00:00"],
        "Leave Time": ["2026-06-12 10:45:00"],
    }
    df = pd.DataFrame(data)
    attendance = AttendanceData.from_dataframe(df)

    # Invite should be captured from Meeting Subject
    assert "Invite" in attendance.df.columns
    assert attendance.df.loc[0, "Invite"] == "Project Kickoff"

    # Participant and email
    assert attendance.df.loc[0, "Participant"] == "Alice"
    assert attendance.df.loc[0, "Email"] == "alice@dept.example.com"

    # Required/Optional extraction
    assert "RequiredOptional" in attendance.df.columns
    assert attendance.df.loc[0, "RequiredOptional"] == "Required"

    # Company extraction: everything after @ and before the final dot
    assert "Company" in attendance.df.columns
    assert attendance.df.loc[0, "Company"] == "dept.example"

    # Duration computed
    assert attendance.df.loc[0, "DurationMinutes"] == 45.0
