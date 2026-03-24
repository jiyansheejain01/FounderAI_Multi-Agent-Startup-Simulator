"""
file_storage.py
---------------
Saves agent outputs (code, plans, pitches) to disk
so the user can access them after the simulation.
"""

import os
import json
from datetime import datetime

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def save_text(filename: str, content: str) -> str:
    """Save text content. Returns the file path."""
    ensure_output_dir()
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def save_json(filename: str, data: dict) -> str:
    """Save a dictionary as JSON. Returns the file path."""
    ensure_output_dir()
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)
    return path


def save_startup_report(state) -> str:
    """
    Save a full startup simulation report to disk.
    Called at the end of Phase 5.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report = {
        "timestamp": timestamp,
        "idea": state.idea,
        "product_description": state.product_description,
        "architecture": state.architecture,
        "target_audience": state.target_audience,
        "campaign": state.campaign,
        "funding_decision": state.funding_decision,
        "funding_reason": state.funding_reason,
        "pivot_count": state.pivot_count,
        "metrics": state.metrics,
    }
    filename = f"startup_report_{timestamp}.json"
    path = save_json(filename, report)
    print(f"📁 Report saved: {path}")
    return path


def load_latest_report() -> dict | None:
    """Load the most recent saved report."""
    ensure_output_dir()
    files = [f for f in os.listdir(OUTPUT_DIR) if f.endswith(".json")]
    if not files:
        return None
    latest = sorted(files)[-1]
    with open(os.path.join(OUTPUT_DIR, latest)) as f:
        return json.load(f)