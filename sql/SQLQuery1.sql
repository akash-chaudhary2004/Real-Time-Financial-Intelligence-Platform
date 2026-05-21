SELECT TOP 20
asset,
percent_change_24h
FROM market_data
ORDER BY timestamp DESC;