#!/usr/bin/env python3
"""Mapper : Calculer la duree et la vitesse de chaque course."""
import sys
from datetime import datetime

DAYS = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]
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
        dropoff = datetime.strptime(cols[2], '%Y-%m-%d %H:%M:%S')
        distance = float(cols[4])
        duration_min = (dropoff - pickup).total_seconds() / 60
        
        if not (0.1 <= distance <= 100):
            continue
        if not (1 <= duration_min <= 180):
            continue
        
        speed_mph = (distance / duration_min) * 60
        if speed_mph > 80:
            continue
        
        day_name = DAYS[pickup.weekday()]
        hour = pickup.hour
        key = f"{pickup.weekday()}_{day_name}-{hour:02d}"
        print(f"{key}\t{distance:.2f}:{duration_min:.1f}:{speed_mph:.1f}")
    except (IndexError, ValueError, OverflowError):
        pass
