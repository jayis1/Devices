# Synthetic-only illustrative baseline; expiry rules, not ML, remain authoritative.
import argparse, json
from datetime import date

def prioritize(days_to_expiry: int, quantity: int) -> str:
    if quantity <= 0 or days_to_expiry <= 0: return "inspect_now"
    if days_to_expiry <= 30: return "review_soon"
    return "routine"

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--output", default="/tmp/firstaidready-baseline.json")
    a = p.parse_args()
    model = {"type": "deterministic_demo", "synthetic_only": True, "generated": str(date.today()), "examples": [prioritize(d,q) for d,q in [(0,2),(14,3),(180,1),(90,0)]]}
    with open(a.output, "w", encoding="utf-8") as f: json.dump(model, f, indent=2)
    print(a.output)
