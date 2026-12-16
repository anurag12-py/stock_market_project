# Indian Stock Market Trend and Risk Analysis

## Run on Windows (VS Code terminal)
1. Install Python 3.11 or newer and extract this folder.
2. Open the folder in VS Code.
3. Run `python -m venv .venv`, then `.venv\Scripts\python.exe -m pip install -r requirements.txt`.
4. Run `.venv\Scripts\python.exe -m streamlit run app.py`.
5. Select Synthetic demo for offline practice or Yahoo Finance for historical data (internet required). CSV upload requires Date,Ticker,Close,Volume; Open,High,Low are optional.

## PostgreSQL (optional)
Create a database named stock_analytics. In PowerShell set `$env:DATABASE_URL='postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/stock_analytics'` and run `.venv\Scripts\python.exe database.py`. This replaces the stock_prices table. Run queries.sql in pgAdmin. Never commit credentials.

## Methods
Adjusted close is used for returns and moving averages. Daily return = close / previous close - 1. Annualized volatility = sample daily return standard deviation times sqrt(252). Drawdown = close / running maximum - 1. Monthly returns compare month-end observations (last month may be partial). Comparisons use common dates. Period returns can cover different dates if ticker histories differ. Correlation uses pairwise available daily returns. No predictive model or trading advice. Yahoo Finance availability and ticker history may vary, especially after corporate actions. Synthetic demo is fictional, not market evidence.

## Portfolio deliverables
Export the analyzed CSV for Excel or Power BI; build KPI cards, a trend line, monthly returns and a correlation view. Document actual findings only after retrieving real data. Live download and Streamlit UI were not tested in the creation environment; core analytics were tested on demo data.
