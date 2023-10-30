#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
===== 05. Portfolio Optimization and CAPM =====
===== 05.01 Portfolio Optimization Section Introduction
All this section is about Modern Portfolio Theory and Capital Asset Pricing Model (CAPM)
It gives Fundamental Ideas of modern finance: diversification, Sharpe Ratio, Efficient Frontier, Capital Market Line.
We are going very logically:
  1) Return (on an asset) - the core financial measurement, distribution of the return and how to characterize it
  2) Model returns / prices as time series. Look at Return as something time-varying and try to predict it.
      Can we predict returns based on past values?
          - Answer: very hard.
          - If we can predict returns, we wouldn't need portfolios - just pick the best asset, portfolio is suboptimal
  3) Accept defeat: it is not possible to predict returns, realize portfolios are more realistic solution

SECTION OUTLINE

- start with the probably most famous portfolio: S&P 500. It was not created used the technics in this section,
  but it is real world example of the portfolio
- Risk (define risk), how diversification mitigates risk

This is one of the first concepts in this section. Risk is bad and creating a portfolio reduces risk. So,
portfolios are good. Next, how to characterize the portfolio in terms of two important quantities:

- Mean (expected return) and its Variance of a portfolio

Mean and Variance are extremely important, as what we are end up doing is called Mean-Variance Optimization.

- Mean-Variance Optimization

That is, we are going to look at how to find a portfolio with the best mean and variance.

