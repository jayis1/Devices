#!/usr/bin/env python3
"""Bench-only relative sensor calibration helper; never labels a surface safe."""
import statistics

def normalize(dry_baseline: list[float], sample: float) -> float:
    if not dry_baseline:
        raise ValueError('at least one known-dry reference sample is required')
    span=max(dry_baseline)-min(dry_baseline)
    if span == 0:
        raise ValueError('reference range is zero; calibration is inconclusive')
    return max(0.0,min(1.0,(sample-statistics.median(dry_baseline))/span))

if __name__ == '__main__':
    print('Collect site-specific known-dry readings and pass them to normalize(); output is relative only.')
