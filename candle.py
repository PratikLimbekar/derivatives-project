import pandas as pd
import mplfinance as mpf

# Read data
df = pd.read_csv('data2/1_NIFTY25OCT24650CE.csv', index_col=0, parse_dates=True)

# Column names must be: Open, High, Low, Close, Volume (case-sensitive)
# If your columns are lowercase, rename them:
df.columns = [col.capitalize() for col in df.columns]

# Plot candlestick
mpf.plot(df, type='candle', style='charles', volume=True, title='NIFTY Options')