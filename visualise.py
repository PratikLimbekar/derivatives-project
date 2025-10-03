import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ce = pd.read_csv('combined CE data from sept 2020 to sept 2025.csv')
# pe = pd.read_csv('combined PE data from sept 2020 to sept 2025.csv')

#Clean-up:

def convert_to_numeric(series):
    s = series.astype(str).str.replace(',', '').str.replace('₹','')
    return pd.to_numeric(s, errors='coerce')

ce = ce.dropna()
# pe = pe.dropna()


#get rid of the spaces columns chya naavamadhye
ce.columns = [c.strip() for c in ce.columns]

ce['Date'] = pd.to_datetime(ce['Date'], errors='coerce')

columns = ['Strike Price', 'Open','High', 'Low', 'Close', 'LTP', 'Settle Price', 
           'No. of contracts',     
       'Turnover * in  ₹ Lakhs', 'Premium Turnover ** in   ₹ Lakhs',
       'Open Int', 'Change in OI', 'Underlying Value']

for i in columns:
    if i in ce.columns:
        ce[i] = convert_to_numeric(ce[i])

ce = ce[ce['Date'].notna()]
ce = ce[ce['Strike Price'].notna()]

ce = ce.reset_index(drop=True)

print(ce.columns)
print(ce.shape)
print(ce.dtypes)
print(ce.head())
print(ce.size)

#Plotting
#
nifty = ce.groupby('Date')['Underlying Value'].first().sort_index().dropna()
# plt.title("Underlying Index (NIFTY) vs Time")
# plt.ylabel("NIFTY")
# plt.show()

mean_ltp = ce.groupby('Date')['LTP'].mean().sort_index().dropna()

fig, a = plt.subplots()
a.plot(mean_ltp.index, mean_ltp.values, label='Mean ltp')

b = a.twinx()
b.plot(nifty.index, nifty.values, color='tab:orange', label='NIFTY index')
plt.show()
