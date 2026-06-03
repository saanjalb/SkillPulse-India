"""
csv_to_json.py
──────────────
Run once after your ML pipeline finishes:
    python csv_to_json.py

Reads  : future_forecast.csv   (same folder)
Writes : forecast.json         (same folder)

No third-party dependencies needed — uses stdlib only.
"""

import csv
import json
import os

INPUT_FILE  = "future_forecast.csv"   # <- change path if needed
OUTPUT_FILE = "forecast.json"

def csv_to_json(csv_path: str, json_path: str) -> None:
    rows = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Convert numeric strings to float/int where possible
            cleaned = {}
            for key, val in row.items():
                try:
                    num = float(val)
                    cleaned[key] = int(num) if num == int(num) else num
                except (ValueError, TypeError):
                    cleaned[key] = val
            rows.append(cleaned)

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)

    print(f"✓  Converted {len(rows)} rows → {os.path.abspath(json_path)}")

if __name__ == "__main__":
    csv_to_json(INPUT_FILE, OUTPUT_FILE)
