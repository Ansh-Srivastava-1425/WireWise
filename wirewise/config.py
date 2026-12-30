"""Loads the wiring map."""
import json
from pathlib import Path

DEFAULT = Path(__file__).resolve().parent.parent / "config" / "wiring.json"

def load_wiring(path=DEFAULT):
    with open(path, encoding="utf-8") as f:
        return {int(port): part for port, part in json.load(f).items()}
