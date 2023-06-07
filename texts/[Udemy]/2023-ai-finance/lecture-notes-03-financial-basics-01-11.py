#!/usr/bin/env python
# -*- coding: utf-8 -*-

# ===== 03. Financial Basics =====
#
# ===== 03.01. Introduction
# What financial data is.
# Investing is a Gambling == Probability
# Where to get data from? No standard datasets. We need most recent data.
# Technical Analysis based on historical stock prices and volume information.
# Opposed to Fundamental Analysis
# Most financial analysis techniques focus on the return rather than the price (roughly, return is how much stock
# goes up and down in a given period)
# Stock Returns Modeling - Understanding the distribution of returns: if you know probability distribution
# your returns come from => you can calculate expected value and volatility.
# Often returns are normally distributed, but this is not necessarily the case.
# What kind of modeling? 1) QQ-plot 2) quantitative methods (hypothesis testing - statistics)
# 3) Confidence intervals 4) skewness 5) keratosis 6) correlation 7) covariance
# Mini-intro to machine learning in finance: Gaussian Mixtures (what is it and why it good for modeling returns)
# Then: Volatility Clustering - important feature of stock returns: behaviour of returns changes over time,
# and that how it changes, related to how it has changed recently. This helps predict behaviour of returns.
# Then: Price simulation. It important in finance, because allows to model all the possible futures. Can be used for:
# calculate expected price and confidence bounce (доверительные границы) of that prediction, backtest trading strategies
#
# ===== 03.02. Getting Financial Data
# Data is not free in finance (competitive industry). In ML, bleeding-edge ML data repositories are secret.
# Quandl - very popular company with financial data, provides Core Financial Data (and fundamental) vs Alternative Data.
# Fundamentals Data (contains qualitative and quantitative data) could be applied in ML context, but won't be discussed
# Examples of fundamental data: profitability, revenue, assets, liabilities, growth potential,
# Debt-to-equity (DE) ratio, price-to-earnings (PE) ratio
# Quantopian: another platform. Allow to backtest trading strategies (run code on platform and use its data)
# Pandas Data Reader - python lib that download finance data from many sources
# AlphaVantage: Y Combinator startup (pay attention at ALPHA word)
# Yahoo Finance (shut down in 2017) and yfinance python lib. yfinance works without API key.
#
# ===== 03.03. Getting Financial Data (Code)
#
# FIRST - SOME COMMON CODE
import yfinance as yf
import os
import random
import pandas as pd
import matplotlib.pyplot as plt
from glob import glob
symbols = ['MMM','ABT','ABBV','ACN','ATVI','AYI','ADBE','AMD','AAP','AES','AET',
    'AMG','AFL','A','APD','AKAM','ALK','ALB','ARE','ALXN','ALGN','ALLE',
    'AGN','ADS','LNT','ALL','GOOGL','GOOG','MO','AMZN','AEE','AAL','AEP',
    'AXP','AIG','AMT','AWK','AMP','ABC','AME','AMGN','APH','APC','ADI','ANDV',
    'ANSS','ANTM','AON','AOS','APA','AIV','AAPL','AMAT','APTV','ADM','ARNC',
    'AJG','AIZ','T','ADSK','ADP','AZO','AVB','AVY','BHGE','BLL','BAC','BK',
    'BAX','BBT','BDX','BRK.B','BBY','BIIB','BLK','HRB','BA','BWA','BXP','BSX',
    'BHF','BMY','AVGO','BF.B','CHRW','CA','COG','CDNS','CPB','COF','CAH','CBOE',
    'KMX','CCL','CAT','CBG','CBS','CELG','CNC','CNP','CTL','CERN','CF','SCHW',
    'CHTR','CHK','CVX','CMG','CB','CHD','CI','XEC','CINF','CTAS','CSCO','C','CFG',
    'CTXS','CLX','CME','CMS','KO','CTSH','CL','CMCSA','CMA','CAG','CXO','COP',
    'ED','STZ','COO','GLW','COST','COTY','CCI','CSRA','CSX','CMI','CVS','DHI',
    'DHR','DRI','DVA','DE','DAL','XRAY','DVN','DLR','DFS','DISCA','DISCK','DISH',
    'DG','DLTR','D','DOV','DWDP','DPS','DTE','DRE','DUK','DXC','ETFC','EMN','ETN',
    'EBAY','ECL','EIX','EW','EA','EMR','ETR','EVHC','EOG','EQT','EFX','EQIX','EQR',
    'ESS','EL','ES','RE','EXC','EXPE','EXPD','ESRX','EXR','XOM','FFIV','FB','FAST',
    'FRT','FDX','FIS','FITB','FE','FISV','FLIR','FLS','FLR','FMC','FL','F','FTV',
    'FBHS','BEN','FCX','GPS','GRMN','IT','GD','GE','GGP','GIS','GM','GPC','GILD',
    'GPN','GS','GT','GWW','HAL','HBI','HOG','HRS','HIG','HAS','HCA','HCP','HP','HSIC',
    'HSY','HES','HPE','HLT','HOLX','HD','HON','HRL','HST','HPQ','HUM','HBAN','HII',
    'IDXX','INFO','ITW','ILMN','IR','INTC','ICE','IBM','INCY','IP','IPG','IFF','INTU',
    'ISRG','IVZ','IQV','IRM','JEC','JBHT','SJM','JNJ','JCI','JPM','JNPR','KSU','K','KEY',
    'KMB','KIM','KMI','KLAC','KSS','KHC','KR','LB','LLL','LH','LRCX','LEG','LEN','LUK',
    'LLY','LNC','LKQ','LMT','L','LOW','LYB','MTB','MAC','M','MRO','MPC','MAR','MMC','MLM',
    'MAS','MA','MAT','MKC','MCD','MCK','MDT','MRK','MET','MTD','MGM','KORS','MCHP','MU',
    'MSFT','MAA','MHK','TAP','MDLZ','MON','MNST','MCO','MS','MOS','MSI','MYL','NDAQ',
    'NOV','NAVI','NTAP','NFLX','NWL','NFX','NEM','NWSA','NWS','NEE','NLSN','NKE','NI',
    'NBL','JWN','NSC','NTRS','NOC','NCLH','NRG','NUE','NVDA','ORLY','OXY','OMC','OKE',
    'ORCL','PCAR','PKG','PH','PDCO','PAYX','PYPL','PNR','PBCT','PEP','PKI','PRGO','PFE',
    'PCG','PM','PSX','PNW','PXD','PNC','RL','PPG','PPL','PX','PCLN','PFG','PG','PGR',
    'PLD','PRU','PEG','PSA','PHM','PVH','QRVO','PWR','QCOM','DGX','RRC','RJF','RTN','O',
    'RHT','REG','REGN','RF','RSG','RMD','RHI','ROK','COL','ROP','ROST','RCL','CRM','SBAC',
    'SCG','SLB','SNI','STX','SEE','SRE','SHW','SIG','SPG','SWKS','SLG','SNA','SO','LUV',
    'SPGI','SWK','SBUX','STT','SRCL','SYK','STI','SYMC','SYF','SNPS','SYY','TROW','TPR',
    'TGT','TEL','FTI','TXN','TXT','TMO','TIF','TWX','TJX','TMK','TSS','TSCO','TDG','TRV',
    'TRIP','FOXA','FOX','TSN','UDR','ULTA','USB','UAA','UA','UNP','UAL','UNH','UPS','URI',
    'UTX','UHS','UNM','VFC','VLO','VAR','VTR','VRSN','VRSK','VZ','VRTX','VIAB','V','VNO',
    'VMC','WMT','WBA','DIS','WM','WAT','WEC','WFC','HCN','WDC','WU','WRK','WY','WHR','WMB',
    'WLTW','WYN','WYNN','XEL','XRX','XLNX','XL','XYL','YUM','ZBH','ZION','ZTS']
