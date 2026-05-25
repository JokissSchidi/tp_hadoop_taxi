#!/usr/bin/env python3
"""Reducer : Calculer les moyennes par zone de depart."""
import sys

current_zone = None
count = 0
fare_total = 0.0
tip_total = 0.0
total_total = 0.0

def emit(zone, count, fare_total, tip_total, total_total):
    if count == 0:
        return
    fare_moy = fare_total / count
    tip_moy = tip_total / count
    total_moy = total_total / count
    tip_rate = (tip_total / fare_total * 100) if fare_total > 0 else 0
    print(f"{zone}\t{count}\t{fare_moy:.2f}\t{tip_moy:.2f}\t{total_moy:.2f}\t{tip_rate:.1f}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t')
    if len(parts) != 2:
        continue
    
    zone, values = parts[0], parts[1]
    try:
        fare, tip, total = map(float, values.split(':'))
    except ValueError:
        continue
    
    if zone != current_zone:
        if current_zone is not None:
            emit(current_zone, count, fare_total, tip_total, total_total)
        current_zone = zone
        count = 0
        fare_total = 0.0
        tip_total = 0.0
        total_total = 0.0
    
    count += 1
    fare_total += fare
    tip_total += tip
    total_total += total

if current_zone is not None:
    emit(current_zone, count, fare_total, tip_total, total_total)
