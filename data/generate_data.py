"""
generate_data.py
Generates a realistic simulated payments dataset for the Power BI project.
Run this once to produce payments_data.csv.

Requirements: pip install pandas numpy faker
"""

import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)
np.random.seed(42)

# ── CONFIG ────────────────────────────────────────────────────
N_TRANSACTIONS  = 50_000
N_CUSTOMERS     = 8_000
START_DATE      = datetime(2023, 1, 1)
END_DATE        = datetime(2024, 12, 31)

PSPS = ["Stripe", "Adyen", "Checkout.com", "Worldpay", "Nuvei"]

STATUS_WEIGHTS = {
    "Approved":   0.78,
    "Failed":     0.12,
    "Pending":    0.05,
    "Refunded":   0.03,
    "Chargeback": 0.02,
}

# ── GENERATE CUSTOMERS ────────────────────────────────────────
customer_ids   = [f"CUST_{str(i).zfill(5)}" for i in range(1, N_CUSTOMERS + 1)]
customer_tiers = np.random.choice(
    ["Standard", "Silver", "Gold", "VIP"],
    size=N_CUSTOMERS,
    p=[0.60, 0.25, 0.10, 0.05]
)
customers = pd.DataFrame({
    "customer_id":   customer_ids,
    "customer_tier": customer_tiers,
    "country":       [fake.country_code() for _ in range(N_CUSTOMERS)],
})

# ── GENERATE TRANSACTIONS ─────────────────────────────────────
def random_date(start, end):
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))

transaction_types = np.random.choice(
    ["deposit", "withdrawal"], size=N_TRANSACTIONS, p=[0.65, 0.35]
)

# Deposits tend to be smaller than withdrawals
amounts = np.where(
    transaction_types == "deposit",
    np.random.lognormal(mean=4.5, sigma=1.2, size=N_TRANSACTIONS),
    np.random.lognormal(mean=5.0, sigma=1.3, size=N_TRANSACTIONS),
).round(2)

statuses = np.random.choice(
    list(STATUS_WEIGHTS.keys()),
    size=N_TRANSACTIONS,
    p=list(STATUS_WEIGHTS.values()),
)

# Settled amount only meaningful for Approved transactions
settled_amounts = np.where(
    statuses == "Approved",
    amounts * np.random.uniform(0.98, 1.00, size=N_TRANSACTIONS),  # small reconciliation gap
    0.0
).round(2)

processing_times = np.where(
    statuses == "Approved",
    np.random.lognormal(mean=2.5, sigma=0.8, size=N_TRANSACTIONS),
    np.random.lognormal(mean=1.5, sigma=1.0, size=N_TRANSACTIONS),
).round(1)

dates = [random_date(START_DATE, END_DATE) for _ in range(N_TRANSACTIONS)]

df = pd.DataFrame({
    "transaction_id":      [f"TXN_{str(i).zfill(7)}" for i in range(1, N_TRANSACTIONS + 1)],
    "customer_id":         np.random.choice(customer_ids, size=N_TRANSACTIONS),
    "psp_name":            np.random.choice(PSPS, size=N_TRANSACTIONS),
    "transaction_type":    transaction_types,
    "amount":              amounts,
    "settled_amount":      settled_amounts,
    "status":              statuses,
    "processing_time_mins": processing_times,
    "transaction_date":    dates,
    "year":                [d.year for d in dates],
    "month":               [d.month for d in dates],
    "day":                 [d.day for d in dates],
})

# Merge customer info
df = df.merge(customers, on="customer_id", how="left")

df.to_csv("payments_data.csv", index=False)
print(f"Generated {len(df):,} transactions → payments_data.csv")
print(df["status"].value_counts(normalize=True).round(3))
