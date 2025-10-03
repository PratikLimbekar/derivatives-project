# from openchart import NSEData
# import pandas as pd
# import datetime
# import matplotlib.pyplot as plt

# nse = NSEData()

# nse.download()

# end_date = datetime.datetime.now()
# start_date = end_date - datetime.timedelta(days=180)

# # data = nse.historical(
# #         symbol= i,
# #         exchange='NFO',
# #         start = start_date,
# #         end=end_date,
# #         interval='5m'
# #     )

# nifty = nse.historical(
#     symbol='NIFTY',
#     exchange='NSE',
#     start = start_date,
#     end=end_date,
#     interval='5m'
# )

# print(nifty)

# # nifty.to_csv('nifty_3months.csv')

# plt.plot(nifty.index, nifty['Close'])
# plt.show()
from openchart import NSEData
import datetime
import re
import matplotlib.pyplot as plt

# Initialize NSEData
nse = NSEData()
nse.download()

# Set dates
end_date = datetime.datetime.now()
start_date = end_date - datetime.timedelta(days=90)

# Fetch NIFTY option symbols
symbols = nse.search('NIFTY', exchange='NFO')
option_symbols = [s for s in symbols['Symbol'] if s.startswith("NIFTY") and ("CE" in s or "PE" in s)]

# Extract expiry
def extract_expiry(symbol):
    match = re.match(r'NIFTY(\d{2})([A-Z]{3})\d+(CE|PE)', symbol)
    if match:
        yy, mon, _ = match.groups()
        expiry_str = f"20{yy}-{mon}-01"
        return datetime.datetime.strptime(expiry_str, "%Y-%b-%d")
    return None

expiry_dict = {s: extract_expiry(s) for s in option_symbols}
expiry_dict = {k: v for k, v in expiry_dict.items() if v is not None}

# Nearest expiry
today = datetime.datetime.now()
nearest_expiry = min(expiry_dict.values(), key=lambda x: (x - today).days if (x - today).days >= 0 else float('inf'))
nearest_options = [s for s, exp in expiry_dict.items() if exp == nearest_expiry]

# Get Nifty spot
nifty = nse.historical(symbol='NIFTY', exchange='NSE', start=start_date, end=end_date, interval='5m')
spot = nifty['Close'].iloc[-1]

# Helper: get strikes and sort by closeness to spot
def get_nearest_strikes(symbols, spot, option_type="CE", n=10):
    candidates = [s for s in symbols if s.endswith(option_type)]
    strikes = []
    for s in candidates:
        match = re.search(r'(\d+)(CE|PE)$', s)
        if match:
            strike = int(match.group(1))
            strikes.append((s, strike))
    # Sort by distance to spot
    strikes_sorted = sorted(strikes, key=lambda x: abs(x[1]-spot))
    # Take top n
    return [s[0] for s in strikes_sorted[:n]]

# Get top 10 CE and PE strikes
top_ce = get_nearest_strikes(nearest_options, spot, "CE", 10)
top_pe = get_nearest_strikes(nearest_options, spot, "PE", 10)

# Fetch data and plot
# plt.figure(figsize=(16, 12))

for idx, symbol in enumerate(top_ce):
    data = nse.historical(symbol=symbol, exchange='NFO', start=start_date, end=end_date, interval='1m')
    data.to_csv(f"data2/{symbol}.csv")
    # if len(data) > 10:
    #     plt.subplot(5, 2, idx+1)  # 5 rows x 4 cols = 20 plots
    #     plt.plot(data.index, data['Close'])
    #     plt.title(symbol)
    #     plt.xticks(rotation=45)

for idx, symbol in enumerate(top_pe):
    data = nse.historical(symbol=symbol, exchange='NFO', start=start_date, end=end_date, interval='1m')
    data.to_csv(f"data2/{symbol}.csv")
#     if len(data) > 10:
#         plt.subplot(5, 2, idx+1)  # 5 rows x 4 cols = 20 plots
#         plt.plot(data.index, data['Close'])
#         plt.title(symbol)
#         plt.xticks(rotation=45)

# plt.tight_layout()
# plt.show()