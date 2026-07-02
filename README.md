# 💳 Fintech Payments Dashboard — Power BI

A Power BI dashboard built on a simulated payments dataset, modelling transaction flows, reconciliation status, and PSP (Payment Service Provider) performance across deposit and withdrawal channels.

Built to demonstrate end-to-end BI development: data modelling, DAX measures, and dashboard design — not just report consumption.

**Dataset:** 50,000 transactions · 5 PSPs · Jan 2023 – Dec 2024

---

## Dashboard Pages

### Overview
![Overview](screenshots/01_overview.png)

### PSP Performance Analysis
![PSP Performance](screenshots/02_psp_performance.png)

### Reconciliation Monitor
![Reconciliation Monitor](screenshots/03_reconciliation_monitor.png)

---

## Data Model

Star schema with transactions fact table connected to a date dimension table.

**fact — payments_data**
| Column | Description |
|---|---|
| transaction_id | Unique identifier |
| customer_id | Customer reference |
| psp_name | Payment provider (Stripe, Adyen, Checkout.com, Worldpay, Nuvei) |
| transaction_type | deposit / withdrawal |
| amount | Transaction value (USD) |
| settled_amount | Amount settled by PSP |
| status | Approved / Failed / Pending / Refunded / Chargeback |
| processing_time_mins | Time from initiation to completion |
| transaction_date | Date of transaction |

## DAX Measures

Key measures written from scratch (see `/dax/measures.dax`):

| Measure | Description |
|---|---|
| `Total Volume` | Sum of all transaction amounts |
| `Transaction Count` | Count of all transactions |
| `Approval Rate %` | Approved transactions / total |
| `Avg Processing Time` | Average minutes to complete |
| `Reconciliation Gap` | Difference between amount and settled amount |
| `MoM Volume Growth %` | Month-over-month volume change |

## Tools
- Power BI Desktop
- DAX
- Python (data generation)

## Files
- `payments_dashboard.pbix` — Power BI file (open in Power BI Desktop)
- `payments_dashboard.pdf` — Full dashboard export
- `data/generate_data.py` — Python script to regenerate the dataset
- `dax/measures.dax` — All DAX measures documented
