"""Watches your sales pipeline and tells you which deals need action today."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from . import core
from .core import Action, Field, Table

NAME = "dealwarden"
COLOUR = "#22c55e"
STAGES = ("lead", "qualified", "proposal", "negotiation", "won", "lost")
TABLES = (Table("deals.csv", (
    Field("deal", "deal name", required=True, aliases=("Deal Name", "Opportunity Name", "Title", "Name")),
    Field("company", "customer", aliases=("Company Name", "Associated Company", "Account Name", "Organization")),
    Field("stage", "pipeline stage", "choice", True, ("Deal Stage", "Status"), STAGES,
          (("closed won", "won"), ("closed lost", "lost"), ("new", "lead"), ("prospecting", "lead"),
           ("qualification", "qualified"), ("proposal sent", "proposal"), ("negotiation/review", "negotiation"))),
    Field("value", "deal amount", "number", aliases=("Amount", "Deal Value")),
    Field("last_contact", "date of last contact", "date",
          aliases=("Last Contacted", "Last Activity Date", "Last Contact Date")),
    Field("next_step", "what happens next", aliases=("Next Step", "Next Activity")),
    Field("close_date", "expected close date", "date", aliases=("Close Date", "Expected Close Date", "Closing Date")),
)),)
DEFAULTS = {
    "lead_quiet_days": 14, "qualified_quiet_days": 10, "proposal_quiet_days": 7, "negotiation_quiet_days": 4,
    "lead_win_percent": 10, "qualified_win_percent": 25, "proposal_win_percent": 50, "negotiation_win_percent": 75,
}


def open_deals(folder: Path):
    return [r for r in core.read_table(folder, TABLES[0]) if r["stage"] not in ("won", "lost")]


def analyse(folder: Path, today: date, settings: dict):
    actions, total, weighted = [], 0.0, 0.0
    rows = open_deals(folder)
    for row in rows:
        stage = row["stage"]
        value = float(row["value"] or 0)
        chance = min(settings[f"{stage}_win_percent"], 100) / 100
        limit = settings[f"{stage}_quiet_days"]
        total += value
        weighted += value * chance
        label = f"{row['deal']} ({row['company']})" if row["company"] else row["deal"]
        weight = min(int(value * chance // 10000), 9)
        if not row["last_contact"]:
            actions.append(Action(62 + weight, f"Make first contact on {label}", "No contact is recorded."))
        else:
            silent = core.age(today, row["last_contact"])
            if silent > limit:
                actions.append(Action(65 + weight, f"Follow up on {label}",
                                      f"No contact for {silent} days; the limit for {stage} is {limit:g}."))
        if row["close_date"] and core.age(today, row["close_date"]) > 0:
            actions.append(Action(80 + weight, f"Reset the close date for {label}",
                                  f"It passed on {row['close_date']} and the deal is still open."))
        if not row["next_step"]:
            actions.append(Action(55 + weight, f"Set a next step for {label}", "No next step is recorded."))
    summary = [f"Open deals: {len(rows)}", f"Open pipeline: {total:,.0f}",
               f"Stage-weighted forecast: {weighted:,.0f}"]
    return summary, actions


def charts(folder: Path, today: date):
    totals = dict.fromkeys(STAGES[:4], 0.0)
    for row in open_deals(folder):
        totals[row["stage"]] += float(row["value"] or 0)
    return [("Open value by stage", list(totals.items()))]


def write_demo(folder: Path, today: date) -> None:
    d = lambda n: core.days_ago(today, n)
    core.write_csv(folder / "deals.csv", TABLES[0].names, [
        ["Annual license", "Example Retail", "negotiation", 48000, d(9), "Send revised terms", d(-6)],
        ["Pilot rollout", "Sample Logistics", "proposal", 22000, d(2), "", d(-20)],
        ["Support renewal", "Demo Health", "qualified", 9000, d(3), "Book review call", d(4)],
        ["Data add-on", "Placeholder Labs", "lead", 5000, d(30), "Send case study", d(-45)],
        ["Starter plan", "Fictional Foods", "won", 3000, d(1), "", d(1)],
    ])
