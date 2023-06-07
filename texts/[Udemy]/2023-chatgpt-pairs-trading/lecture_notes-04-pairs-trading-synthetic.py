#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(2)  # case 1: under- then over-perform
# np.random.seed(16)  # case 2: overperforms even when stocks perform poorly
# np.random.seed(44)  # case 3: buy and hold wins


def plot_series(s, s_mean, ub, lb, title=''):
    plt.plot(s, label='Series')
    plt.plot(s_mean, label='Mean')
    plt.plot(ub, label='Upper Bound')
    plt.plot(lb, label='Lower Bound')
    plt.legend()
    if title:
        plt.title(title)


def gen_mean_reversed():
    x0 = 1 / (1 - 0.9)
    sigma = 1  # standard deviation
    s = [x0]
    for t in range(300):
        s.append(1 + 0.9 * s[-1] + np.random.randn() * sigma)
    return x0, sigma, s


def gen_prices(initial_value, sigma):
    s = [initial_value]
    for t in range(300):
        s.append(s[-1] + np.random.randn() * sigma)
    return s


x0, sigma, data = gen_mean_reversed()
plt.plot(data)
plt.title('Mean reversed series as it is')
plt.show()

asset1 = gen_prices(100, 1)

asset2 = np.array(asset1) + np.array(data)  # asset2 price is asset1 price + mean reverted signal
# or, alternatively: asset1+asset2 = mean reverted signal

asset1 = pd.Series(asset1)
asset2 = pd.Series(asset2)

asset1.plot()
asset2.plot()
plt.show()

asset1.plot()
(asset2-x0).plot()
plt.show()

asset1_mean = asset1.rolling(window=30).mean()
asset1_std = asset1.rolling(window=30).std()
asset2_mean = asset2.rolling(window=30).mean()
asset2_std = asset2.rolling(window=30).std()
z1 = (asset1 - asset1_mean) / asset1_std
z2 = (asset2 - asset2_mean) / asset2_std

spread = z1 - z2
spread.plot()
plt.title('Spread computed from assets in one scale')
plt.show()

# Compute rolling mean and standard deviation of the spread
spread_mean = spread.rolling(window=30).mean()
spread_std = spread.rolling(window=30).std()

upper_bound = spread_mean + 2 * spread_std
lower_bound = spread_mean - 2 * spread_std

plot_series(spread, spread_mean, upper_bound, lower_bound, title='Spread')
plt.show()

long_signal = (spread < lower_bound).astype(int)
short_signal = (spread > upper_bound).astype(int)

# Compute the position for each asset
asset1_position = long_signal - short_signal
asset2_position = short_signal - long_signal

plt.figure(figsize=(20,10))
plt.subplot(211)
plot_series(spread, spread_mean, upper_bound, lower_bound, title='Spread')
plt.subplot(212)
plt.plot(asset1_position, label='pos 1')
plt.plot(asset2_position, label='pos 2')
plt.legend()
plt.show()

# compute the cumulative return
asset1_returns = asset1.pct_change()
asset2_returns = asset2.pct_change()
daily_return = asset1_position.shift(1) * asset1_returns + \
               asset2_position.shift(1) * asset2_returns
daily_return.plot()
plt.title('Net Return when you NOT EXTEND position')
plt.show()

cumulative_return = (daily_return.fillna(value=0) + 1).cumprod()
cumulative_return.plot()
plt.title('Cumulative Gross Return when you NOT EXTEND position')
plt.show()

# Extend the positions
position1_filled = asset1_position.copy()
position1_filled[asset1_position == 0] = np.nan
position1_filled = position1_filled.ffill()

position2_filled = asset2_position.copy()
position2_filled[asset2_position == 0] = np.nan
position2_filled = position2_filled.ffill()

# Long-only
# position1_filled[position1_filled < 0] = 0
# position2_filled[position2_filled < 0] = 0

position1_filled.plot()
position2_filled.plot()
plt.show()

# Compute the portfolio returns
daily_return2 = position1_filled.shift(1) * asset1_returns + \
                position2_filled.shift(1) * asset2_returns
daily_return2.plot()
plt.title('Net Return when you EXTEND position')
plt.show()

cumulative_return2 = (daily_return2.fillna(value=0) + 1).cumprod()
cumulative_return2.plot()
plt.title('Cumulative Gross Return when you EXTEND position')
plt.show()

# compare position not extended vs extended
plt.figure(figsize=(20,10))
plt.plot(cumulative_return, label='without hold (position NOT EXTENDED)')
plt.plot(cumulative_return2, label='with hold (position EXTENDED)')
plt.plot(asset1 / asset1.iloc[0], label='buy and hold 1')
plt.plot(asset2 / asset2.iloc[0], label='buy and hold 2')
plt.legend()
plt.show()
