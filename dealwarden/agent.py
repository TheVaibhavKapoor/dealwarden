"""Watches your sales pipeline and tells you which deals need action today."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from . import core
from .core import Action

NAME = "dealwarden"
FILES = ("deals.csv",)
COLUMNS = ["deal", "company", "stage", "value", "last_contact", "next_step", "close_date"]
# stage: (win probability, days of silence allowed)
STAGES = {"lead": (0.1, 14), "qualified": (0.25, 10), "proposal": (0.5, 7),
          "negotiation": (0.75, 4), "won": (1.0, 0), "lost": (0.0, 0)}


def analyse(folder: Path, today: date):
    rows = core.read_csv(folder / "deals.csv", COLUMNS)
    actions, total, weighted, open_count = [], 0.0, 0.0, 0
    for row in rows:
        stage = row["stage"].lower()
        if stage not in STAGES:
            raise core.DataError(f"{row['_where']}: stage must be one of {', '.join(STAGES)}")
        if stage in ("won", "lost"):
            continue
        value = core.as_number(row, "value")
        chance, quiet_limit = STAGES[stage]
        open_count += 1
        total += value
        weighted += value * chance
        label = f"{row['deal']} ({row['company']})"
        weight = int(value * chance // 1000)
        silent = (today - core.as_date(row, "last_contact")).days
        if silent > quiet_limit:
            actions.append(Action(60 + weight, f"Follow up on {label}",
                                  f"No contact for {silent} days; the limit for {stage} is {quiet_limit}."))
        if row["close_date"] and core.as_date(row, "close_date") < today:
            actions.append(Action(80 + weight, f"Reset the close date for {label}",
                                  f"It passed on {row['close_date']} and the deal is still open."))
        if not row["next_step"]:
            actions.append(Action(50 + weight, f"Set a next step for {label}", "No next step is recorded."))
    summary = [f"Open deals: {open_count}", f"Open pipeline: {total:,.0f}",
               f"Stage-weighted forecast: {weighted:,.0f}"]
    return summary, actions


def write_demo(folder: Path, today: date) -> None:
    d = lambda n: core.days_ago(today, n)
    core.write_csv(folder / "deals.csv", COLUMNS, [
        ["Annual license", "Example Retail", "negotiation", 48000, d(9), "Send revised terms", d(-6)],
        ["Pilot rollout", "Sample Logistics", "proposal", 22000, d(2), "", d(-20)],
        ["Support renewal", "Demo Health", "qualified", 9000, d(3), "Book review call", d(4)],
        ["Data add-on", "Placeholder Labs", "lead", 5000, d(30), "Send case study", d(-45)],
        ["Starter plan", "Fictional Foods", "won", 3000, d(1), "", d(1)],
    ])
