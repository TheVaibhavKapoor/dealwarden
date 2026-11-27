# Configuration

Create `config.json` in your data folder to change any threshold:

```json
{"thresholds": {"lead_quiet_days": 14, "qualified_quiet_days": 10}}
```

| Threshold | Default |
|---|---|
| `lead_quiet_days` | 14 |
| `qualified_quiet_days` | 10 |
| `proposal_quiet_days` | 7 |
| `negotiation_quiet_days` | 4 |
| `lead_win_percent` | 10 |
| `qualified_win_percent` | 25 |
| `proposal_win_percent` | 50 |
| `negotiation_win_percent` | 75 |

Unknown names and negative values are rejected.
