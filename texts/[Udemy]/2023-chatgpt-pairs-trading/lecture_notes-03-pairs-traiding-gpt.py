#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf

# Ideas:
# Cointegration to find weights for long and short
# Position improvement (exit position in the middle, not the extremas)
# Net returns are not asset-wise additive but asset-wise additive if weighted
# Log returns are not asset-wise additive


# Define the ticker symbols for KO and PEP
tickers = ['KO', 'PEP']  # Coca-Cola and Pepsi
# tickers = ['MSFT', 'AAPL']  # Microsoft an AAPL
# tickers = ['V', 'MA']  # Visa and Mastercard
# tickers = ['PG', 'JNJ']  # Procter and Gamble and Johnson and Johnson
# tickers = ['T', 'VZ']  # AT&T and Verizon
# tickers = ['BTC-USD', 'ETH-USD']



# Retrieve the historical prices for the tickers
prices = yf.download(tickers, start='2020-01-01', end='2023-03-18')['Adj Close']

# Print the last 5 rows of the prices DataFrame
print(prices.tail())

asset1 = prices[tickers[0]]
asset2 = prices[tickers[1]]

# Compute the rolling mean and standard deviation for each asset
asset1_mean = asset1.rolling(window=30).mean()
asset1_std = asset1.rolling(window=30).std()
asset2_mean = asset2.rolling(window=30).mean()
asset2_std = asset2.rolling(window=30).std()

# Compute the z-scores for each asset based on its rolling mean and standard deviation
z1 = (asset1 - asset1_mean) / asset1_std
z2 = (asset2 - asset2_mean) / asset2_std

# Compute the spread
spread = z1 - z2

# Compute the rolling mean and std of the spread
spread_mean = spread.rolling(window=30).mean()
spread_std = spread.rolling(window=30).std()

# Compute the rolling z-score for the spread
# spread_zscore = (spread - spread_mean) / spread_std

# Compute upper and lower bounds for the spread
upper_bound = spread_mean + 2 * spread_std
lower_bound = spread_mean - 2 * spread_std

# Compute the long and short signals
long_signal = (spread < lower_bound).astype(int)
short_signal = (spread > upper_bound).astype(int)

# Compute the positions for each asset
asset1_position = long_signal - short_signal
asset2_position = -long_signal + short_signal

# Extend the signal
asset1_position_old = asset1_position.copy()
asset1_position[asset1_position == 0] = np.nan
asset1_position.ffill(inplace=True)
asset2_position_old = asset2_position.copy()
asset2_position[asset2_position == 0] = np.nan
asset2_position.ffill(inplace=True)

# Long-only (better than with shorts)
asset1_position[asset1_position < 0] = 0
asset2_position[asset2_position < 0] = 0

# Compute the portfolio logarithmic returns
asset1_returns = asset1.pct_change()
asset2_returns = asset2.pct_change()
asset1_log_returns = np.log(asset1 / asset1.shift(1))
asset2_log_returns = np.log(asset2 / asset2.shift(1))
portfolio_log_returns = asset1_position.shift(1) * asset1_log_returns + \
                        asset2_position.shift(1) * asset2_log_returns
portfolio_returns = asset1_position.shift(1) * asset1_returns + \
                    asset2_position.shift(1) * asset2_returns

# Compute the total logarithmic returns and plot the results
# plt.plot(portfolio_log_returns.cumsum())
plt.plot((portfolio_returns + 1).cumprod() - 1)  # portfolio_returns + 1 = Gross Return
plt.title("Pairs Trading Algorithm")
plt.xlabel("Date")
plt.ylabel("Total Logarithmic Returns")
plt.show()

# Plot the trading signal - what does it look like?
plt.plot(asset1_position)
plt.plot(asset2_position)
plt.show()

# What should the trading signal be? Plot spread vs upper bound / lower bound
plt.plot(spread, label='Spread')
plt.plot(lower_bound, label='LB')
plt.plot(upper_bound, label='UB')
plt.legend()
plt.show()

# Compare with buy-and-hold
plt.plot(asset1_log_returns.cumsum(), label='1')
plt.plot(asset2_log_returns.cumsum(), label='2')
plt.plot(portfolio_log_returns.cumsum(), label='algo')
plt.legend()
plt.show()
