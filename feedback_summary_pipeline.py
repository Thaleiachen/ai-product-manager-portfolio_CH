
import pandas as pd
import time
from text_summarizer_api import summarize_text

INPUT_CSV = "feedback.csv"
OUTPUT_CSV = "feedback_with_summary.csv"

def main():
    try:
        df = pd.read_csv(INPUT_CSV)
    except FileNotFoundError:
        print(f"[ERROR] Input file '{INPUT_CSV}' not found.")
        print("Create a sample CSV with columns: id, comment")
        return

    if "comment" not in df.columns:
        print("[ERROR] 'comment' column not found in CSV.")
        return

    summaries = []
    for idx, row in df.iterrows():
        comment = str(row.get("comment", "")).strip()
        if not comment:
            summaries.append("")
            continue

        print(f"[INFO] Summarizing row {idx}...")
        summary = summarize_text(comment, max_words=50)
        summaries.append(summary)
        time.sleep(0.5)  # basic rate limiting

    df["summary"] = summaries
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"[INFO] Output written to {OUTPUT_CSV}")

if __name__ == "__main__":
    main()
