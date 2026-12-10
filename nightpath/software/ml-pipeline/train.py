#!/usr/bin/env python3
"""Synthetic event data smoke example; no model controls hardware."""
import random
random.seed(7)
rows = [(hour, int(hour in range(0, 6))) for hour in range(24)]
assert len(rows) == 24
print(f"synthetic examples={len(rows)} positive_hours={sum(y for _, y in rows)}")