# print(symbols)
# print(len(symbols))
# exit(0)

# first file: https://github.com/lazyprogrammer/financial_engineering/blob/master/get_data.py
# symbols list got from Kaggle repo
# Note about Google and Apple stocks splits, this is important and will be covered later in course
# not all the symbols could be get from Yahoo Finance
if False:
    symbols.append('SPY')

    if not os.path.exists('data'):
        os.mkdir('data')

    for symbol in symbols:
        if not os.path.exists(f"data/{symbol}.csv"):
            data = yf.download(symbol, start="2010-01-01", end="2018-12-31")
            if data.size > 0:
                data.to_csv(f"data/{symbol}.csv")
            else:
                print("Not saving...")

    # delete small files (will not exec because it will start to download it again)
    for symbol in symbols:
        filename = f"data/{symbol}.csv"
        if os.path.isfile(filename):
            s = open(filename).readlines()
            if len(s) < 10:
                os.system(f"rm data/{symbol}.csv")
#exit(0)

# next file: https://github.com/lazyprogrammer/financial_engineering/blob/master/append.py
if False:
    files = glob('data/*.csv')
    full_df = None
    for f in files:
      print(f)
      df = pd.read_csv(f)

      symbol = f.split('/')[1].split('.')[0]
      df['Name'] = symbol

      if full_df is None:
        full_df = df
      else:
        # full_df = full_df.append(df, ignore_index=True)  # append was removed from Pandas
        full_df = pd.concat([full_df, df], ignore_index=True)

    full_df.to_csv('sp500full.csv', index=False)
