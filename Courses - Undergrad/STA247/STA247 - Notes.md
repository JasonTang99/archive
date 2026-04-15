---
course: "STA247"
title: "STA247 - Notes"
tags: [undergrad, notes]
---

## sta247

5 reps, different roles, 30 candidates

30P5

$$30*29*28*27*26 = \frac{30!}{\left( 30 - 5 \right)!} = 17,100,720$$

9 pairs of shoes, pick 2, how many ways to have unmatched, order don't matter

9 ways to match

$$\frac{18*17}{2} - 9 = 144$$

Direct counting

$$18*\frac{16}{2} = 144$$

12 guests, how many ways can at least 2 people have the same birthday, people are distinct

(If we consider them order doesn't matter, not all events are equally likely)

Ex. 2 children, {BB, BG, GG} is not of all equal likelihood

$$n\left( \Omega \right) - n\left( \text{diff\ birthdays} \right) = \left( 365 \right)^{12} - \frac{365!}{\left( 365 - 12 \right)!} = 9.34*10^{29}$$

Probability of 17.75% chance of same person

$$67500 = 2,2,3,3,3,5,5,5,5$$

$$2^{0},\ 2^{1},2^{2}$$

$$3^{0},\ldots$$

$$3*4*5 = 60$$

2a 7! (have to divide by 2!\*3! Cause 3 and 4 are repeated creating non distinct numbers)

2b 4\*6! (divide by 2!\*3! Again cause \^)

2c 3\*5\*4\*3\*2\*1\*3 = 9\*5! (divide by 2!\*3!)

4 $17P5 = \frac{17!}{\left( 17 - 5 \right)!}$

$$\frac{10!}{4!*3!*2!*1!}$$

For non distinct orderings, divide total if distinct by the sum of the factorials of the repeated objects

$$\frac{9!}{2!*2!*5!}$$

$$5!*5!$$

$$\frac{52!}{\left( 52 - 5 \right)!}*\frac{1}{5!}$$

Divide by 5! Cause there are 5! Ways to have that hand rearranged

$$\frac{12*11*10*9}{4!}*40$$

Order of objects don't matter, nCr

$$nCr = \frac{n!}{\left( n - r \right)!r!}$$

---

## Lec Oct 1

The number of 2 distinct pair hands from a standard deck of 52 cards is:

NOT $52*3*48*3*44$

Cause its counting the permutations of 2 pairs, overcounting cause the pairs can be rearranged and those are counted

$$13C1*4C2*12C1*4C2*11C1*4C1$$

The $13C1*12C1 = 13P2$ but order doesn't matter, so this one is wrong

$$13C2*4C2*4C2*11C1*4C1$$

This one is right

PMF Examples

Quiz is 20 4MC questions, student does quiz by random guessing

Define a random carriable for the number of correct answers and list the possible results

> $C =$ The \# of correct answers, $0 \leq C \leq 20 \in \mathbb{Z}$ (the domain is known as the support of the PMF)

Find Probability Mass Table for this RV

  C      0                                     1                                                                      2   3   4   5   6
  ------ ------------------------------------- ---------------------------------------------------------------------- --- --- --- --- ---
  P(c)   $$\left( \frac{3}{4} \right)^{20}$$   $$\left( \frac{3}{4} \right)^{19}\left( \frac{1}{4} \right)*20C1\ $$                   

Represent PMF as a function

$$P\left( C = c \right) =_{20}C_{c}*\left( 0.25 \right)^{c}*\left( 0.75 \right)^{20 - c}$$

CDF Cumulative Distribution Function

> CDF of a discrete random variable with probability mass function $P\left( x \right)$ is the cumulative probability up to and including $X = x$

$$F\left( b \right) = CDF$$

$$f\left( b \right) = PMF$$

$$F\left( b \right) = P\left( X \leq b \right) = \sum_{x \in x \leq b}^{}{f\left( x \right)}$$

Just add probabilities

Graph of CDF will be a non decreasing step function

$$a < b,\ F\left( a \right) \leq F\left( b \right)$$

$$\lim_{x \rightarrow c}{}$$

  S      0               1                 2                              3                                 4                               5                   6
  ------ --------------- ----------------- ------------------------------ --------------------------------- ------------------------------- ------------------- ----------------
  F(s)   $${0.5}^{2}$$   $$0.5*0.3*2C1$$   $$0.15*0.5*2C1 + {0.3}^{2}$$   $$0.05*0.5*2C1 + 0.3*0.15*2C1$$   $$0.05*0.3*2C1 + {0.15}^{2}$$   $$0.05*0.15*2C1$$   $${0.05}^{2}$$

$$P\left( S \geq 2 \right) = 1 - 0.55 = 0.45$$

Mean

$Let\ a,b \in \mathbb{R}$ with discrete random variable $X$, $E$ is the function representing the expected value

$$E\left\lbrack a \right\rbrack = a$$

$$E\left\lbrack X + a \right\rbrack = E\left\lbrack X \right\rbrack + a = \mu + a$$

$$E\left\lbrack \text{aX} \right\rbrack = aE\left\lbrack X \right\rbrack = a\mu\ $$

Variance

$$V\left( a \right) = 0$$

$$V\left( X + a \right) = V\left( X \right) = \sigma^{2}$$

$$V\left( \text{aX} \right) = a^{2}V\left( X \right) = a^{2}\sigma^{2}$$

Standard deviation

$$\text{SD}\left( a \right) = 0$$

$$\text{SD}\left( X + a \right) = SD\left( X \right) = \sigma$$

$$\text{SD}\left( \text{aX} \right) = aSD\left( X \right) = a\sigma$$

$$V\left( X \right) = E\left\lbrack \left( X - \mu \right)^{2} \right\rbrack = E\left\lbrack X^{2} - 2X\mu + \mu^{2} \right\rbrack$$

$$= E\left\lbrack X^{2} \right\rbrack - 2\mu E\left\lbrack X \right\rbrack + \mu^{2}$$

$$= E\left\lbrack X^{2} \right\rbrack - 2E\left\lbrack X \right\rbrack \cdot E\left\lbrack X \right\rbrack + E\left\lbrack X^{2} \right\rbrack = E\left\lbrack X^{2} \right\rbrack - E\left\lbrack X \right\rbrack^{2}\ $$

  x              0                 1                   2                  3                  4
  -------------- ----------------- ------------------- ------------------ ------------------ ------------------
  $$P(X = x)$$   $$\frac{1}{2}$$   $$\frac{17}{60}$$   $$\frac{2}{15}$$   $$\frac{1}{20}$$   $$\frac{1}{30}$$

$$P\left( \text{win} \right) = \frac{1}{20} + \frac{1}{30} = \frac{1}{12}$$

$$E\left( w \right) = 2 \cdot \frac{1}{12} - 0.5*\frac{11}{12} = - 0.29$$

Expect to lose on average \$0.29

$$V\left( w \right) = E\left\lbrack w^{2} \right\rbrack - E\left\lbrack w \right\rbrack^{2} = 0.4784\$^{2}$$

Stakes are tripled, win = 6\$, lose = -1.50

$$E\left( w \right) = 3\left( - 0.29 \right) = - 0.87$$

$$V\left( w \right) = 3^{2}\left( 0.4784 \right) = 4.3056$$

Variance of 3 of the first game

$$V\left( w_{1} + w_{2} + w_{3} \right) = V\left( w_{1} \right) + V\left( w_{2} \right) + V\left( w_{3} \right) = 3*0.4784 = 1.4352$$

Chebyshev Inequality

$$P\left( \left| X - \mu \right| < k\sigma \right) \geq 1 - \frac{1}{k^{2}}$$

$$P\left( \left| X - \mu \right| < k\sigma \right) = P\left( - \text{kσ} < X - \mu < k\sigma \right) = P\left( \mu - k\sigma < X < \mu + \text{kσ} \right)$$

How many SD from mean

Proof

If $x$ is a random variable, $\left| x - \mu \right| \geq 0$ random variable

Markov inequality: $P\left( x \geq a \right) \leq \frac{E\left( x \right)}{a}$

$P\left( \left| X - \mu \right| < k\sigma \right) = P\left( \left( x - \mu \right)^{2} < k^{2}\sigma^{2} \right) = 1 - P\left( \left( x - \mu \right)^{2} \geq k^{2}\sigma^{2} \right)$

$\geq 1 - \frac{E\left( \left( x - \mu \right)^{2} \right)}{k^{2}\sigma^{2}} = 1 - \frac{\sigma^{2}}{k^{2}\sigma^{2}} = 1 - \frac{1}{k^{2}}$