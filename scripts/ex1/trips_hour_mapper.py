#!/usr/bin/env python3
"""Mapper : Extrait l'heure de prise en charge de chaque course."""
import sys

first_line = True
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    # Sauter l'entête
    if first_line:
        first_line = False
        if line.startswith('VendorID'):
            continue
    
    cols = line.split(',')
    try:
        # tpep_pickup_datetime est à l'index 1
        pickup_datetime = cols[1]
        hour = pickup_datetime.split(' ')[1].split(':')[0]
        hour_int = int(hour)
        if 0 <= hour_int <= 23:
            print(f"{hour_int:02d}\t1")
    except (IndexError, ValueError):
        pass
