![dealwarden](assets/banner.svg)

[![CI](https://github.com/TheVaibhavKapoor/dealwarden/actions/workflows/ci.yml/badge.svg)](https://github.com/TheVaibhavKapoor/dealwarden/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)

**Reads your CRM export and tells you which deals need a follow-up, a next step or a new close date.**

It is a small rule-based agent: leave it running and it rewrites your brief whenever your data or the date changes. No AI model, no account, no network calls. Your data stays on your computer.

> Version 0.1: an early, deliberately simple release.

## Quickstart

```bash
git clone https://github.com/TheVaibhavKapoor/dealwarden.git
cd dealwarden
pip install .
dealwarden demo
```

## Real output from the demo

Produced by `dealwarden demo --today 2026-01-15` (all data is fictional):

```markdown
# dealwarden brief for 2026-01-15

- Open deals: 4
- Open pipeline: 84,000
- Stage-weighted forecast: 49,750

## Do next

1. **Follow up on Annual license (Example Retail)** `45bb23f4`
   No contact for 9 days; the limit for negotiation is 4.
2. **Reset the close date for Support renewal (Demo Health)** `cd7264b1`
   It passed on 2026-01-11 and the deal is still open.
3. **Set a next step for Pilot rollout (Sample Logistics)** `1c1a2e7b`
   No next step is recorded.
4. **Follow up on Data add-on (Placeholder Labs)** `8fb6d3f1`
   No contact for 30 days; the limit for lead is 14.
```

## Use your own data

Put your files in a folder called `data`, then:

```bash
dealwarden run                      # print today's brief
dealwarden watch --out brief.md     # keep running and keep brief.md current
dealwarden snooze ID --days 7       # hide an action for a while
```

`deals.csv`: `deal, company, stage, value, last_contact, next_step, close_date`. Stages: lead, qualified, proposal, negotiation, won, lost.

`demo` writes sample files you can copy; it never overwrites existing ones. The `data` folder is in `.gitignore`. Do not commit personal data.

## How it decides

Follow-up limits are 14 days (lead), 10 (qualified), 7 (proposal) and 4 (negotiation). The forecast weights value by 10%, 25%, 50% and 75%. These are defaults, not predictions.

## Limitations

One CSV file in a single currency. No live connection to any CRM, and it does not send messages. `watch` runs only while the process is running.

## Roadmap

HubSpot and Salesforce export mappers, configurable stages, email drafts for review.

## The Warden family

[socialwarden](https://github.com/TheVaibhavKapoor/socialwarden) · [vitalwarden](https://github.com/TheVaibhavKapoor/vitalwarden) · [lifewarden](https://github.com/TheVaibhavKapoor/lifewarden)

## License

MIT © 2026 Vaibhav Kapoor
