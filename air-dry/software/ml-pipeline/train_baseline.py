"""Deterministic synthetic-data smoke baseline; not a field performance model."""
import random
from statistics import mean

random.seed(7)
data = [(h, max(0.0, 100.0 - h * 2.4 + random.uniform(-4, 4))) for h in range(24)]
train, test = data[:18], data[18:]
rate = mean((a[1] - b[1]) / (b[0] - a[0]) for a, b in zip(train, train[1:]))
pred = [train[-1][1] + rate * (h - train[-1][0]) for h, _ in test]
mae = mean(abs(y - p) for (_, y), p in zip(test, pred))
print(f"synthetic points={len(data)} train={len(train)} test={len(test)} baseline_MAE_g={mae:.3f}")
print("Synthetic data only; no real-world accuracy claim.")