#exit(0)

# first file: https://github.com/lazyprogrammer/financial_engineering/blob/master/append_small.py
if False:
    small_symbols = {'MMM', 'ABT', 'ABBV', 'ACN', 'ATVI', 'ADBE', 'AMD', 'AAP', 'AES',
      'AFL', 'AKAM', 'IBM', 'GOOG', 'SBUX', 'AAPL', 'SPY'}

    sample = random.sample(symbols, 100)

    small_symbols = small_symbols | set(sample)

    full_df = None
    for symbol in small_symbols:
      f = f"data/{symbol}.csv"
      if os.path.exists(f):
        df = pd.read_csv(f)
        df['Name'] = symbol
        if full_df is None:
          full_df = df
        else:
          # full_df = full_df.append(df, ignore_index=True)  # append was removed from Pandas
          full_df = pd.concat([full_df, df], ignore_index=True)

    full_df.to_csv('sp500sub.csv', index=False)

# ===== 03.04. Understanding Financial Data
# How to understand financial data we download previously
# Block of time - candles explanation
# Physical market analogue, orderbook explanation
# Candle - is a summary of trade events. Some value info was lost during the process
# Time series - central structure. equally period of time
# Adj Close - will be explained later

# ===== 03.05. Understanding Financial Data (Code)
# We will use similar dataset that have some missing data and has no Adj Close column:
# source: https://www.kaggle.com/camnugent/sandp500 (source of the list of S&P500 symbols too)
# wget -nc https://lazyprogrammer.me/course_files/all_stocks_5yr.csv
if False:
    df = pd.read_csv('all_stocks_5yr.csv')
    print(df.head())
    print(df.info())
    print(df['Name'].unique())
    print(df['Name'].unique().shape)
    print(df[df['Name'] == 'IBM'])
    ibm = df[df['Name'] == 'IBM']
    print(ibm['close'])
    ibm['close'].plot()
    # plt.show()
    print(df['date'].min(), df['date'].max())

    # We usually work with close price in finance so we want transform given dataframe to another with rows as dates and
    # columns as Name of the stock
    dates = pd.date_range(df['date'].min(), df['date'].max())  # just an index
    print(dates)
    close_prices = pd.DataFrame(index=dates)  # DataFrame with no columns, just contains index
    close_prices.index.name = 'date'  # rename index as it created nameless
    print(close_prices)
    symbols = df['Name'].unique()
    df2 = pd.DataFrame(data=ibm['close'].to_numpy(), index=ibm['date'])
    print(df2)
    for symbol in symbols:
        df_sym = df[df['Name'] == symbol]
        df_tmp = pd.DataFrame(data=df_sym['close'].to_numpy(), index=df_sym['date'], columns=[symbol])
        df_tmp.index = pd.to_datetime(df_tmp.index)
        close_prices = close_prices.join(df_tmp, on='date')  # left join by default
    print(close_prices)
    print(close_prices.info())
    # there will be many NaN values as markets are closed on weekends and holidays. later we handle this.
    close_prices.to_csv('sp500_close.csv')

# now read dataframe from CSV and it is the same as before, except that it doesn't know that the frequency of the dates
# are daily. Not a problem unless you need this info in a downstream computation.
if False:
    close2 = pd.read_csv('sp500_close.csv', index_col=0, parse_dates=True)
    print(close2)
    print(close2.info())
    close2['IBM'].plot()
    plt.show()

# ===== 03.06. Dealing with Missing Data
# Data may abruptly ends or begins, or data may missing in-between, technical problems (glitch in API or similar)
# Many reasons: company might be aquired (LinkedIn purchased by Microsoft in 2016 and delisted),
# company not exists before some date but we want to include it in analysis, low liquidity (no trades, no price)
# Solution?
# Linear interpolation? - Wrong! Why? 1) We use future data for this! Big no-no in finance.
# Forward filling - just copy latest known data to fill missing data - Best solution! pandas: fillna(method='ffill')
# Backward filling (pandas: fillna(method='bfill')), but only after forward fill!
# NOTE: weekends and holidays are not considered as missing data! So we just can drop such rows entirely.
# The difference between Friday and Monday is one day in "trading" time, but not in "real" time.

