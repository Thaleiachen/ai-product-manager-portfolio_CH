
import pandas as pd

INPUT_CSV = "transactions_raw.csv"
CLEAN_CSV = "transactions_clean.csv"
CUSTOMER_STATS_CSV = "customer_stats.csv"

def main():
    try:
        df = pd.read_csv(INPUT_CSV)
    except FileNotFoundError:
        print(f"[ERROR] Input file '{INPUT_CSV}' not found.")
        print("Create a sample CSV with columns: transaction_id, customer_id, amount, date")
        return

    print("[INFO] Raw head:")
    print(df.head())

    # Drop rows with missing amount
    df = df.dropna(subset=["amount"])

    # Normalize date column
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])

    # Aggregate per customer
    customer_stats = df.groupby("customer_id").agg(
        total_amount=("amount", "sum"),
        transaction_count=("amount", "count"),
    ).reset_index()

    df.to_csv(CLEAN_CSV, index=False)
    customer_stats.to_csv(CUSTOMER_STATS_CSV, index=False)

    print(f"[INFO] Cleaned transactions written to {CLEAN_CSV}")
    print(f"[INFO] Customer stats written to {CUSTOMER_STATS_CSV}")

if __name__ == "__main__":
    main()
