from __future__ import annotations

import pandas as pd

from src.data import AttendanceData


def test_from_dataframe_normalizes_columns_and_duration():
    data = {
        "Name": ["Alice"],
        "Email Address": ["Alice@example.com"],
        "Status": ["accepted"],
        "Join Time": ["2026-06-12 09:00:00"],
        "Leave Time": ["2026-06-12 09:30:00"],
        "Meeting Subject": ["Team sync"],
    }
    df = pd.DataFrame(data)
    attendance = AttendanceData.from_dataframe(df)

    assert "Participant" in attendance.df.columns
    assert attendance.df.loc[0, "Participant"] == "Alice"
    assert attendance.df.loc[0, "Email"] == "alice@example.com"
    assert attendance.df.loc[0, "Response"] == "Accepted"
    assert attendance.df.loc[0, "DurationMinutes"] == 30.0
    assert attendance.summary()["Accepted"] == 1


def test_filter_by_status_and_subject():
    data = {
        "Name": ["Alice", "Bob"],
        "Email Address": ["a@example.com", "b@example.com"],
        "Status": ["accepted", "declined"],
        "Meeting Subject": ["Team sync", "All hands"],
    }
    attendance = AttendanceData.from_dataframe(pd.DataFrame(data))

    filtered = attendance.filter(status="Accepted")
    assert len(filtered.df) == 1
    assert filtered.df.iloc[0]["Participant"] == "Alice"

    filtered_by_subject = attendance.filter(subject="hands")
    assert len(filtered_by_subject.df) == 1
    assert filtered_by_subject.df.iloc[0]["Participant"] == "Bob"
