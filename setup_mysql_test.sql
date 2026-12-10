-- Prepares a MySQL server for testing of the AirBnB clone project
-- Create the test database if it does not already exist
CREATE DATABASE IF NOT EXISTS hbnb_test_db;
-- Create the test user if it does not already exist
CREATE USER IF NOT EXISTS 'hbnb_test'@'localhost' IDENTIFIED BY 'hbnb_test_pwd';
-- Give the user all privileges on the test database only
GRANT ALL PRIVILEGES ON hbnb_test_db.* TO 'hbnb_test'@'localhost';
-- Let the user read the performance_schema database
GRANT SELECT ON performance_schema.* TO 'hbnb_test'@'localhost';
-- Apply the privilege changes
FLUSH PRIVILEGES;
