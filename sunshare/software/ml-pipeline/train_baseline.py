"""Synthetic smoke-test only; not a trained or validated model."""
import random

def main():
    random.seed(7)
    samples = [max(0.0, 5.0 + random.gauss(0, 0.4)) for _ in range(100)]
    baseline = sum(samples) / len(samples)
    print(f"synthetic samples={len(samples)} mean_vbus_v={baseline:.3f}; no model trained")

if __name__ == "__main__":
    main()
