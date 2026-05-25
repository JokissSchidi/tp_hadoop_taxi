#!/usr/bin/env python3
"""Reducer : Agréger les recettes par créneau."""
import sys

current_key = None
total_fare = 0.0
total_tip = 0.0
total_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t')
    if len(parts) != 2:
        continue
    
    key, vals = parts
    try:
        fare, tip, count = map(float, vals.split(':'))
    except ValueError:
        continue
    
    if key != current_key:
        if current_key is not None and total_count > 0:
            tip_rate = (total_tip / total_fare * 100) if total_fare > 0 else 0
            print(f"{current_key}\t{int(total_count)}\t{total_fare/total_count:.2f}\t"
                  f"{total_tip/total_count:.2f}\t{tip_rate:.1f}")
        current_key = key
        total_fare = 0.0
        total_tip = 0.0
        total_count = 0
    
    total_fare += fare
    total_tip += tip
    total_count += int(count)

if current_key is not None and total_count > 0:
    tip_rate = (total_tip / total_fare * 100) if total_fare > 0 else 0
    print(f"{current_key}\t{int(total_count)}\t{total_fare/total_count:.2f}\t"
          f"{total_tip/total_count:.2f}\t{tip_rate:.1f}")
