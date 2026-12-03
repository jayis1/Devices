#!/usr/bin/env python3
"""Synthetic-only overdue-review baseline; not a trained product model."""
import argparse, json, random

def main():
    p=argparse.ArgumentParser(); p.add_argument('--output', required=True); a=p.parse_args()
    random.seed(41)
    # Synthetic fixture establishes deterministic serialization only.
    fixture=[{'age_hours':i,'overdue':int(i>=72)} for i in range(0,120,6)]
    model={'kind':'rule_baseline','threshold_hours':72,'source':'synthetic fixture only','fixture_rows':len(fixture),'random_seed':41}
    with open(a.output,'w',encoding='utf-8') as f: json.dump(model,f,indent=2)
    print(f"wrote synthetic baseline metadata ({len(fixture)} fixture rows); no performance evaluation")
if __name__=='__main__': main()
