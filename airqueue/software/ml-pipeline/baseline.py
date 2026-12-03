"""Synthetic smoke fixture only; no training or real-world performance claim."""
def advisory_band(co2_ppm: int) -> str:
    if not 250 <= co2_ppm <= 10000:
        return "unknown"
    return "review" if co2_ppm > 1000 else "context"

if __name__ == "__main__":
    for sample in (420, 1200, 10001):
        print(sample, advisory_band(sample))
