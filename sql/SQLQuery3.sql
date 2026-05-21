CREATE TABLE kpi_metrics (
    id INT IDENTITY(1,1) PRIMARY KEY,
    asset VARCHAR(20),
    timestamp DATETIME,
    daily_return FLOAT,
    moving_avg FLOAT,
    volatility FLOAT,
    risk_score FLOAT
);