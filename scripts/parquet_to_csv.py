#!/usr/bin/env python3
"""Convertit les fichiers Parquet NYC Taxi en CSV pour Hadoop."""
import pyarrow.parquet as pq
import pandas as pd
import glob
import os

raw_dir = os.path.expanduser("~/tp_hadoop_taxi/raw_parquet")
csv_dir = os.path.expanduser("~/tp_hadoop_taxi/csv_data")
os.makedirs(csv_dir, exist_ok=True)

files = sorted(glob.glob(os.path.join(raw_dir, "*.parquet")))
print(f"Fichiers trouves : {len(files)}")

total_rows = 0
for f in files:
    basename = os.path.splitext(os.path.basename(f))[0]
    out_csv = os.path.join(csv_dir, basename + ".csv")
    print(f"Conversion : {os.path.basename(f)}...")
    
    # Lire le Parquet
    df = pq.read_table(f).to_pandas()
    
    # Filtrer les valeurs aberrantes
    df = df[df['trip_distance'] > 0]
    df = df[df['fare_amount'] > 0]
    df = df[df['total_amount'] > 0]
    df = df[df['passenger_count'].between(1, 9)]
    
    # Convertir les timestamps
    for col in ['tpep_pickup_datetime', 'tpep_dropoff_datetime']:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col]).dt.strftime('%Y-%m-%d %H:%M:%S')
    
    df.to_csv(out_csv, index=False)
    total_rows += len(df)
    print(f" -> {len(df):,} lignes exportees dans {basename}.csv")

print(f"\nTotal : {total_rows:,} lignes converties.")
