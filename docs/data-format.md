# Data format

UTF-8 CSV files in your data folder. Dates are `YYYY-MM-DD`; a time after the date is ignored.

## deals.csv

| Column | Type | Required | Meaning | Also recognised |
|---|---|---|---|---|
| `deal` | text | yes | deal name | Deal Name, Opportunity Name, Title, Name |
| `company` | text | no | customer | Company Name, Associated Company, Account Name, Organization |
| `stage` | choice: lead, qualified, proposal, negotiation, won, lost | yes | pipeline stage | Deal Stage, Status |
| `value` | number | no | deal amount | Amount, Deal Value |
| `last_contact` | date | no | date of last contact | Last Contacted, Last Activity Date, Last Contact Date |
| `next_step` | text | no | what happens next | Next Step, Next Activity |
| `close_date` | date | no | expected close date | Close Date, Expected Close Date, Closing Date |

Column names ignore case, spaces and punctuation. Extra columns are kept when you add or update rows.

## Importing

```bash
dealwarden import export.csv --date-format %d/%m/%Y --map deal="My column"
```

Import refuses to overwrite existing rows unless you pass `--append` or `--replace`. A replaced file keeps only the columns above.
