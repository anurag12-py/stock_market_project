import os
from sqlalchemy import create_engine
from analytics import download,analyze
if __name__=='__main__':
    engine=create_engine(os.environ['DATABASE_URL'])
    df=analyze(download()); df.columns=df.columns.str.lower()
    df.to_sql('stock_prices',engine,if_exists='replace',index=False)
    print('Loaded',len(df),'rows')
