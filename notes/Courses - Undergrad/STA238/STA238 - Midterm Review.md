---
course: "STA238"
title: "STA238 - Midterm Review"
tags: [undergrad, exam-review]
---

Bin width: b = 3.49 sn^{-1/3}
Kernel Density is sand around each point (kernel defines shape and bandwidth defines width)
Acts as probability distribution, symmetric about 0 and is 0 outside bandwidth
Scale by bandwidth: t = 1/h K(t/h)
Band width: h = 1.06 sn^{-1/5}
Also exists boundary kernels that are not symmetric about 0 (useful in boundaries)

ECDF: increase count by 1/N at each data point, flat otherwise
MAD (Median of Absolute Deviations): median( |x_i - median(x_i's)| )
percentile (p) = x_k + [p(n+1) - k] [x_k+1 - x_k] where k = floor(p(n+1))
Outliers are the ones outside of 1.5IQR past either top or bottom quartile (whisker plot ends at the furtherst point within this 1.5IQR

LLN, bunch of X's with finite mean and variance. The average of these random variables converges to actual mean with increasing number of X's
Chebyshev's Inequality: P(|X-mu| >= a) <= Var(X) / a^2
CLT: lim_n->\infty P( (bar{X} - mu)/(sigma/sqrt(n)) <= x) = phi(x)
CLT standardizes the averages to Normal(0, 1), so it also says that the average of a large number X's is normally distributed

P( Z_5000 >= \sqrt(5000)(2.06 - 2) / \sqrt(2) ) = phi(x)

Parametric Estimators
Probability distribution of X_i's represented by density f(x|theta), where theta is our parameter (could be a vector)
e.g. theta is mu, sigma in normal distributions
E(X), Var(X) depends on theta, which we have to guess
Estimate of theta is a function of data (is a statistic)
Estimator is a function of the random samples (is a random sample)

ECDF -> F
KDE -> f
Histogram -> Probability Mass Function
sample mean -> mu
sample median -> Median
sample variance -> Variance
MAD -> 3rd Quartile - Median

Linear Regression
Y_i = alpha + beta * x_i + U_i, where U_i ~ N(0, sigma^2)

Making a good estimator tells us how to make estimates
- unbiased
- consistent
- minimal variance
- Nice if we know its probability distribution

T is an unbiased estimator of theta is E(T) = theta
For variance estimation, use unbiased sample mean if available

Jensen's Inequality: E(g(x)) >= g(E(x)) for convex functions
In general, T being unbiased estimator for theta doesn't imply g(T) is unbiased for g(theta) except in the case of linear transformation (due to linearity of expectation)

First get F_T (t), then derive it to get f_T (t), then we can calculate E(T), and then bias

Consistency
T is consistent for parameter theta if for any epsilon lim_n->infty P(|T-theta|>epsilon) = 0
i.e. converges to what T is estimating

Probability distribution of an estimator is called a sampling distribution

19.1 E[T] = 3/n E[X_1^2 + X_2^2 + ... + X_n^2] = 3/n sum_i E[X_i^2] = 3/n sum_i int_-theta^theta p(x) x^2 dx = 3/n sum_i [1/2theta x^3/3] = 3/n n 1/2theta theta^3/3 = theta^2
But \sqrt(T) is not an unbiased, due to Jensen's inequality
19.2 E[1/2 X_1 + 1/3 X_2 + 1/6 X_3] = mu, when sum a_i = 1
19.3 a = 1/n, b = 0
19.5 M_n = min(X_i) ~ Exp(n lambda), so E[M_n] = n lambda, so when c = 1/n, E[cM_n] = lambda = mu
19.8
E[B_1] = 1/n sum_i E[Y_i / x_i] = 1/n sum E[(beta x_i + U_i) / x_i] = 1/n sum [beta + E[U_i / x_i]] = beta + 1/n sum E[U_i / x_i] = beta
E[B_2] = E[sum Y_i / sum x_i] = sum E[(beta x_i + U_i) / sum_j x_j] = E[ sum beta x_i / sum x_i ] = beta E[sum x_i / sum x_i] = beta
E[B_3] = E[sum x_iY_i / sum x_i] =
19.9 E[T] = E[e^{-Z/n}] (so Z has a pois(n mu) distribution), = E[ idk lol

T1 is more efficient than T2 => Var(T1) < Var(T2)
Relative efficiency of T2 relative to T1 = Var(T1) / Var(T2)

MSE(T) = E((T-theta)^2) = Var(T) if T is unbiased, else its
MSE(T) = Var(T) + Bias(T)^2

Here is the Bias Variance Tradeoff

20.1
Var[bar{X}] = 1/n^2 Var[X_1 + X_2 + ...] = 1/n^2 (Var[X_1] + Var[X_2] + ...) = sigma^2 / n
Var[bar_2{X}] = 1/4n^2 (Var[X_1 + ... + X_2n]) = sigma^2 / 2n
So X_2 is twice as efficient as X_n

20.2
T, lower MSE
For a < 6, prefer T, for >6, S, for =6, both are same MSE

20.3
E[T1] = 1/n sum_i E[X_i] = 1/n n (1/lambda^2) = 1/lambda^2
E[T2] = nE[M_n] = n 1/(n^2 lambda^2) = 1/n*lambda^2

So T2 is less variant and therefore more efficient (for any n > 1, for n = 1 its the same efficiency as T1)

20.4
E[3L - 1] = 3E[L] - 1 = 3E[N+1-M] - 1 = 3(N + 1 - 2(N+1)/3) - 1 = 3N + 2 - 2N - 2 = N
Var[3L - 1] = 9Var[N+1-M] = 9Var[M] = (N+1)(N-2)/2
Var[T2] = 9/4 Var[M]

Var[T3] / Var[T2] = 9 / 9/4 = 4
T2 is 4 times as efficient as T3

20.5
Rho is from 0 to 1, so will at worst be the same performance, but in a lot of cases will be better efficiency

20.8
E[T] = rE[bar{X}] + (1-r) E[bar{Y}] = mu
Var[T] = r^2 Var[bar X] + (1-r)^2 Var[bar Y] = r^2 sigma^2/n + (1-r)^2 sigma^2/m
= r^2 sigma^2 (1/n - 1/m) - sigma^2/m

2r sigma^2 / n - 2 (1-r) sigma^2/m = 0
2r/n - 2/m + 2r/m
r(m + n)/nm = 1/m
r = n/(m+n)

20.9
E[T1] = 1/n sum_i p = p
F(X) = p(X <= x) = 1 - p(X > x) = 1 - p(min(X_i) > x) = 1 - pi p(X_i > x)
= 1 - (1-p)^n if 0 <= x < 1 else 0

f(X) = n (1-p)^{n-1} if [0, 1)
E(X) = int_0^1 p n (1-p)^{n-1} dp
let u = 1-p, du = -dp
= - n int (1-u)u^{n-1} du = -n ( u^n / n - u^{n+1} / n ) = -n ( (1-p)^n - (1-p)^{n+1}/n )
= (1-p)^n (1-p - 1) = (1-p)^n p


20.11
Var[T1] = (sum_i x_i Var[Y_i]) / (sum_i x_i^2)^2 = sigma^2 (sum_i x_i) / (sum_i x_i^2)^2
Var[T2] = 1/n^2 sum_i 1/x_i^2 Var[Y_i] = sigma^2 / n (sum_i 1/x_i^2)
Var[T3] = n sigma^2 /(sum_i x_i)^2

Prior is initial guess of the theta we want to learn, more spread out if unsure (uniform in worst case), and low variance if we're sure about the prior
Prior Distribution: pi(theta)
Can also use Beta distribution f(y | alpha, beta) = Gamma(a + b) / Gamma(a)Gamma(b) y^{a-1} (1-y)^{b-1}

Bayes: P(B|A) = P(A|B) P(B) / P(A)
pi(theta | x) = f(x | theta) pi(theta) / m(x) (the marginal distribution P(x), can use law of total probability to make it equal to sum of all possible numberators)
f(x | theta) is the likelihood = pi_i f(x_i | theta), denoted as L(theta) sometimes

Posterior Distribution of theta: pi(theta | s) = pi(theta) f_theta(s) / m(s)
Is the probability distribution of theta after seeing s
The dividing by m(s) only acts to normalize the posterior density, and in many cases is unnecessary


7.1.1
p(theta | s = 11) = 1/5 * (1/2 + 1/2) = 1/5, 2/5 * (1/3 + 1/3), 2/5 * (3/4 + 3/4)

7.1.2


7.1.3
7.1.4
7.1.8
7.1.9
7.1.13
7.1.14
7.1.15

Bootstrap is the random sample from F, denoted with X_i^*
Keep resampling from X_i's
approximate probability of h(X_i's) with h(X_i^*'s)
Approximation is improved if we appreocimate a centered sample mean, or if we relate normalize it to a corresponding feature of the true distribution
