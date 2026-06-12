from __future__ import annotations

from pathlib import Path

import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio

from .data import AttendanceData


class AttendanceReport:
    def __init__(self, attendance: AttendanceData, title: str = "Outlook Attendance Explorer"):
        self.attendance = attendance
        self.title = title

    def _build_pie(self) -> go.Figure:
        df = self.attendance.df
        if "Response" in df.columns and not df["Response"].empty:
            counts = df["Response"].value_counts().sort_index()
            return px.pie(
                names=counts.index.astype(str),
                values=counts.values,
                title="Response distribution",
            )
        return go.Figure(go.Pie(labels=["No data"], values=[1], title="Response distribution"))

    def _build_duration_histogram(self) -> go.Figure:
        df = self.attendance.df
        if "DurationMinutes" in df.columns and not df["DurationMinutes"].dropna().empty:
            return px.histogram(
                df,
                x="DurationMinutes",
                nbins=20,
                title="Session duration (minutes)",
                labels={"DurationMinutes": "Duration (min)"},
            )
        return go.Figure(go.Bar(x=["No data"], y=[1], name="Duration"))

    def _build_table(self) -> go.Figure:
        df = self.attendance.df.copy()
        if df.empty:
            return go.Figure(go.Table(header=dict(values=["No data"]), cells=dict(values=[[""]])))

        columns = [col for col in ["Participant", "Email", "Response", "Subject", "Joined", "Left", "DurationMinutes"] if col in df.columns]
        values = [
            df[col].astype(str).fillna("")
            for col in columns
        ]
        return go.Figure(
            go.Table(
                header=dict(values=columns, fill_color="#1f77b4", font=dict(color="white", size=12)),
                cells=dict(values=values, fill_color="#f8f8f8"),
            )
        )

    def to_html(self) -> str:
        figures = [self._build_pie(), self._build_duration_histogram(), self._build_table()]

        # Render each figure as an HTML fragment (no full document) and include plotly.js once.
        fragments = []
        for i, fig in enumerate(figures):
            include_js = "cdn" if i == 0 else False
            frag = pio.to_html(fig, full_html=False, include_plotlyjs=include_js)
            fragments.append(frag)

        body = "\n".join(fragments)

        html = (
            "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"utf-8\">\n"
            f"<title>{self.title}</title>\n"
            "</head>\n<body>\n"
            f"{body}\n"
            "</body>\n</html>"
        )

        return html

    def save(self, path: str | Path) -> None:
        html = self.to_html()
        output_path = Path(path)
        output_path.write_text(html, encoding="utf-8")
