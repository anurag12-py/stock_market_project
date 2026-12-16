import streamlit as st
import pandas as pd
import plotly.express as px
from analytics import download,analyze,summary,TICKERS
st.set_page_config(page_title='Stock Market Analytics',layout='wide')
st.title('Indian Stock Market Trend & Risk Analysis')
st.caption('Historical analytics only; not a prediction or trading recommendation.')
@st.cache_data(ttl=3600)
def fetch(tickers,period): return download(tickers,period)
source=st.sidebar.radio('Data source',['Yahoo Finance','Upload CSV','Synthetic demo'])
if source=='Yahoo Finance':
    tickers=st.sidebar.multiselect('Tickers',TICKERS,default=TICKERS)
    period=st.sidebar.selectbox('Period',['1y','2y','5y'],index=2)
    if not tickers: st.stop()
    try: raw=fetch(tuple(tickers),period)
    except Exception as e: st.error(str(e)); st.stop()
    missing=set(tickers)-set(raw.Ticker)
    if missing: st.warning('Unavailable tickers: '+', '.join(sorted(missing)))
elif source=='Upload CSV':
    f=st.sidebar.file_uploader('CSV',type='csv')
    if f is None: st.stop()
    raw=pd.read_csv(f)
else:
    raw=pd.read_csv('demo.csv'); st.warning('Synthetic data: not actual market prices.')
try: df=analyze(raw)
except Exception as e: st.error(str(e)); st.stop()
if df.empty: st.error('No valid rows'); st.stop()
ticker=st.sidebar.selectbox('Stock',df.Ticker.unique()); x=df[df.Ticker==ticker]; s=summary(df); row=s.loc[ticker]
a,b,c,d=st.columns(4)
a.metric('Latest adjusted close',f'{x.Close.iloc[-1]:,.2f}'); b.metric('Period return',f"{row['Total return %']:.2f}%"); c.metric('Annualized volatility',f"{row['Annualized volatility %']:.2f}%"); d.metric('Max drawdown',f"{row['Max drawdown %']:.2f}%")
st.plotly_chart(px.line(x,x='Date',y=['Close','MA20','MA50','MA200'],title='Adjusted close and moving averages'),use_container_width=True)
st.plotly_chart(px.bar(x,x='Date',y='Volume',title='Trading volume'),use_container_width=True)
st.plotly_chart(px.line(x,x='Date',y='Drawdown',title='Drawdown'),use_container_width=True)
p=df.pivot(index='Date',columns='Ticker',values='Close'); common=p.dropna();
if not common.empty: st.plotly_chart(px.line(common/common.iloc[0]*100,title='Comparison on common dates (base 100)'),use_container_width=True)
r=df.pivot(index='Date',columns='Ticker',values='Return'); st.plotly_chart(px.imshow(r.corr(min_periods=20),zmin=-1,zmax=1,color_continuous_scale='RdBu_r',title='Daily return correlation'),use_container_width=True)
monthly=x.set_index('Date').Close.resample('ME').last().pct_change(fill_method=None)*100
st.plotly_chart(px.bar(monthly.dropna(),title='Monthly returns (%)'),use_container_width=True)
st.dataframe(s); st.download_button('Download analyzed CSV',df.to_csv(index=False),'stock_analysis.csv','text/csv')
