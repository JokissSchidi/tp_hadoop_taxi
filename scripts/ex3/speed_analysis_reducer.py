#!/usr/bin/env python3
"""Reducer : Statistiques de vitesse et distance par creneau horaire."""
import sys

current_key = None
stats = {'n': 0, 'dist': 0.0, 'dur': 0.0, 'speed': 0.0, 'spd_min': 999, 'spd_max': 0}

def emit(key, s):
    if s['n'] == 0:
        return
    n = s['n']
    label = key.split('_')[1]
    print(f"{label}\t{n}\t{s['dist']/n:.2f}\t{s['dur']/n:.1f}\t"
          f"{s['speed']/n:.1f}\t{s['spd_min']:.1f}\t{s['spd_max']:.1f}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t')
    if len(parts) != 2:
        continue
    
    key, vals = parts
    try:
        dist, dur, speed = map(float, vals.split(':'))
    except ValueError:
        continue
    
    if key != current_key:
        if current_key:
            emit(current_key, stats)
        current_key = key
        stats = {'n': 0, 'dist': 0.0, 'dur': 0.0, 'speed': 0.0, 'spd_min': 999, 'spd_max': 0}
    
    stats['n'] += 1
    stats['dist'] += dist
    stats['dur'] += dur
    stats['speed'] += speed
    stats['spd_min'] = min(stats['spd_min'], speed)
    stats['spd_max'] = max(stats['spd_max'], speed)

if current_key:
    emit(current_key, stats)
