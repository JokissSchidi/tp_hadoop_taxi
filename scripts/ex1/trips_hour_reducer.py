#!/usr/bin/env python3
"""Reducer : Somme le nombre de courses par heure."""
import sys
from collections import defaultdict

counts = defaultdict(int)
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t')
    if len(parts) != 2:
        continue
    hour, count = parts[0], parts[1]
    try:
        counts[hour] += int(count)
    except ValueError:
        pass

for hour in sorted(counts.keys()):
    print(f"{hour}\t{counts[hour]}")
