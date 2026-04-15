---
course: "CSC2412"
title: "CSC2412 - Lecture 02"
tags: [grad, lecture]
---

Jan 20

Learning something about the world implies things about individuals, so restricting studies to reveal nothing about an individual is too strong
i.e. statistical info pertaining to the individual

Need to seperate statistical and personal
Test: can you remove an individual's data from a study and still learn the infomation?
yes = statistical, no = personal

Private/Safe Algorithms should do almost the same no matter if my data is included/excluded/changed in the dataset

Model
Dataset: X = (x1, ..., xn), n = size of dataset, x_i in U (universe of possible x's)
e.g. U = {0, 1}^d
each row x_i represent one person's data

Data Analysis Algorithm: A (or sometimes mu)
A is randomized, which provides the protection for privacy

Neighbouring Datasets
(fixed n) Change: X, X' are neighbouring if modifying one row x_i of X give X'
(variable n) Remove/Add: ... if adding or removing one row x_i to or from X gives X'

A is differentially private (lets call it DP) if for all neighbouring X, X'
A(X) ~= A(X'), as probability distributions (since A is randomized)

A is delta-tv DP if for all neighboring X, X'
d_tv(A(X), A(X')) < delta
i.e. for all subsets S within range of A
| P_A[A(X) in S] - P_A[A(X') in S] | <= delta
(Assume dataset is fixed, and only A is randomized)

Don't want to make assumptions about datasets, often times impossible to be i.i.d.

No good choice of delta, either delta <= 1/2n or >= 1/2n

<=, for any 2 n sized datasets X, X'
| P_A[A(X) in S] - P_A[A(X') in S] | <= 1/2
Based on the triangle inequality over X_1 = X, ..., X_n = X' (n times max for any datasets), so <= 1/2n * n <= 1/2
So basically almost constant output.
I.e. if we completely change the input data then probablity only changes by at most 1/2

>=, "Name and Shame" algorithm, reveals everything about at least one of the datapoints
e.g. A goes over each x_i, outputs it w/ probablity delta


A is epsilon DP if for all neighboring X, X'
for all subsets S within range of A
e^-eps <= P[A(X) in S] / P[A(X') in S] <= e^eps
For small enough epsilon, think of it as 1-eps, 1+eps instead

Intend to make epsilon a small constant

Doesn't allow name and shame, since we have a nonzero probability divided by zero probability
Stronger than delta tv DP


Example
Randomized Response
q: X -> {0,1}, represents someone answering a yes/no question (preferably one that they don't want to answer)
Average is 1/n (q(x_1) + ... q_(x_n))
Random device for flipping answers (truthfully or falsy)
If randomizer have probability above 0.5, then it provides some useful signal

A(X) = {y_i}, where y_i are independent
y_i = q(x_i) with prob e^eps / (1 + e^eps) > 1/2
else 1-q(x_i) with prob 1 / (1 + e^eps) < 1/2


Proof for A = RR is epsilon DP

Imagine X, X', same except some x_i -> x_i'
WTS for any S in range A = {0, 1}^n
P[A(X) in S] <= e^eps P[A(X') in S]

Stronger:
For all y in {0,1}^n
P[A(X) = y] <= e^eps P[A(X') = y]

P[A(X) = y] / P[A(X') = y] =
P[y_1(x_1) = y_1] ... until n /
Same thing except x_i
= P(y_i(x_i) = y_i) / P(y_i(x'_i) = y_i)
There are only 2 probabilities due to RR, which have ratio, in the worst case, equal to e^eps



