--Daily revenue
CREATE OR REPLACE VIEW nyc_taxi.daily_revenue AS
SELECT
    DATE(tpep_pickup_datetime) AS trip_date,
    SUM(total_amount) AS revenue
FROM nyc_taxi.trips
GROUP BY trip_date;

--Hourly demand
CREATE OR REPLACE VIEW nyc_taxi.hourly_demand AS
SELECT
    EXTRACT(HOUR FROM tpep_pickup_datetime) AS hour,
    COUNT(*) AS trip_count
FROM nyc_taxi.trips
GROUP BY hour;

--Demand by zone
CREATE OR REPLACE VIEW nyc_taxi.zone_demand AS
SELECT
    pickup_location_id,
    COUNT(*) AS trip_count
FROM nyc_taxi.trips
GROUP BY pickup_location_id;
