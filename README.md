1. CONVERSION PARQUET → CSV (✅ RÉUSSI)
bash
cd ~/tp_hadoop_taxi
python3 scripts/parquet_to_csv.py
2. CRÉATION DES RÉPERTOIRES HDFS (✅ RÉUSSI)
bash
export HDFS_USER=$(whoami)
hdfs dfs -mkdir -p /user/$HDFS_USER/taxi/raw
hdfs dfs -mkdir -p /user/$HDFS_USER/taxi/processed
hdfs dfs -mkdir -p /user/$HDFS_USER/taxi/hive
3. CHARGEMENT DES DONNÉES DANS HDFS (✅ RÉUSSI)
bash
hdfs dfs -put csv_data/*.csv /user/$HDFS_USER/taxi/raw/
4. CRÉATION DES SCRIPTS MAPREDUCE (✅ RÉUSSI)
bash
# Exercice 1 - Mapper
cat > scripts/ex1/trips_hour_mapper.py << 'EOF'
#!/usr/bin/env python3
import sys
first_line = True
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    if first_line:
        first_line = False
        if line.startswith('VendorID'): continue
    cols = line.split(',')
    try:
        pickup_datetime = cols[1]
        hour = pickup_datetime.split(' ')[1].split(':')[0]
        hour_int = int(hour)
        if 0 <= hour_int <= 23:
            print(f"{hour_int:02d}\t1")
    except (IndexError, ValueError): pass
EOF

# Exercice 1 - Reducer
cat > scripts/ex1/trips_hour_reducer.py << 'EOF'
#!/usr/bin/env python3
import sys
from collections import defaultdict
counts = defaultdict(int)
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    parts = line.split('\t')
    if len(parts) != 2: continue
    hour, count = parts[0], parts[1]
    try:
        counts[hour] += int(count)
    except ValueError: pass
for hour in sorted(counts.keys()):
    print(f"{hour}\t{counts[hour]}")
EOF

chmod +x scripts/ex1/*.py
5. EXÉCUTION DES JOBS MAPREDUCE (✅ RÉUSSI)
bash
# Trouver le JAR Hadoop Streaming
HADOOP_STREAMING_JAR=$(find $HADOOP_HOME -name "hadoop-streaming*.jar" 2>/dev/null | head -1)

# EXERCICE 1 - Courses par heure
hdfs dfs -rm -r -f /user/$HDFS_USER/taxi/processed/trips_per_hour
hadoop jar $HADOOP_STREAMING_JAR \
  -files scripts/ex1/trips_hour_mapper.py,scripts/ex1/trips_hour_reducer.py \
  -D mapreduce.job.reduces=1 \
  -D mapreduce.job.name="NYC_Trips_Per_Hour" \
  -input "/user/$HDFS_USER/taxi/raw/*.csv" \
  -output /user/$HDFS_USER/taxi/processed/trips_per_hour \
  -mapper "python3 trips_hour_mapper.py" \
  -reducer "python3 trips_hour_reducer.py"

# Afficher les résultats
hdfs dfs -cat /user/$HDFS_USER/taxi/processed/trips_per_hour/part-00000
6. EXERCICE 2 - Revenue par zone (✅ RÉUSSI)
bash
# Créer les scripts (mapper + reducer)
# ... (voir les codes dans l'historique)

# Exécuter
hdfs dfs -rm -r -f /user/$HDFS_USER/taxi/processed/revenue_per_zone
hadoop jar $HADOOP_STREAMING_JAR \
  -files scripts/ex2/revenue_zone_mapper.py,scripts/ex2/revenue_zone_reducer.py \
  -D mapreduce.job.reduces=4 \
  -D mapreduce.job.name="NYC_Revenue_Per_Zone" \
  -input "/user/$HDFS_USER/taxi/raw/*.csv" \
  -output /user/$HDFS_USER/taxi/processed/revenue_per_zone \
  -mapper "python3 revenue_zone_mapper.py" \
  -reducer "python3 revenue_zone_reducer.py"

# Afficher les résultats
hdfs dfs -cat "/user/$HDFS_USER/taxi/processed/revenue_per_zone/part-*" 2>/dev/null | sort -t$'\t' -k5 -nr | head -20
7. EXERCICE 3 - Analyse vitesse (✅ RÉUSSI)
bash
hdfs dfs -rm -r -f /user/$HDFS_USER/taxi/processed/speed_analysis
hadoop jar $HADOOP_STREAMING_JAR \
  -files scripts/ex3/speed_analysis_mapper.py,scripts/ex3/speed_analysis_reducer.py \
  -D mapreduce.job.reduces=1 \
  -D mapreduce.job.name="NYC_Speed_Analysis" \
  -input "/user/$HDFS_USER/taxi/raw/*.csv" \
  -output /user/$HDFS_USER/taxi/processed/speed_analysis \
  -mapper "python3 speed_analysis_mapper.py" \
  -reducer "python3 speed_analysis_reducer.py"

# Afficher les résultats
hdfs dfs -cat /user/$HDFS_USER/taxi/processed/speed_analysis/part-00000 | sort -t$'\t' -k5 -n | head -10
8. EXERCICE 5 - Pipeline complet (✅ RÉUSSI)
bash
hdfs dfs -rm -r -f /user/$HDFS_USER/taxi/processed/peak_revenue
hadoop jar $HADOOP_STREAMING_JAR \
  -files scripts/ex5/peak_revenue_mapper.py,scripts/ex5/peak_revenue_reducer.py \
  -D mapreduce.job.reduces=1 \
  -D mapreduce.job.name="Peak_Revenue_Analysis" \
  -input "/user/$HDFS_USER/taxi/raw/*.csv" \
  -output /user/$HDFS_USER/taxi/processed/peak_revenue \
  -mapper "python3 peak_revenue_mapper.py" \
  -reducer "python3 peak_revenue_reducer.py"

# Récupérer le rapport
mkdir -p results
hdfs dfs -getmerge /user/$HDFS_USER/taxi/processed/peak_revenue results/rapport_final.tsv
cat results/rapport_final.tsv | sort -t$'\t' -k3 -nr | head -10
⚠️ CE QUI N'A PAS MARCHÉ (HIVE)
Hive ne fonctionne pas sur votre configuration. C'est un problème connu avec Java 11+ sur macOS 10.15.

Solution pour le TP : Justifiez dans votre rapport que Spark a été utilisé comme alternative.

📁 STRUCTURE DES FICHIERS À CONSERVER
text
~/tp_hadoop_taxi/
├── csv_data/
│   └── yellow_tripdata_2023-01.csv
├── raw_parquet/
│   └── yellow_tripdata_2023-01.parquet
├── results/
│   └── rapport_final.tsv
├── scripts/
│   ├── ex1/
│   │   ├── trips_hour_mapper.py
│   │   └── trips_hour_reducer.py
│   ├── ex2/
│   │   ├── revenue_zone_mapper.py
│   │   └── revenue_zone_reducer.py
│   ├── ex3/
│   │   ├── speed_analysis_mapper.py
│   │   └── speed_analysis_reducer.py
│   ├── ex5/
│   │   ├── peak_revenue_mapper.py
│   │   └── peak_revenue_reducer.py
│   └── parquet_to_csv.py
