---
course: "STA238"
title: "STA238 - Notes"
tags: [undergrad, notes]
---

learn R, which is peepee poopoo python
Assignments have inclass and R coding components

Understand Data
Statistic: number in context (6inch dong)
Statistics: data (too many dongs)
Analysis: Prediction, decisions, estimation

n Data values: x_i (Observed)
Random variables: X_i (Not Observed)

Some random mechanism behind the data, e.g. noisy measurements, random samples

Univariate, collect measurements on n units

SUMMARIZE
Average and kill all non-conformists
Mean: \bar{x} or \bar{x}_n, probability version is E(X)
Median: q_n(0.5), 50th percentile, .5 quantile, Average lookin ass (middle or average of 2 middles)

Interpolation of q_n(p)
k = floor(p(n+1))
q_n(p) = x_k + alpha(x_k+1 - x_k)
where alpha = p(n+1) - k

R calculates this differently

5 number summary
Min, 1st quartile, Median, 3rd quantile, Max

Std: sqrt(Variance) = \sqrt( \sum_{i=1}^n (x_i - \bar x)^2 / n-1 )
Where n-1 is the degrees of freedom
Have n data points, formula uses bar x so once we have n-1 of the data points, we know all data

Probabilistic Analogue: \sigma = sqrt(E(X - EX)^2)

If data is iid with N(\mu, sigma^2), we have within:
1 std: 68%
2 std: 95%
3 std: 99.7%

Data that follows this is maybe bell shaped
We also measure spread with:
Range = Max - Min
Interquartile Range = 3rd Quartile - 1st Quartile

Absolute Deviation = |x_i - Median| for all i
Median Absolute Deviation (MAD) = Median( |x1 - Median|, |x2 - Median|, ..., |xn - Median| )
Helps alleviate the effect of outliers in data

Visual Data
Histogram: Bin the data into m bins (intervals closed on left, open on right)
i-th bin is B_i = [x_0 + (i-1)b, x_0 + ib) and we can adjust the b's to make them non fixed values
Height of rectangle is the # of data points in bin (frequency)

Bins too big, lose features
Bins too small, histogram too noisy

Box plots
1.5 * iqr for big lines

Empirical Cumulative Distribution Function (ecdf)
Graphical approximation to CDF
For a RV X, F(x) = P(X <= x)

For data x_1, ..., x_n
Cumulative Frequency at x is number of data values x_i <= x
Relative cumulative frequency is cumulative frequency / n

F_n(x) = 1/n sum_{i=1}^n I(x_i <= x)
Looks like a step function

Histogram: scale hieght to proportion of observations in ith bin = # of x_j of B_i / n
# of xj in B_i / n * |B_i| (width) = \hat f(x)
which is the estimate of density function

Kernel Density Estimate
Smoothed density histogram
What would a density histogram look like with lots of data and narrow bins

Kernels
Want to scale and shift them to center at each datapoint and extend to h above and below each data point

For RV X,Y
E(X+Y)=E(X)+E(Y)
Var(X+Y) = Var(X) + Var(Y) if independent
E(aX) = aE(X)
Var(aX) = a^2 Var(X)

If iid
Var(bar X_n) = sigma^2 / n
sd(bar X_n) = sigma / sqrt(n)

aX = N(a mean, a^2 sigma^2)
X+Y = N(mean_x + mean_y, Var(X+Y))
So its still normally distributed
Z = N(0, 1)
X = mean + sigmaZ = N(mean, sigma^2)

If X_i is normals with N(mean, sigma^2)
X_i ~ N(mean, sigma^2 / n)

LLN and CLT are asymptotic results (for large n)

Alison Gibbs is thicc white Karen H Wong

Chebyshevs Inequality


