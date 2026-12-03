"""Synthetic-only reproducible baseline; not a trained or validated model."""
import csv, random
from pathlib import Path
random.seed(17)
rows=[]
for i in range(100):
    wet=random.random()
    door_events=random.randint(0,20)
    label=int(wet>0.65)
    rows.append((wet,door_events,label))
out=Path(__file__).with_name('synthetic.csv')
with out.open('w',newline='') as f:
    w=csv.writer(f); w.writerow(['relative_wetness','door_events','synthetic_label']); w.writerows(rows)
print(f"Wrote {len(rows)} synthetic examples to {out}; labels are generated rules, not real-world truth.")
