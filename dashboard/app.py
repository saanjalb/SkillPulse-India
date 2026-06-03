# ══════════════════════════════════════════════════════════════
# app.py  —  Flask backend for Skill Demand Intelligence Dashboard
# ──────────────────────────────────────────────────────────────
# Install deps:  pip install flask flask-cors
# Run:           python app.py
# API runs at:   http://localhost:5000
# ══════════════════════════════════════════════════════════════

from flask import Flask, jsonify
from flask_cors import CORS
import json
import subprocess
import os

app = Flask(__name__)
CORS(app)   # allow requests from Live Server (localhost:5500)

# ── Path helpers ──────────────────────────────────────────────
BASE_DIR      = os.path.dirname(os.path.abspath(__file__))
METRICS_FILE  = os.path.join(BASE_DIR, 'all_metrics.json')
FORECAST_FILE = os.path.join(BASE_DIR, 'forecast.json')
ML_SCRIPT     = os.path.join(BASE_DIR, 'ml_analysis.py')
CSV_SCRIPT    = os.path.join(BASE_DIR, 'csv_to_json.py')


# ── GET /api/metrics ──────────────────────────────────────────
@app.route('/api/metrics')
def get_metrics():
    try:
        with open(METRICS_FILE, encoding='utf-8') as f:
            return jsonify(json.load(f))
    except FileNotFoundError:
        return jsonify({"error": "all_metrics.json not found"}), 404


# ── GET /api/forecast ─────────────────────────────────────────
@app.route('/api/forecast')
def get_forecast():
    try:
        with open(FORECAST_FILE, encoding='utf-8') as f:
            return jsonify(json.load(f))
    except FileNotFoundError:
        return jsonify({"error": "forecast.json not found"}), 404


# ── POST /api/refresh ─────────────────────────────────────────
# Triggers your ML pipeline to re-generate the JSON files.
# Called by the "Refresh ML Data" button in the dashboard.
@app.route('/api/refresh', methods=['POST'])
def refresh():
    errors = []

    # Step 1: Re-run ML analysis (generates all_metrics.json + future_forecast.csv)
    if os.path.exists(ML_SCRIPT):
        result = subprocess.run(
            ['python', ML_SCRIPT],
            capture_output=True, text=True, cwd=BASE_DIR
        )
        if result.returncode != 0:
            errors.append(f"ml_analysis.py error: {result.stderr[:200]}")
    else:
        errors.append("ml_analysis.py not found — skipped")

    # Step 2: Convert future_forecast.csv → forecast.json
    if os.path.exists(CSV_SCRIPT):
        result = subprocess.run(
            ['python', CSV_SCRIPT],
            capture_output=True, text=True, cwd=BASE_DIR
        )
        if result.returncode != 0:
            errors.append(f"csv_to_json.py error: {result.stderr[:200]}")
    else:
        errors.append("csv_to_json.py not found — skipped")

    if errors:
        return jsonify({"status": "partial", "warnings": errors}), 207

    return jsonify({"status": "ok", "message": "ML pipeline re-run successfully"})


# ── Health check ──────────────────────────────────────────────
@app.route('/api/health')
def health():
    return jsonify({
        "status"  : "running",
        "metrics" : os.path.exists(METRICS_FILE),
        "forecast": os.path.exists(FORECAST_FILE),
    })


if __name__ == '__main__':
    print("\n── Skill Demand ML API ──────────────────────")
    print(f"  Metrics file  : {METRICS_FILE}")
    print(f"  Forecast file : {FORECAST_FILE}")
    print(f"  API running at: http://localhost:5000")
    print("────────────────────────────────────────────\n")
    app.run(debug=True, port=5000)