# ===== 03.07. Dealing with Missing Data (Code)
close_prices = pd.read_csv('sp500_close.csv', index_col=0, parse_dates=True)
print(close_prices)
print(close_prices.info())
# close_prices['IBM'].plot()
#plt.show()

# drop rows with all nan (most likely correspond to weekends, holidays (non-trading days), and even it not true, we
# can't do any better with such data)
close_prices.dropna(axis=0, how='all', inplace=True)  # axis=0 mean consider rows,how='all' mean all data in row are NaN
# close_prices['IBM'].plot()
#plt.show()

print(close_prices.isna().sum())  # show how many missing values left. isna() executed for every cell,
#            and sum executed along one axis at a time so result is a number of missing values for each individual stock

print(close_prices.isna().sum().sum())  # so we call sum() twice and have number of missing values in total

# now we determine how many stocks must be backward-filled
print(close_prices.iloc[0, :].isna().sum())  # check how many stocks have a missing value in the first row of dataframe
# iloc[0, :] - get the first row, isna() return boolean if it empty, and sum() all the booleans

# first, we must do forward filling
close_prices.fillna(method='ffill', inplace=True)
print(close_prices.isna().sum().sum())

# and second, do backward filling
close_prices.fillna(method='bfill', inplace=True)
print(close_prices.isna().sum().sum())  # now it prints 0, so there is no more missing data
# close_prices.plot(legend=False, figsize=(10, 10))  # see the result on plot
#plt.show()

# one common operation in finance is to plot the relative stock price over time (this allows us to more easily compare
# growth or lack thereof of different stocks).
close_prices_normalized = close_prices / close_prices.iloc[0]  # divide each column of stock by its initial (first)
# value, so the initial value become one, and then each subsequent value will be the ratio between the current value and
# initial value. It allows us to easily see the cumulative return on each stock
# close_prices_normalized.plot(legend=False, figsize=(10, 10))
#plt.show()

# Determine what is the most perfomance stock is (excersize, spoiler: it is NVDA):
print(close_prices_normalized.max().idxmax())

# ===== 03.08. Returns
# How to calculate? Are there different kinds of returns? We answer these questions in that lecture.
# Return always defined over some time period: month, day, year or even a minute, assuming there is no dividents
# Return is a percent: R = (P(final) - P(initial))/P(initial) = P(final) / P(initial) - 1: the definition of net return
# And usual Net Return call as Return or Simple Return
# R(t) = P(t)/P(t-1) - 1: rewriting net return with t time periods
# Example. Initial investment: $100. Get back: $120. Net return is: (120-100)/100 = 20/100 = 20%
# Example. Initial investment: $100. Get back: $80. Net return is: (80-100)/100 = -20/100 = -20%
# Simple Gross Return: 1 + R(t) = P(t)/P(t-1), where R(t) is a Net Return. Shows how much our investments increased or
# decreased compared to the number one.
# Example: I invest $100 and get back $120 -> gross return is 1.2 (1.2 times more than number one)
# Example: I invest $100 and get back $80 -> gross return is 0.8 (0.8 times more than number one)
# Simple Gross Returns come from Net Return, adding 1 to both sides of Net Return equation
# Log Return (continuously compounded return): r(t) = log(1+R(t)) = log(P(t)/P(t-1)) = log(P(t)) - log(P(t-1))
# Log Return is very important yet very strange, and convenient for modeling the movement of stock prices with log price
# Log Return is just the log if Gross Return. small letter r(t) mean Log Return, and p(t) = log(P(t)) (Log Price)
# Log Return is just a difference in log prices, and instead of doing multiplication and divisions, do addition and subs
# r(t) = p(t) - p(t-1): another definition of Log Return
# Returns are Very Small, so financial engineers works with "basis points" (1/100 of a percent, or 1% of 1%)
# For small x, x ~= log(x+1), so if returns are small, log returns and returns roughly the same and equal distribution
# Cumulative Returns Example: Given daily returns R1, R2, ..., R252, and initial Price P0, Want: P252?
# Answer: P252 = P0*(1+R1)*(1+R2)...(1+R252).
# Average Daily Return: what constant return would I have to get every day in order to achieve the same final P?
# P252 = P0*(1+R)^252. So:
# P0*(1+R)^252 = P0*(1+R1)*(1+R2)...(1+R252)
# Solve for R: R = (П(1+Ri))^(1/252) - 1, where П and i goes from 1 to 252.
# And R+1 is also called geometric mean for (1+Ri).
# Average Daily Log Return. what happens if we use log returns instead?
# Start with: P0(1+R)^252 = P0(1+R1)(1+R2)...(1+R252)
# Take the log from both sides: 252*log(1+R) = Sum(log(1+Ri), where Sum and i goes from 1 to 252.
# Solve for r: r = 1/252 * Sum(r(i)), where Sum and i goes from 1 to 252.
# Avoiding Terminology - just pay attention to the math which is unambiguous.
# Baseline value (from ChatGPT lecture)
# Baseline value for Log Returns = 0 (log(Pt/P0) = log(P0/P0) = log 1 = 0)
# Baseline value for Gross Returns = 1 (no make money, no loose money)
# Baseline value used for filling NaN returns when strategy do nothing.

