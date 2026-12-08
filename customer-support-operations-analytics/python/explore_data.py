from pathlib import Path
import pandas as pd

# Run this script from the repository root:
# python python/explore_data.py

DATA_DIR = Path("data")

datasets = {
    "tickets": pd.read_csv(DATA_DIR / "tickets.csv"),
    "customers": pd.read_csv(DATA_DIR / "customers.csv"),
    "agents": pd.read_csv(DATA_DIR / "agents.csv"),
    "interactions": pd.read_csv(DATA_DIR / "interactions.csv"),
    "surveys": pd.read_csv(DATA_DIR / "surveys.csv"),
}

print("\n=== DATASET DIMENSIONS ===")
for name, df in datasets.items():
    print(f"{name}: {df.shape[0]:,} rows x {df.shape[1]} columns")

print("\n=== TICKETS PREVIEW ===")
print(datasets["tickets"].head().to_string(index=False))

print("\n=== TICKETS DATA TYPES ===")
datasets["tickets"].info()

print("\n=== MISSING VALUES ===")
for name, df in datasets.items():
    missing = df.isna().sum()
    print(f"\n{name}")
    print(missing[missing > 0].to_string() if (missing > 0).any() else "No pandas-null values found")

print("\n=== DUPLICATE ROWS ===")
for name, df in datasets.items():
    print(f"{name}: {df.duplicated().sum():,}")

print("\n=== TICKET CHANNEL VALUES ===")
print(datasets["tickets"]["channel"].value_counts(dropna=False).to_string())

print("\n=== TICKET CATEGORY VALUES ===")
print(datasets["tickets"]["category"].value_counts(dropna=False).to_string())

print("\n=== FOREIGN KEY CHECKS ===")
tickets = datasets["tickets"]
customers = datasets["customers"]
agents = datasets["agents"]
interactions = datasets["interactions"]
surveys = datasets["surveys"]

checks = {
    "Tickets without customer": (~tickets["customer_id"].isin(customers["customer_id"])).sum(),
    "Tickets without agent": (~tickets["agent_id"].isin(agents["agent_id"])).sum(),
    "Interactions without ticket": (~interactions["ticket_id"].isin(tickets["ticket_id"])).sum(),
    "Surveys without ticket": (~surveys["ticket_id"].isin(tickets["ticket_id"])).sum(),
}
for label, count in checks.items():
    print(f"{label}: {count:,}")
