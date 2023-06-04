#!/usr/bin/env python
# -*- coding: utf-8 -*-

# ===== 10. VIP Regime Detection and Sequence Modeling with Hidden Markov Models =====

# ===== 10.5. HMM for Modeling Volatility Clustering in Code
# wget -nc https://lazyprogrammer.me/course_files/SPY.csv
from hmmlearn import hmm
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
np.random.seed(1)

df = pd.read_csv('SPY.csv', index_col='Date', parse_dates=True)
print(df)

returns = np.log(df['Close']).diff()
returns.dropna(inplace=True)
# returns.hist(bins=50)
# plt.show()

# Create Hidden Markov Model:
# n_components: number of hidden states, in our case =2 (low and high volatility). If number of hidden states not known,
# use hyperparameter selection methods like AIC, BIC, cross validation
# covariance_type: ...very long explanation...
model = hmm.GaussianHMM(n_components=2, covariance_type='diag')
print(returns)
X = returns.to_numpy().reshape(-1, 1)
print(X)
model.fit(X)

Z = model.predict(X)
print(Z)

def plot_subplots(Z):
    fig, ax = plt.subplots(figsize=(10, 5))
    plt.subplot(211)
    plt.plot(Z)
    plt.subplot(212)
    plt.plot(returns)
    plt.show()

# plot_subplots(Z)

def plot_colorized(Z):
    # we want to draw different segments in different colors accordnig to state
    fig, ax = plt.subplots(figsize=(10, 5))

    # first create arrays with NaN
    returns0 = np.empty(len(Z))
    returns1 = np.empty(len(Z))
    returns0[:] = np.nan
    returns1[:] = np.nan

    # fill in the values only if the state is the one corresponding to the array
    returns0[Z == 0] = returns[Z == 0]
    returns1[Z == 1] = returns[Z == 1]
    plt.plot(returns0, label='state 0')
    plt.plot(returns1, label='state 1')
    plt.legend()
    plt.show()

# plot_colorized(Z)

# transition matrix (provide more insights)
print(model.transmat_)

model.transmat_ = np.array([
    [0.999, 0.001],
    [0.0001, 0.9999],
])

# run inference again
Z = model.predict(X)

# plot_subplots(Z)
plot_colorized(Z)
