#!/usr/bin/env python3
"""Mapper : Extraire recettes par jour et heure."""
import sys
from datetime import datetime

DAYS = ["LUNDI", "MARDI", "MERCREDI", "JEUDI", "VENDREDI", "SAMEDI", "DIMANCHE"]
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
        pickup = datetime.strptime(cols[1], '%Y-%m-%d %H:%M:%S')
        day = DAYS[pickup.weekday()]
        hour = pickup.hour
        fare = float(cols[10])
        tip = float(cols[13])
        
        if 0 < fare < 500 and tip >= 0:
            key = f"{day}-{hour:02d}"
            print(f"{key}\t{fare:.2f}:{tip:.2f}:1")
    except (IndexError, ValueError):
        pass
