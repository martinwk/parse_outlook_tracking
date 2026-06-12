from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable
from pathlib import Path
import re

import pandas as pd


DEFAULT_STATUS_ORDER = ["Accepted", "Tentative", "Declined", "None"]


@dataclass(frozen=True)
class AttendanceData:
    df: pd.DataFrame

    @classmethod
    def from_csv(cls, path: str | Path) -> "AttendanceData":
        dataframe = pd.read_csv(path, encoding="utf-8-sig")
        return cls.from_dataframe(dataframe)

    @classmethod
    def from_dataframe(cls, df: pd.DataFrame) -> "AttendanceData":
        normalized = cls._normalize_columns(df.copy())
        return cls(normalized)

    @staticmethod
    def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
        if df.columns.str.contains("\r|\n").any():
            df.columns = df.columns.str.replace("\r", "", regex=False).str.replace("\n", "", regex=False)

        df.columns = df.columns.str.strip()
        df = df.rename(columns={
            col: col.strip()
            for col in df.columns
        })

        text_columns = [col for col in df.columns if df[col].dtype == object]
        for col in text_columns:
            df[col] = df[col].astype(str).str.strip().replace("nan", "")

        for datetime_col in ["Join Time", "Leave Time", "Meeting Start", "Meeting End"]:
            if datetime_col in df.columns:
                df[datetime_col] = pd.to_datetime(df[datetime_col], errors="coerce")

        if "Status" in df.columns:
            df["Status"] = df["Status"].replace("", "None").fillna("None")
            df["Status"] = df["Status"].astype(str).str.title()

        if "Email Address" in df.columns:
            df["Email Address"] = df["Email Address"].str.lower()

        df = df.rename(columns={
            "Name": "Participant",
            "Email Address": "Email",
            "Status": "Response",
            "Join Time": "Joined",
            "Leave Time": "Left",
            "Meeting Subject": "Subject",
            "Meeting Start": "Start",
            "Meeting End": "End",
        })

        # Invitation / invite name
        if "Subject" in df.columns and "Invite" not in df.columns:
            df["Invite"] = df["Subject"]

        # Required/Optional attendee indicator - look for common column names
        req_cols = [c for c in df.columns if c.lower().replace(" ", "") in ("required/optional", "requiredoptional", "type", "attendeetype")]
        if req_cols:
            col = req_cols[0]
            df["RequiredOptional"] = df[col].astype(str).str.title().replace({"Nan": ""}).fillna("")

        # Extract company from email: everything after @ and before the final dot
        if "Email" in df.columns:
            def extract_company(email: str) -> str:
                try:
                    domain = email.split("@", 1)[1]
                    # remove portions after the last dot (tld)
                    company_part = domain.rsplit(".", 1)[0]
                    return company_part
                except Exception:
                    return ""

            df["Company"] = df["Email"].astype(str).apply(extract_company)

        if "Joined" in df.columns and "Left" in df.columns:
            df["DurationMinutes"] = (
                df["Left"] - df["Joined"]
            ).dt.total_seconds().div(60).clip(lower=0)

        if "Response" in df.columns:
            df["Response"] = pd.Categorical(
                df["Response"],
                categories=[*DEFAULT_STATUS_ORDER, *sorted(set(df["Response"]) - set(DEFAULT_STATUS_ORDER))],
                ordered=True,
            )

        return df

    def filter(
        self,
        status: str | Iterable[str] | None = None,
        subject: str | None = None,
        email: str | None = None,
    ) -> "AttendanceData":
        filtered = self.df
        if status is not None:
            values = [status] if isinstance(status, str) else list(status)
            filtered = filtered[filtered["Response"].isin(values)]

        if subject is not None:
            filtered = filtered[filtered["Subject"].astype(str).str.contains(subject, case=False, na=False)]

        if email is not None:
            filtered = filtered[filtered["Email"].astype(str).str.contains(email, case=False, na=False)]

        return AttendanceData(filtered.copy())

    def summary(self) -> dict[str, int]:
        if "Response" not in self.df.columns:
            return {}
        return self.df["Response"].value_counts(dropna=False).to_dict()

    def column_names(self) -> list[str]:
        return list(self.df.columns)
