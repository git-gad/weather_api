USE weather_db;

CREATE USER IF NOT EXISTS 'app_user'@'%' IDENTIFIED BY 'secret';
GRANT ALL PRIVILEGES ON weather_db.* TO 'app_user'@'%';
FLUSH PRIVILEGES;

CREATE TABLE IF NOT EXISTS weather (
    id INT AUTO_INCREMENT PRIMARY KEY,
    time_stamp DATETIME,
    location_name VARCHAR(50),
    country VARCHAR(50),
    latitude FLOAT,
    longitude FLOAT,
    temperature FLOAT,
    wind_speed FLOAT,
    humidity INT,
    temperature_category VARCHAR(50),
    wind_category VARCHAR(50)
);