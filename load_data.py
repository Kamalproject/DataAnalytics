import pandas as pd
from sqlalchemy import create_engine,URL
df=pd.read_csv("Walmart_Sales.csv")
df.columns=df.columns.str.strip().str.lower()
if "date" in df.columns:
    df['date']=pd.to_datetime(df['date'],dayfirst=True)

url=URL.create(
    "postgresql+psycopg",
    username="postgres",
    password="1234",
    host="localhost",
    port=5432,
    database="DataProject",
)
engine=create_engine(url)
df.to_sql("sales",engine,index=False,if_exists="replace")
print("Loaded rows ",len(df))
print(df.columns.tolist())
