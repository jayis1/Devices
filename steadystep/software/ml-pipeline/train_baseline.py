"""Synthetic-only scaffold; does not establish real-world performance."""
import csv
from pathlib import Path


def load_rows(path):
    with Path(path).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows or not {"lux_milli", "label"}.issubset(rows[0]):
        raise ValueError("CSV requires lux_milli,label columns")
    return rows


def main():
    print("No real labeled data bundled; collect consented site-separated data before training.")

if __name__ == "__main__":
    main()
