CREATE INDEX idx_pickup_datetime
ON nyc_taxi.trips (tpep_pickup_datetime);

CREATE INDEX idx_pickup_location
ON nyc_taxi.trips (pickup_location_id);

CREATE INDEX idx_dropoff_location
ON nyc_taxi.trips (dropoff_location_id);
