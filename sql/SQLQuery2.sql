CREATE TABLE market_data (
    id INT IDENTITY(1,1) PRIMARY KEY,
    asset VARCHAR(20),
    price FLOAT,
    volume FLOAT,
    market_cap FLOAT,
    percent_change_24h FLOAT,
    timestamp DATETIME
);