- Linear and Quadratic Programming - two convex optimization technics. They allow to solve for the optimal portfolio,
  given a set of constraints (the limits how you can invest, e.g. constraint = can't invest > 100% of wealth)
- this groundwork will lead us to some Fundamental concepts in finance: Efficient Frontier, Sharpe Ratio, CAPM, etc.


===== 05.02 The S&P500

- SP500 was created not using technics we discuss in this section, however introduce some key terms
- SP500 is a real world example of the portfolio
- Many use SP500 as a proxy for "the market"

Example of the Portfolio
- Suppose we have $1000 to invest
- $300 in Apple, $250 in Google, $250 in Starbucks, $200 in IBM
- Notice: 300 + 250 + 250 + 200 = 1000
- if we divide both sides by 1000, we get fractions on the left side and 1 on the right side: (300+250+250+200)/1000=1
- fractions tell us which percent of wealth has been invested in each security
- 30% in Apple, 25% in Google, 25% in Starbucks, 20% in IBM
- in Portfolio Theory, we call those fractions "weights", and weights must sum to 1 (100%)

So what are the weights for SP500?
- SP500 is a cap-weighted index: weight for each company are proportional to that company's market capitalization.
w(i) = (1 / All_companies_capitalization) * MarketCap(i), where:
- w(i) is a weight of i-th company in SP500,
- MarketCap(i) is a market capitalization of company i, and MarketCap(i) = Number of Shares (i) * SharePrice(i)
All_companies_capitalization = SUM from j = 1 to D (MarketCap(j)) = sum of each company market capitalization
Companies in SP500 was chosen by committee (by people), with several requirements: min market cap, min trading volume
and that the company must be listed on the NYSE or NASDAQ.


===== 05.03 What is Risk
So in this section, we are going to begin to explore a new topic: Portfolio Optimization and Modern Portfolio Theory.
- One Particular Fact: stock returns are RANDOM. Similar as coin toss is random.
- We generally don't ask: "What will the next 10 coin tosses be?". We know intuitively, that this is silly question.
- Better question: How coin toss is distributed? and
- Are some coins correlated with other coins?
- Can we exploit those relationships in order to optimally allocate our resources?

This particular lecture will discuss RISK.
- In finance there are several ways to characterize "risk", but in this course we will focus on standard deviation.
The question is, why this is appropriate measure of risk?

Predicting Stock Returns
- Think of the prediction as the "expected return" at some point in the future
- The question isn't will you be wrong, but how wrong? (at this point these prediction is wrong to some degree)
- If your prediction is 10%, and the realized return is 9% - not bad
- If the realized return is -20% - very bad!
- Standard deviation tells how much the return will deviate from its expected value (how bad prediction will be)
(the standard deviation characterizes how far away the samples of a random variable can deviate from its mean)
As you can see, there's a direct relationship between this statistical concept and this financial concept of
how bad your prediction of the return will be.

Which would you prefer? - testing intuition about risk.
Graph with Stock A return 20% and Stock B return 10%. The same volatility. We prefer Stock A: LARGER PROFIT!

Another graph: Stock A and Stock B returns are same and = 10%, but different volatility. We prefer Stock B: LESS RISK!
REMEMBER: in reality, you don't know when these wild swings in price are going to happen, because they are
in the future. So avoiding high volatility is generally desirable.

Another graph (3rd case): Stock A return 55% and high volatility, Stock B return 30% and less volatility. HARD TO SAY!
- This scenario is what will likely be encountered in the real-world
- Trade-off risk with reward (it's generally the case that higher return also means higher risk)
- Could be a personal decision (maybe you just don't like taking on risk)
- Could be age (younger == more risk tolerance, more time to recover)
- "Target Retirement" funds - automatically adjust risk level based on the date you are plan to retire. Rule: in the
  early years, more volatility is acceptable in exchange for higher rewards, and in the later years they avoid risk at
  the cost of also having lower expected returns. There are many funds to choose from, by level of performance/risk.

Summary
- We want to avoid risk. Why? (Two graphs with zero risk asset and volatile Starbucks stock)
With linear asset, we can buy at any time and sell at any time, and we are making a constant amount of profit per unit
of time we invested in that asset. For volatile asset, emotions can guide your decisions.

We can't predict the future. So although there is a general trend upward, there are still many opportunities to lose.


===== 05.04 Why Diversify

Diversification
- We have all heard this: diversification is good, diversify your income stream, diversify your business, etc. Why
- "Don't pull all your eggs in one basket!"
- Why? It's RISKY! We discuss Risk in previous lecture. In this lecture we discuss how diversification can limit risk.

Which would you prefer?
Given Stock A and B returns r1 and r2 are both normal and has same mean (mu) and variance (sigma^2), A&B are independent
- Invest everything in stock A?
- Invest everything in stock B?
- Invest half in stock A and half in stock B?
- Note: A & B are independent -> uncorrelated

Return is the same:
No matter which option we choose, our expected return is mu:
- if invested only in stock A: expected return is mu
- if invested only in stock B: expected return is mu
- if half invested in stock A and half in stock B: expected return is 0.5*mu + 0.5*mu = mu

Risk (again, we use standard deviation as a proxy for risk):
- Standard deviation (risk) of investing only in stock A or B: sd(r1) = sd(r2) = sigma
- Standard deviation (risk) if invest half in stock A and half in stock B:

        var(1/2 * r1 + 1/2 * r2) = 1/2 * sigma^2, -> sd = sqrt(1/2 * sigma^2) = 1/sqrt(2) * sigma

Diversification is good!
- 2 stocks with exact same expected return and variance (risk)
- investing half in stock A and half in stock B gives same expected return, but SMALLER RISK.
- variance goes down by factor of 1/2, -> standard deviation (risk) goes down by factor of 1/sqrt(2)
- because they're independent, what happens to one stock will NOT AFFECT the other (as two baskets with eggs):
    if one stock goes down, it says nothing about what will happen to the other stock.

If stocks were not independent, calculations will not be so simple.


===== 05.05 Describing a Portfolio (pt 1)

Now we describe portfolio mathematically. It is going to consist of few definitions and some statistics.

- Must do before "optimizing" a portfolio. This is necessary to optimize the portfolio which is the goal of this section
- Portfolio is a set of WEIGHTS, which tells us proportion of each asset in our portfolio
- E.g. Apple, Google, Starbucks, IBM
- $10000 investment
- $2500 in Apple, $5000 in Google, $1500 in Starbucks, $1000 in IBM
- The corresponding weights are: 0.25, 0.5, 0.15, 0.1

Weight Vector
w = a vector of length D
w(i) = proportion of money invested in asset i
i = 1..D, where D = number of assets
NOTE about CONSTRAINTS:
- SUM for i from 1 to D (w(i)) = 1: Sum of all weights must be equal to 1
- w(i) >= 0: sometimes we apply this constraint, that quite common to disallow short-selling
- Short-selling: essentially, selling ("borrowing") an asset you don't own, and buying it back at a later date
- You hope it will go down in price, so you buy it for less than you "sold"
- Opposite of when you "really buy": then you want the price to go up
Whether you allow negative weights or not, it is still must be that the sum of the weights should be 1.

More Definitions
- Portfolio Theory is concerned with the returns over single period:

        R(i) = return on asset i

    Return is a random variable, and therefore it has a distribution, mean, variance, and standard deviation and so on.

- Expected Value (математическое ожидание) aka Mean of return i:

        E(R(i)) = mu(i) (vector form: mu. Vector of length D with combined assets mus)

- Since we have multiple assets, we are not just concerned with the variance of each R(i), because it is possible for
    different assets to be correlated, thus a full characterization of the second order statistics would require the
    covariance matrix SIGMA (capital sigma letter):

        E{ (R(i) - mu(i)) * (R(j) - mu(j)) } = SIGMA(i, j) (matrix form: SIGMA(DxD))

    Each element in SIGMA(i, j) is equal to the expected value of (R(i) - mu(i)) * (R(j) - mu(j)): this is the
    covariance between asset i and asset j. If i=j, this is just a variance of asset i. SIGMA is D by D size matrix.

What's next?
- So far: weights, return, expected return, covariance
- 2 key statistics:
    - Expected return of the portfolio: mu(p) = E(R(p))
    - Variance of the portfolio return: sigma(p)^2 = var(R(p))

2 Risky Assets
Simplest case: 2 assets only. We need only one parameter w - the weight of asset 1, the weight of asset 2 will be 1-w.
- Return of the portfolio would be:

        R(p) = w*R(1) + (1-w)*R(2)

- Suppose R(1) = 20%, R(2) = 10%
- Suppose we invest 100% into asset 1, then w = 1, R(p) = R(1) = 20%. Same if invest all in asset 2.
- What if I invest 50% into asset 1, and 50% in asset 2?
- 0.5*20% + 0.5*10% = 15% - the mixture of the 2 assets.

Portfolio return is a function of random variables (so it's also random variable with own distribution, mean, variance)
- The mean of the portfolio return is just expected value of R(p):

        E(R(p)) = E(w*R(1) + (1-w)*R(2))
        = w*(E(R(1)) + (1-w)*E(R(2)) # since the expectation is a linear operator and w and 1-w are not random variables

    So, mean of the portfolio is a weighted sum of the expected return on each asset:

        mu(p) = w*mu(1) + (1-w)*mu(2)

Portfolio Return Variance
It is more tricky, because R1 and R2 could be correlated. Let's start with definition of the variance:

        var(R(p)) = E{ (R(p) - mu(p))^2 }

If we plug in what we know for R(p) and mu(p), we just get the weighted sums of R1 and R2 and mu1 and mu2:

        = E{[w*R1 + (1-w)*R2 - w*mu1 - (1-w)*mu2]^2}

The trick is to group all with coefficient w and all with coefficient 1-w:

        = E{[w*(R1-mu1) + (1-w)*(R2-mu2)]^2}

The expand out the square to get three different terms:

        = E{w^2 * (R1 - mu1)^2}   +   E{(1-w)^2 * (R2 - mu2)^2}   +   2*E{w * (1-w) * (R1-mu1) * (R2-mu2)}

We recognize that each of that three terms are quantities that we already know: variance of R1, variance of R2 and the
covariance between our R1 and R2:

        = w^2 * var(R1)   +   (1-w)^2 * var(R2)   +   2*w*(1-w)*cov(R1,R2)

What does this tell us?... @todo to note, only listen
Alternative way to write this is in terms of the correlation rather than the covariance.
- When 2 assets are independent, we reduce our variance, but if they are not independent, we have one additional term!


===== 05.06 Describing a Portfolio (pt 2)
Mean and Variance of Portfolio Return
- In this lecture, we'll go from 2 assets to D assets
- But first, let's consider an interesting observation in the 2 asset case

In finance, an important plot is the risk/return plot. We saw this earlier in financial basics section. This is the plot
where we plot the standard deviation (стандартное отклонение) on the horizontal axis, and the mean on the vertical axis.
As an exercise, we can consider what kind of shape this plot would have for varying values of w.

Write down our variables

First, write down the expressions we found for mu(p) and sigma(p) (remember, sigma^2 = variance):

        mu(p) = w*mu1 + (1-w)*mu2  # goes to y-axis
        sigma(p)^2 = w^2 * sigma1^2 + (1-w)^2 * sigma2^2 + 2*w*(1-w)*sigma(1,2)  # goes to x-axis

Next step is to essentially eliminate w. We're trying to find a sigma(p)^2 as a function of mu(p) or vice versa.
We can do so by rearranging the equation from mu(p).

Eliminate w
First, isolate w:

        mu(p) = w*mu1 + (1-w)*mu2
        mu(p) = w*mu1 + mu2 - w*mu2
        mu(p) - mu2 = w*(mu1-mu2)
        w = (mu(p) - mu2) / (mu1 - mu2)

Replace w
@todo miss formulas, only result here:

        sigma(p)^2 = a*mu(p)^2 + b*mu(p) + c

- Variance is just a quadratic in terms of the mean (try it on paper if you don't see it right away).
- If we plot variance vs. mean, we'd get a parabola, but we actually plot standard deviation which gives us a hyperbola

More than 2 assets: Start from mu(p)
We won't get a nice shape, but we can still derive mean and variance
@todo miss formulas, only result here:

        mu(p) = w^T * mu  # vectorized form: dot product between w and vector of expected returns mu

Variance of portfolio
Requires a little more linear algebra trickery.
@todo miss formulas, only result here:

        var(R(p)) = E{(R(p)-mu(p))^2} = w^T * SIGMA * w, where w is weight vector and SIGMA is the covariance matrix

Summary (what we did so far)
- Described all the components of a portfolio that are relevant for the modern portfolio theory:
    - weights (must sum to 1)
    - Return of each asset, mean vector, and covariance matrix
- Derive mean and variance for the 2 asset case which gives a parabola when we plot variance against the mean
- Derive mean and variance for D-asset case, which gives us matrix expressions for mu(p) and var(p)
- Will be used for mean-variance optimization, Sharpe ratio, etc.
"""

# ===== 05.07 Visualizing Random Portfolios and Monte Carlo Simulation (pt 1)
# In this lecture we know how to do some basic computation in order to create risk/return plot and work with portfolios
# in code. We'll be focusing in SYNTHETIC DATA just to get a hang of what's going on, in next lecture, we'll get back to
# working with real stocks. Notebook name: 2 Stock Portfolio.ipynb

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
np.random.seed(11111111)

mean_return = 0.01 * np.random.randn(2)
print(mean_return)

rho = 0.01 * np.random.randn()
print(rho)

sigmas = np.exp(np.random.randn(2))
print(sigmas)

cov = np.diag(sigmas**2)
print(cov)

sigma12 = sigmas[0] * sigmas[1] * rho
cov[0, 1] = sigma12
cov[1, 0] = sigma12
print(cov)
