from openchart import NSEData
import datetime
import pandas as pd
import matplotlib.pyplot as plt
import re

nse = NSEData()

nse.download()

end_date = datetime.datetime.now()
start_date = end_date - datetime.timedelta(days=3)

symbols = nse.search('NIFTY', exchange='NFO')
# print(symbols[:])

option_symbols = [s for s in symbols['Symbol'] if ("CE" in s or "PE" in s)
                  and (re.match(r'^NIFTY\d+[A-Z]{3}\d+CE|PE$', s))]
print(option_symbols[:20])

#openchart requires it to be NIFTY<YY><MMM><STRIKE><CE/PE>
#while we have NIFTY<

data_all = []

for i in option_symbols[:20]:
    data = nse.historical(
        symbol= i,
        exchange='NFO',
        start = start_date,
        end=end_date,
        interval='5m'
    )
    if len(data) > 10:
        data_all.append(data)

print("Jere")
for i in data_all:
    print(i)
# data = nse.historical(
#     symbol= 'NIFTY25SEP25300CE',
#     exchange='NFO',
#     start = start_date,
#     end=end_date,
#     interval='5m'
# )
# print(data)

nifty = nse.historical(
    symbol='NIFTY',
    exchange='NSE',
    start = start_date,
    end=end_date,
    interval='1m'
)

for i in data_all:
    plt.plot(data.index, data['Close'])
plt.show()

# data.to_csv('5min_3months_onestrikeprice.csv')
# nifty.to_csv('5min_3months_nifty.csv')

# print(type(data))
# print(data)
# print(nifty)

# print(data.columns)
# print(nifty.columns)