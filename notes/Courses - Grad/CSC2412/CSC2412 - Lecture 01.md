---
course: "CSC2412"
title: "CSC2412 - Lecture 01"
tags: [grad, lecture]
---

Jan 12
Intro and Attacks

Approaches to protecting sensitive data
- no sensitive data collection
- remove PII (personal identifying info), traditional approach, but still can map non-PII data to individuals

Example: Myki (public transport card tap on/off)
No names/ids, only tap on/off events tied to some random id per card
To break:
1. Identify own card
2. Identify friend's card based on same trips (now we know all their trips)

Only need a few pieces of info to sus out a unique person
Auxilary data can also be used, and other datasets can be combined together

Difference in Attack: for agg defense, can reconstruct from agg data
Sometimes you can reconstruct sensitive columns, but then it still might be unable to individually identify participants

Tracing Attacks
DNA data from medical study (Aggregated frequencies of alleles)
Medical studies are usually high dimensions, few data points
Estimate the average population (different dataset)
Somehow we get hands on DNA of one of the suspected participants

Then infer if someone is in the study if it is closer to the study data or the public (dot product then threshold the output differences)

Fundamental Law of Info Recovery
Too many accurate agg data destroys privacy


Dinur Nissim Attack
X = (...y_i... | b_i) for i in {1, ..., n} (n people in the dataset)
bunch of public information (y_i) and private bits (b_i)
y_i in Y = {0,1}^d  (possible space)

Queries pi: Y -> {0,1}
e.g. pi(y_i) = 1 iff participant i has a PhD

q_pi(X) = 1/n sum_n pi(y_i) b_i
Basically correlation between public data and private bits (percentage of people with PhDs and depression)

Theorem: Suppose for each pi:Y->{0,1}, the attacker gets answer a_pi
s.t. |a_pi - q_pi(X)| <= alpha (allow for extra injected noise)
then the attacker can compute dataset b' in {0,1}^n (guess at private bits)
s.t. |{i: b'_i != b_i}| <= 4 alpha n

Not practical since attack has access to all info (we can relax this in exchange for accuracy)
Expoential number of possible pi's, since it can rely on all y_i's dimensions

Attack:
find any b' s.t. for all pi |a_pi - q_pi(x)| <= alpha
Basically limits b'?
