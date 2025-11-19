
import requests
import json

# Placeholder values – replace with a real endpoint and key.
API_URL = "https://api.example.com/v1/summarize"
API_KEY = "YOUR_API_KEY"

def summarize_text(text: str, max_words: int = 80) -> str:
    """Send text to a summarization API and return the summary string."""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "text": text,
        "max_words": max_words,
    }

    try:
        resp = requests.post(API_URL, headers=headers, data=json.dumps(payload), timeout=30)
    except requests.RequestException as e:
        print("[ERROR] Request failed:", e)
        return ""

    if resp.status_code != 200:
        print(f"[ERROR] API returned status {resp.status_code}: {resp.text}")
        return ""

    try:
        data = resp.json()
    except json.JSONDecodeError:
        print("[ERROR] Failed to decode JSON response.")
        return ""

    return data.get("summary", "")

def main():
    long_text = (
        "This is a placeholder for a long piece of text, such as a market report, "
        "product disclosure document, or an internal memo. The goal is to request "
        "an 80-word summary from the API so that relationship managers or clients "
        "can quickly grasp the key points."
    )

    print("[INFO] Sending text to summarization API...")
    summary = summarize_text(long_text)

    if summary:
        print("\n[SUMMARY]")
        print(summary)
    else:
        print("[WARN] No summary was returned.")

if __name__ == "__main__":
    main()
