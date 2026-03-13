--Top 10 Pick-up zines by trip count
SELECT
    pickup_location_id,
    COUNT(*) AS trip_count
FROM nyc_taxi.trips
GROUP BY pickup_location_id
ORDER BY trip_count DESC
LIMIT 10;

--Average Trip distance
SELECT
    ROUND(AVG(trip_distance), 2) AS avg_trip_distance
FROM nyc_taxi.trips;

--Revenue by day
SELECT
    DATE(tpep_pickup_datetime) AS trip_date,
    ROUND(SUM(total_amount), 2) AS daily_revenue
FROM nyc_taxi.trips
GROUP BY trip_date
ORDER BY trip_date;

--Peak Hours for Pick-ups
SELECT
    EXTRACT(HOUR FROM tpep_pickup_datetime) AS pickup_hour,
    COUNT(*) AS trip_count
FROM nyc_taxi.trips
GROUP BY pickup_hour
ORDER BY trip_count DESC;

--Average fare by passenger count
SELECT
    passenger_count,
    ROUND(AVG(total_amount), 2) AS avg_total_amount
FROM nyc_taxi.trips
GROUP BY passenger_count
ORDER BY passenger_count;

--Longest trips
SELECT
    trip_distance,
    total_amount
FROM nyc_taxi.trips
ORDER BY trip_distance DESC
LIMIT 10;

--Revenue by payment type
 SELECT
    payment_type,
    ROUND(SUM(total_amount), 2) AS total_revenue
FROM nyc_taxi.trips
GROUP BY payment_type
ORDER BY total_revenue DESC;
