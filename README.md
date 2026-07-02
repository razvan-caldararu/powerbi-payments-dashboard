# 💳 Fintech Payments Dashboard — Power BI

A Power BI report built on a simulated payments dataset, modelling transaction flows, reconciliation status, and PSP (Payment Service Provider) performance across deposit and withdrawal channels.

Built to demonstrate end-to-end BI development: data modelling, DAX measures, and dashboard design — not just report consumption.

## Tools
- Power BI Desktop (free)
- Dataset: simulated payments data (`/data/payments_data.csv`)
- Data modelling: Star schema
- DAX for all KPI measures

## Data Model

Star schema with one fact table and four dimension tables:

```
dim_date ──────────────┐
dim_customer ──────────┤
dim_psp ───────────────┼──► fact_transactions
dim_status ────────────┘
```

**fact_transactions** — one row per transaction
| Column | Description |
|---|---|
| transaction_id | Unique identifier |
| customer_id | FK to dim_customer |
| psp_id | FK to dim_psp |
| status_id | FK to dim_status |
| date_id | FK to dim_date |
| amount | Transaction value (USD) |
| transaction_type | deposit / withdrawal |
| processing_time_mins | Time from initiation to completion |

## DAX Measures

Key measures written from scratch (see `/dax/measures.dax`):

- `Total Volume` — sum of all transaction amounts
- `Approval Rate %` — approved transactions / total transactions
- `Avg Processing Time` — average minutes to complete
- `Reconciliation Gap` — difference between expected and settled amounts
- `MoM Volume Growth %` — month-over-month volume change using DATEADD
- `Rolling 30D Volume` — rolling window using DATESINPERIOD
- `PSP Success Rate %` — per-provider approval rate for benchmarking

## Dashboard Pages

1. **Executive Overview** — total volume, approval rate, MoM growth, top PSPs
2. **Transaction Deep Dive** — daily trends, type split (deposit/withdrawal), processing time distribution
3. **PSP Performance** — provider comparison by volume, success rate, and processing speed
4. **Reconciliation Monitor** — gap analysis between expected and settled, flagged mismatches

## How to Use
1. Download Power BI Desktop (free at microsoft.com/powerbi)
2. Clone this repo and open `payments_dashboard.pbix`
3. If prompted, point the data source to `/data/payments_data.csv`

## Screenshots
*(Add screenshots of your finished report here once built in Power BI Desktop)*
