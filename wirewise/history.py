"""Saves every case, so we slowly build real fault data."""
import json
from datetime import datetime
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "history.jsonl"

def save(entry):
    entry = {"time": datetime.now().isoformat(timespec="seconds"), **entry}
    with open(FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
