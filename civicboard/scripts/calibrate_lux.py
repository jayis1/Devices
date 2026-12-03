#!/usr/bin/env python3
"""Interactive lux calibration helper; output is an operator-entered reference only."""
import argparse
p=argparse.ArgumentParser(); p.add_argument('--reference-lux',type=float,required=True); p.add_argument('--raw-count',type=float,required=True); a=p.parse_args()
if a.raw_count <= 0 or a.reference_lux < 0: raise SystemExit('values out of range')
print(f'provisional scale={a.reference_lux/a.raw_count:.8g}; validate across range against a calibrated meter')