# ===== 03.09. Adjusted Close, Stock Splits, and Dividends
# Adjusted Close column: related to Close column and does some kind of adjustment.
# What kind of adjustment? Should we care? Which one should we use? Let answer these questions.
# Adjusted Close column standard explanation: it takes Close column and adjusts it to to stock splits and dividends.
# Stock Splits
# You must buy whole shares (can't buy fractional shares). What if the share price is $100,000? Trade become difficult,
# and the share become less liquid.
# Company goes to splits. Ex: 2-to-1 split. Mean: for each share that currently exists, create two and halve the price
# Ex.: I own 100 shares of a stock worth $100 per share. 2-to-1 split. Now I own 200 shares, each worth $50.
# 10-for-1 split: stock price will be divided by 10
# Google and Apple both did stock splits in 2014
# So, Adjusted Close and Close are the same for the final row of the data set. They are also the same going backwards
# up to the point of the latest stock split. After that, everything is adjusted going backwards.
# Dividends
# Apple dividends history: https://investor.apple.com/dividend-history/default.aspx
# Google does not pay dividends as they believe that they can bring more value to investors, investing to themselves
# We will ignore dividends. All technics in this course still apply
# Ex. for dividends: Stock closes at $20. After closing, company pays $1 per share in dividends. Adjusted Close=20-1=19.
# Return with Dividend
# Dt = dividend payment at time t
# 1+Rt = (Pt + Dt) / P(t-1)
# Why we mention about splits and dividends? For some API (e.g. Yahoo Finance) the Close price (non-adjusted) already
# accounts for stock splits, and Adjusted Close price only differ in dividend payments
# So we are going to use the Close price rather the Adjusted Close price.
# Any discussion about whether you should use Close or Adj Close? Make your simulat. as close to the real world as poss.

# ===== 03.10. Adjusted Close (Code)
# Our dataset contains the Adjusted Close column, as Kaggle's dataset not.
# wget -nc https://lazyprogrammer.me/course_files/sp500sub.csv
import pandas as pd
df = pd.read_csv('sp500sub.csv', index_col='Date', parse_dates=True)
print(df)

# Plot Google's close prices
goog = df[df['Name'] == 'GOOG']
# goog[['Close', 'Adj Close']].plot(figsize=(10,10))
# plt.show()

# Plot Apple's close prices
aapl = df[df['Name'] == 'AAPL']
# aapl[['Close', 'Adj Close']].plot(figsize=(10,10))
# plt.show()

# ===== 03.11. Back to Returns (Code)
# Use Kaggle's dataset
# wget -nc https://lazyprogrammer.me/course_files/all_stocks_5yr.csv
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv('all_stocks_5yr.csv', parse_dates=True)
print(data)

sbux = data[data['Name'] == 'SBUX'].copy()
print(sbux)
# sbux['close'].plot()
# plt.show()

# We need previous close price to calculate return
sbux['prev_close'] = sbux['close'].shift(1)
print(sbux)

sbux['return'] = sbux['close'] / sbux['prev_close'] - 1
print(sbux)

sbux['return2'] = sbux['close'].pct_change(1)  # calculate returns with internal function .pct_change()
print(sbux)

# sbux['return'].hist(bins=100)  # histogram of returns - distribution of returns - would be bell-shaped (normal distr.)
# plt.show()

print(sbux['return'].mean(), sbux['return'].std())

sbux['log_return'] = np.log(sbux['return'] + 1)
print(sbux)
# sbux['log_return'].hist(bins=100)
# plt.show()
print(sbux['log_return'].mean(), sbux['log_return'].std())
