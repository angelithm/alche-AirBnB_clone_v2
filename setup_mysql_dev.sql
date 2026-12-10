-- Prepares a MySQL server for development of the AirBnB clone project
-- Create the development database if it does not already exist
CREATE DATABASE IF NOT EXISTS hbnb_dev_db;
-- Create the development user if it does not already exist
CREATE USER IF NOT EXISTS 'hbnb_dev'@'localhost' IDENTIFIED BY 'hbnb_dev_pwd';
-- Give the user all privileges on the development database only
GRANT ALL PRIVILEGES ON hbnb_dev_db.* TO 'hbnb_dev'@'localhost';
-- Let the user read the performance_schema database
GRANT SELECT ON performance_schema.* TO 'hbnb_dev'@'localhost';
-- Apply the privilege changes
FLUSH PRIVILEGES;
