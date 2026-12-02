"""Synthetic-example workflow; no dataset or trained model is included."""
import argparse
import csv
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path", type=Path, help="CSV with numeric lux_milli and label columns")
    args = parser.parse_args()
    with args.csv_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows or not {"lux_milli", "label"}.issubset(rows[0]):
        raise SystemExit("expected non-empty CSV columns lux_milli,label")
    values = [float(r["lux_milli"]) for r in rows]
    print(f"Loaded {len(values)} supplied observations; no model fit or accuracy claim is made.")
    print(f"Range: {min(values):.1f}..{max(values):.1f} lux_milli; labels: {len(set(r['label'] for r in rows))}")

if __name__ == "__main__":
    main()
