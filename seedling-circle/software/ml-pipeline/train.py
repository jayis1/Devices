import json
from pathlib import Path
import random
from statistics import mean

random.seed(17)
# Synthetic demonstration only: baseline is the prior day mean mass delta.
rows = [{"day": d, "delta_g": round(random.gauss(-18, 8), 2)} for d in range(30)]
train, test = rows[:21], rows[21:]
prediction = mean(r["delta_g"] for r in train)
mae = mean(abs(r["delta_g"] - prediction) for r in test)
print(json.dumps({"data": "synthetic demonstration", "train_n": len(train), "test_n": len(test), "baseline": "training mean", "test_mae_g": round(mae, 2)}))
