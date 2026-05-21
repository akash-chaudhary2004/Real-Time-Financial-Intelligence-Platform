CREATE TABLE alerts (
    id INT IDENTITY(1,1) PRIMARY KEY,
    asset VARCHAR(20),
    alert_type VARCHAR(100),
    alert_value FLOAT,
    timestamp DATETIME
);