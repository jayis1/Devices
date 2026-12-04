# Synthetic-only planning baseline
"""No trained model or real-world performance claim. Run: python train.py."""
import csv
from pathlib import Path

FEATURES = ("count_a_to_b", "count_b_to_a", "sensor_fault")

def load_rows(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def baseline(rows):
    """Deterministic summary, not a learned predictor."""
    return {"windows": len(rows), "total_passages": sum(
        int(r["count_a_to_b"]) + int(r["count_b_to_a"]) for r in rows)}

if __name__ == "__main__":
    print("Provide consented, site-approved CSV data; no dataset is bundled.")
