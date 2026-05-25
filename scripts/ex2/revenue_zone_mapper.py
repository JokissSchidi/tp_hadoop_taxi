#!/usr/bin/env python3
"""Mapper : Pour chaque course, extraire zone depart + montants."""
import sys

first_line = True
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    if first_line:
        first_line = False
        if line.startswith('VendorID'):
            continue
    
    cols = line.split(',')
    try:
        # Index selon le schéma
        pu_location = int(cols[7])      # PULocationID
        fare_amount = float(cols[10])    # fare_amount
        tip_amount = float(cols[13])     # tip_amount
        total_amount = float(cols[16])   # total_amount
        
        if (fare_amount > 0 and fare_amount < 500 and
            tip_amount >= 0 and tip_amount < 200 and
            total_amount > 0):
            print(f"{pu_location}\t{fare_amount:.2f}:{tip_amount:.2f}:{total_amount:.2f}")
    except (IndexError, ValueError):
        pass
