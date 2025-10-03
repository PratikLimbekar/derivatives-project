import pandas as pd
import matplotlib.pyplot as plt


data = pd.read_csv('data/0_NIFTY25OCT24950CE.csv')
nifty = pd.read_csv('nifty_3months.csv')


data['support'] = data['Low'] - (data['High'] ** 0.5)
data['ext_support'] = data['Low'] - (2 * (data['High'] ** 0.5))
data['avg_price'] = (data['support'] + data['ext_support']) / 2


nifty['support'] = nifty['Low'] - (nifty['High'] ** 0.5)
nifty['ext_support'] = nifty['Low'] - (2 * (nifty['High'] ** 0.5))
nifty['avg_price'] = (nifty['support'] + nifty['ext_support']) / 2


data.to_csv('data/0_NIFTY25OCT24950CE.csv', index=False)


fig, ax1 = plt.subplots(figsize=(12, 6))


ax1.plot(data['Timestamp'], data['High'], label='Option High', color='blue')
ax1.plot(data['Timestamp'], data['avg_price'], label='Option Avg Price', color='orange')
ax1.set_xlabel('Timestamp')
ax1.set_ylabel('Option Price', color='blue')
ax1.tick_params(axis='y', labelcolor='blue')

# Add grid
ax1.grid(True, linestyle='--', alpha=0.6)


# ax2 = ax1.twinx()
# ax2.plot(nifty.index, nifty['High'] - 24000, label='Nifty High - 24000', color='green')
# ax2.set_ylabel('Nifty (Adjusted)', color='green')
# ax2.tick_params(axis='y', labelcolor='green')


fig.suptitle('Option Prices vs Nifty High (Adjusted)')
ax1.legend(loc='upper left')
# ax2.legend(loc='upper right')

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
