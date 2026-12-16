-- Latest available price per ticker
SELECT DISTINCT ON (ticker) ticker,date,close FROM stock_prices ORDER BY ticker,date DESC;
-- Monthly closing price and return
WITH m AS (SELECT DISTINCT ON (ticker,date_trunc('month',date)) ticker,date_trunc('month',date) AS month,close FROM stock_prices ORDER BY ticker,date_trunc('month',date),date DESC)
SELECT *,100*(close/NULLIF(LAG(close) OVER(PARTITION BY ticker ORDER BY month),0)-1) AS monthly_return_pct FROM m;
-- Historical risk
SELECT ticker,STDDEV_SAMP(return)*SQRT(252)*100 AS annualized_volatility_pct,MIN(drawdown)*100 AS max_drawdown_pct FROM stock_prices GROUP BY ticker;
-- Moving average trend
SELECT ticker,date,close,ma50,ma200,CASE WHEN ma200 IS NULL THEN 'Insufficient history' WHEN ma50>ma200 THEN 'Above long-term average' ELSE 'At or below long-term average' END AS trend FROM stock_prices;
