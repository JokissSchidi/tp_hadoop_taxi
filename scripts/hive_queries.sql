-- Créer la base de données
CREATE DATABASE IF NOT EXISTS nyc_taxi_tp;
USE nyc_taxi_tp;

-- Créer la table externe
CREATE EXTERNAL TABLE IF NOT EXISTS yellow_taxi (
  VendorID INT,
  tpep_pickup_datetime STRING,
  tpep_dropoff_datetime STRING,
  passenger_count INT,
  trip_distance FLOAT,
  RatecodeID INT,
  store_and_fwd_flag STRING,
  PULocationID INT,
  DOLocationID INT,
  payment_type INT,
  fare_amount FLOAT,
  extra FLOAT,
  mta_tax FLOAT,
  tip_amount FLOAT,
  tolls_amount FLOAT,
  improvement_surcharge FLOAT,
  total_amount FLOAT,
  congestion_surcharge FLOAT,
  airport_fee FLOAT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
STORED AS TEXTFILE
LOCATION '/user/${hiveconf:HDFS_USER}/taxi/raw/'
TBLPROPERTIES ("skip.header.line.count"="1");

-- Analyse 4.1 : Distribution par mode de paiement
SELECT 
  CASE payment_type
    WHEN 1 THEN 'Carte de credit'
    WHEN 2 THEN 'Cash'
    WHEN 3 THEN 'Pas de charge'
    WHEN 4 THEN 'Litige'
    WHEN 5 THEN 'Inconnu'
    WHEN 6 THEN 'Annule'
    ELSE CONCAT('Autre(', CAST(payment_type AS STRING), ')')
  END AS mode_paiement,
  COUNT(*) AS nb_courses,
  ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS pct_courses,
  ROUND(AVG(fare_amount), 2) AS tarif_moyen,
  ROUND(AVG(tip_amount), 2) AS pourboire_moyen,
  ROUND(AVG(tip_amount / NULLIF(fare_amount,0)) * 100, 1) AS taux_pourboire_pct,
  ROUND(SUM(total_amount), 0) AS recette_totale
FROM yellow_taxi
WHERE fare_amount > 0 AND fare_amount < 500
  AND tip_amount >= 0
GROUP BY payment_type
ORDER BY nb_courses DESC;

-- Analyse 4.2 : Top 10 trajets les plus frequents
SELECT 
  PULocationID AS zone_depart,
  DOLocationID AS zone_arrivee,
  COUNT(*) AS nb_courses,
  ROUND(AVG(trip_distance), 2) AS dist_moy_miles,
  ROUND(AVG(fare_amount), 2) AS tarif_moy,
  ROUND(AVG(tip_amount), 2) AS pourboire_moy
FROM yellow_taxi
WHERE trip_distance > 0
  AND fare_amount > 0
  AND PULocationID != DOLocationID
GROUP BY PULocationID, DOLocationID
ORDER BY nb_courses DESC
LIMIT 20;
