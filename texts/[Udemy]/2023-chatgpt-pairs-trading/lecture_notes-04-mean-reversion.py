#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def plot_series(z, z_mean, upper_bound, lower_bound, title=''):
    plt.plot(z, label='original standardized series')
    plt.plot(z_mean, label='mean')
    plt.plot(upper_bound, label='UB')
    plt.plot(lower_bound, label='LB')
    plt.legend()
    if title:
        plt.title(title)


# you'll need ARIMA theory to understand this
# the value in series depends only on previous value
# see: extra_reading.txt
# 0.9 - coefficient for this equation
x0 = 1 / (1 - 0.9)
sigma = 1  # standard deviation
data = [x0]
for t in range(300):
    # if t == 0:
    #     x = 1 + 0.9 * x0 + np.random.randn() * sigma
    # else:
    #     x = 1 + 0.9 * x + np.random.randn() * sigma
    x = 1 + 0.9 * data[-1] + np.random.randn() * sigma
    data.append(x)

plt.plot(data)
plt.title('Initial random series as it is')
plt.show()

series = pd.Series(data)

# standardize the series
# ignore the problem of looking into the future for now
z = (series - series.mean()) / series.std()

z_mean = z.rolling(window=30).mean()
z_std = z.rolling(window=30).std()
upper_bound = z_mean + 2 * z_std
lower_bound = z_mean - 2 * z_std

plot_series(z, z_mean, upper_bound, lower_bound, title='Standardized series')
plt.show()

long_signal = (z < lower_bound).astype(int)
short_signal = (z > upper_bound).astype(int)

plt.figure(figsize=(20,10))
plt.subplot(211)
plot_series(z, z_mean, upper_bound, lower_bound)
plt.subplot(212)
plt.plot(long_signal, label='long signal')
plt.plot(short_signal, label='short signal')
plt.legend()
plt.show()

position = long_signal - short_signal
plt.figure(figsize=(20,10))
plt.subplot(211)
plot_series(z, z_mean, upper_bound, lower_bound)
plt.subplot(212)
plt.plot(position, label='position')
plt.legend()
plt.show()

# compute the cumulative return
daily_return = position.shift(1) * series.pct_change()
daily_return.plot()
plt.title('Net Return when you NOT EXTEND position')
plt.show()

cumulative_return = (daily_return.fillna(value=0) + 1).cumprod()
cumulative_return.plot()
plt.title('Cumulative Gross Return when you NOT EXTEND position')
plt.show()

position_filled = position.copy()
position_filled[position == 0] = np.nan
position_filled = position_filled.ffill()
position_filled.plot()
plt.title('Position filled (extended)')
plt.show()

print(position_filled.head(50))

plt.figure(figsize=(20,10))
plt.subplot(211)
plot_series(z, z_mean, upper_bound, lower_bound)
plt.subplot(212)
plt.plot(position_filled, label='position filled')
plt.legend()
plt.show()

# compute the cumulative return again
daily_return2 = position_filled.shift(1) * series.pct_change()
daily_return2.plot()
plt.title('Net Return when you EXTEND position')
plt.show()

print(daily_return2.head(50))

cumulative_return2 = (daily_return2.fillna(value=0) + 1).cumprod()
cumulative_return2.plot()
plt.title('Cumulative Gross Return when you EXTEND position')
plt.show()

# compare position not extended vs extended
plt.figure(figsize=(20,10))
plt.plot(cumulative_return, label='without hold (position NOT EXTENDED)')
plt.plot(cumulative_return2, label='with hold (position EXTENDED)')
plt.plot(series / series.iloc[0], label = 'buy and hold')
plt.legend()
plt.show()

# now let's try with rolling mean and std
# so as not to "cheat" when computing z-score
series_mean = series.rolling(window=30).mean()
series_std = series.rolling(window=30).std()
z = (series - series_mean) / series_std

z_mean = z.rolling(window=30).mean()
z_std = z.rolling(window=30).std()
upper_bound = z_mean + 2 * z_std
lower_bound = z_mean - 2 * z_std

plot_series(z, z_mean, upper_bound, lower_bound, title='NO CHEATING!)))')
plt.show()

# do the same script for the new generated standardized z,
# use plt.xlim because z is shorter than original series because of rolling mean and std
