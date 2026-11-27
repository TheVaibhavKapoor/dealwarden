<div align="center">

![dealwarden](assets/banner.svg)

[![CI](https://github.com/TheVaibhavKapoor/dealwarden/actions/workflows/ci.yml/badge.svg)](https://github.com/TheVaibhavKapoor/dealwarden/actions/workflows/ci.yml)
[![Playground](https://img.shields.io/badge/playground-try_it_free-brightgreen)](https://thevaibhavkapoor.github.io/dealwarden/)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)

### [**Try it in your browser, free, no sign-up →**](https://thevaibhavkapoor.github.io/dealwarden/)

</div>

**Turns a CRM export into a short list of deals to follow up, fix or close.** Built for founders, freelancers and small sales teams.

![Dashboard from the sample data](assets/dashboard.png)

## Why use it

- **Free and private.** No account, no API key, no dependencies. The command line makes no network calls, and the playground processes your data in your browser tab.
- **Answers, not charts only.** A prioritised list of what to do next, each with the reason.
- **Your files.** Plain CSV in, Markdown, JSON or an HTML dashboard out.
- **Works with AI assistants.** An [MCP server](docs/mcp.md), a [skill](skills/dealwarden/SKILL.md) and a [Claude Code agent](.claude/agents/dealwarden.md) are included.

The checks are fixed rules, not an AI model, so the same data gives the same answer.

## Three ways to use it

| Way | How |
|---|---|
| Browser | [Open the playground](https://thevaibhavkapoor.github.io/dealwarden/) |
| Command line | Install below |
| AI assistant | [Connect the MCP server](docs/mcp.md) |

## Install

```bash
git clone https://github.com/TheVaibhavKapoor/dealwarden.git
cd dealwarden
pip install .
dealwarden demo
```

## Everyday commands

```bash
dealwarden init                          # empty files in ./data
dealwarden import export.csv            # bring in a CSV export
dealwarden add deal="Website redesign" company="Example Co" stage=proposal value=12000
dealwarden update --where deal="Website redesign" stage=negotiation
dealwarden run                           # today's brief
dealwarden run --format html --out brief.html
dealwarden watch                         # keep brief.md current
dealwarden snooze ID --days 7
dealwarden check                         # find mistakes in your data
```

`add`, `update` and `import` validate the whole file before saving and keep a `.bak` copy of the previous version.

## Sample output

All sample data is fictional. This is the real output for 15 January 2026:

```markdown
# dealwarden brief for 2026-01-15

- Open deals: 4
- Open pipeline: 84,000
- Stage-weighted forecast: 49,750

## Do next

1. **Reset the close date for Support renewal (Demo Health)** `cd7264b1` (high)
   It passed on 2026-01-11 and the deal is still open.
2. **Follow up on Annual license (Example Retail)** `45bb23f4` (medium)
   No contact for 9 days; the limit for negotiation is 4.
3. **Follow up on Data add-on (Placeholder Labs)** `8fb6d3f1` (medium)
   No contact for 30 days; the limit for lead is 14.
4. **Set a next step for Pilot rollout (Sample Logistics)** `1c1a2e7b` (medium)
   No next step is recorded.
```

## Your data

- `deals.csv`: `deal`, `company`, `stage`, `value`, `last_contact`, `next_step`, `close_date`

See [data format](docs/data-format.md), including recognised column names.

## How it decides

- A deal is quiet after 14 days (lead), 10 (qualified), 7 (proposal) or 4 (negotiation).
- An open deal with a past close date or no next step is flagged.
- The forecast weights value by 10%, 25%, 50% and 75% by stage. These are defaults, not predictions.

Change the numbers in [configuration](docs/configuration.md).

## Documentation

[Getting started](docs/getting-started.md) · [Data format](docs/data-format.md) · [Configuration](docs/configuration.md) · [Daily automation](docs/automation.md) · [AI assistants](docs/mcp.md) · [Privacy](docs/privacy.md)

## Limitations

One currency per file. No live CRM connection and no message sending. Common export column names are recognised, but exports vary: run `check`, or map columns with `--map`. This is an early release (0.2.0) without real-world usage reports yet: [tell us what breaks](https://github.com/TheVaibhavKapoor/dealwarden/issues).

## Contributing

Ideas and fixes are welcome. Read [CONTRIBUTING](CONTRIBUTING.md). If this helps you, a star helps others find it.

## The Warden family

| Agent | What it does | Try |
|---|---|---|
| [socialwarden](https://github.com/TheVaibhavKapoor/socialwarden) | Turns your post statistics into a short list of where to publish, what dropped and what to try. | [Playground](https://thevaibhavkapoor.github.io/socialwarden/) |
| [vitalwarden](https://github.com/TheVaibhavKapoor/vitalwarden) | Compares your last week with your own earlier baseline in sleep, steps, resting heart rate, water and mood. | [Playground](https://thevaibhavkapoor.github.io/vitalwarden/) |
| [lifewarden](https://github.com/TheVaibhavKapoor/lifewarden) | Turns your tasks and habit log into what is overdue, what is neglected and which streak is at risk. | [Playground](https://thevaibhavkapoor.github.io/lifewarden/) |

## License

MIT © 2026 Vaibhav Kapoor
