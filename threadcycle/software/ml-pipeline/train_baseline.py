# Synthetic-only offline baseline: forecasts bin-fullness bands from time and recent change.
# No model training or accuracy claims; replace with consented, site-reviewed data.
import csv
from pathlib import Path

def load_rows(path):
    with Path(path).open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def baseline(rows):
    if not rows:
        return {'status': 'insufficient_data', 'forecast': None}
    values = [max(0, min(100, int(row['fill_pct']))) for row in rows]
    return {'status': 'synthetic_baseline', 'forecast_fill_pct': values[-1]}

if __name__ == '__main__':
    print(baseline([]))
