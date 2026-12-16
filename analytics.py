import pandas as pd
import numpy as np
TICKERS=['RELIANCE.NS','TCS.NS','INFY.NS','HDFCBANK.NS','ICICIBANK.NS','SBIN.NS','TMPV.NS','BHARTIARTL.NS','ITC.NS','^NSEI']
def download(tickers=TICKERS, period='5y'):
    import yfinance as yf
    frames=[]
    for ticker in tickers:
        try:
            x=yf.Ticker(ticker).history(period=period,auto_adjust=True)
            if x.empty: continue
            x=x.reset_index(); x['Date']=pd.to_datetime(x['Date']).dt.tz_localize(None).dt.normalize(); x['Ticker']=ticker
            frames.append(x[['Date','Ticker','Open','High','Low','Close','Volume']])
        except Exception as e: print(ticker,e)
    if not frames: raise RuntimeError('No data returned. Check internet and ticker symbols.')
    return pd.concat(frames,ignore_index=True)
def analyze(df):
    df=df.copy(); df['Date']=pd.to_datetime(df['Date']); df=df.dropna(subset=['Date','Ticker','Close']); df=df[df.Close>0].drop_duplicates(['Ticker','Date']).sort_values(['Ticker','Date'])
    g=df.groupby('Ticker')['Close']; df['Return']=g.pct_change(fill_method=None)
    for n in [20,50,200]: df[f'MA{n}']=g.transform(lambda s:s.rolling(n).mean())
    df['Volatility20']=df.groupby('Ticker')['Return'].transform(lambda s:s.rolling(20).std()*np.sqrt(252))
    df['Drawdown']=df.Close/g.cummax()-1
    return df
def summary(df):
    g=df.groupby('Ticker'); out=g.Close.agg(['first','last']); out['Total return %']=(out['last']/out['first']-1)*100; out['Annualized volatility %']=g.Return.std()*np.sqrt(252)*100; out['Max drawdown %']=g.Drawdown.min()*100
    return out.drop(columns=['first','last'])
