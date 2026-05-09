---
course: "CSC412"
title: "CSC412 - Notes"
tags: [undergrad, notes]
---

X = data
C = labels
Y = continuous values

Generative Assumption: that our data X ~ P_true(X) comes from a complex true distribution
Goal: P_theta (our model) that best matches P_true

Classifier:
P(C|X) = P_theta(X, C) / Sum_C P_theta(X, C)
Regressor:
P(Y|X) = P_theta(X, Y) / int P_theta(X, Y) dy

The Joint
P_theta(X, C) = P(X, C | theta) = P(X, C)

P(X_1:N) = P(X1) P(X2 | X1) P(X3 | X1, X2) ... P(X_N | X_1:N-1)
This takes Joint -> product of conditionals
Difficult since the conditioned on variables increase the number of terms we need to integrate over is exponentially increasing

Conditional independence solves this, but it is an assumption that is often not true in the real world

Graphical Models
Directed DGMs
Undirected UGMs

Directed Acyclic Graphs
The directed arrows take conditioned on variables to dependent variables, i.e. the parents of an x_i are the variables x_i is dependent on

Chain Pipe: X -> Z -> Y. Conditioned on Z, we have X and Y independent
Common Cause/Fork: X <- Z -> Y. Conditioned on Z, we have X and Y independent
Collider "Explain away": X -> Z <- Y. Conditioned on Z, we have X and Y dependent

1. Gender -> Field of Study -> Funding
2. Marriage rate <- Marriage age -> Divorce rate
3. Switch -> Light <- Electricity

Switch and Electricity are independent. But if Light is given, there is dependence between switch and electricity.

Inference: P(y|x) = P(x,y) / sum_t P(x, y)
Joint: P(X, Y, R), where R is latent variables (everything not in X or Y)

To get inference distribution
P(X, Y) = sum_R P(X, Y, R)
R could be massive, to make it tractable, we can try variabel elimination (exact, general)
Complexity depends on conditional independence of our variables
Dynamic Programming

sum_{a,b,c} P(a,b,c,d)
Want to decide which order to sum a, b, c, called V.E. ordering
try A,B,C
sum_c sum_b sum_a P(A)P(B|A)P(C|B)P(D|C)
sum_c sum_b P(C|B)P(D|C) sum_a P(A) P(B|A)
sum_c P(D|C) sum_b P(C|B) sum_a P(A) P(B|A)

Call these minor summations Tau(X) where X is whichever vars are left over, i.e. sum_a P(A) P(B|A) = Tau(B). Not probability distributions since unnormalized

n = number of variables
K = number of settings they have
The above sum takes nK^2 time to compute (n Matrix Vector multiplications of K vector with KxK matrix, so K^2 time each)

try C, B, A
sum_a P(A) sum_b P(B|A) sum_c P(C|B)P(D|C)
the last term is Tau(B,D) a KxK matrix
So we have 1 vector-matrix and 2 matrix-matrix, so longer time (2K^3 time)

NP Hard to get optimal ordering, but exists heuristics to get approximations, eliminate leafs first, fewer edges first, etc.

X is Evidence
Y is Inference Target
R is Remaining variables

Joint is P_theta (X, Y, R)
Inference Dist is P(X, Y) = sum_R P(X, Y, R)
Conditioning means pick the row in the matrix that we care about (i.e. conditioned on X=x)
Summation just sums up all the rows of this matrix, since we do not observe R variables (unlike X)

EBMs
Usually want nonnegative probs that sum up to 1, EBMs remove this constraint

P(...) = P(ME) P(D|ME) P(H|D) P(T|H, ME)
All the minor ones need to be prob dists as well

Want P(ME|T=1)
First need all joints  sum_D sum_H P(ME, D, H, T=1)
= sum_D P(ME) P(D|ME) sum_H P(H|D) P(T|H, ME)
= sum_D P(ME) P(D|ME) Tau(D, T, ME) <- not a distribution

Naive Bayes
P(X) = sum_Z P(X, Z) = sum_Z prod_i P(X_i | Z)
i.e. all pixels X_i are independent given by Z
Naive since all X_i are conditionally dependent once Z is given

Undirected Graphical Models (UGMs)
P(X...) proportional to Prod_c phi_c (X_c | Theta_c)
Joint proportional to product of potential parameterized factors

Can get rid of proportional statement by normalizing
= 1/Z(Theta) Prod_c phi_c (X_c | Theta_c)
Where Z(Theta) is a partition function that normalizes this
Z(Theta) = sum_x prod_c phi_c (X_c | Theta_c)
Difficult to compute

Clique is a subset of nodes s.t. every 2 nodes is connected by an edge
Maximal Clique, clique that cannot be extended with any other nodes

Hammersley Clifford Theorem
Any positive distribution P(x) > 0
that satisfies CI assumptions of UGM exists
IFF P(x) can be represented as a product of factors 1 per maximal clique, c in C

P(X | Theta) = 1/Z(Theta) Prod_{c in C} phi_c (X_c | Theta_c)

CI Assumptions of UGM are that
- 2 nodes are conditionally independent if there is no path between them that does not cross a blocked node, i.e. Path connectedness

Gibbs
P(X|Theta) = 1/Z(Theta) exp[ -sum_c E(X_c | Theta_c) ]

E(X_c | Theta_c) > 0 is the energy
phi_c(X_c | Theta_c) = e^{-E(X_c | Theta_c)}
P(X) = e^{-sum_c E(X_c)} / sum_x e^{-sum_c E(X_c)}

Representation
P(X) = P'(X) / Z, i.e. unnormalized P'(X) (EBM), and Z, a normalization factor
Problem is that we need to sum/integral in both this and in VE
Intractable in high dimensional spaces

Problem: Target Distribution P(X), function f(X), want to compute
E_{X ~ P} [f(x)] = int_{X~P} f(X) P(X) dX

f(x)?
Later we will learn theta, i.e. optimize f = L(x, theta) over p(x), which we do not have access to
We only have access to x ~ p(x)
min_theta E_{X~p} [f_{theta}(x)]

f = Identity, E_{x~p(x)} [x] = int xp(x) dx
f = 1, int p(x) dx = 1
p(x) propto p'(x): int p'(x) dx = Z

E_{x~p} f(x) = int f(x) p(x) dx
How to compute this tractibly/efficiently, the integral is rarely analytic (i.e. p(x) is not a nice distribution or discrete)
We can approximate this inference with Monte-Carlo (MCMC) or Variational Inference (VI)

MC
Reexpress complicated integral into a sampling method

Simple Monte Carlo Estimator
E_{x~p} [f(x)] approx 1/R sum_{r=1}^R f(x_r) = f_hat
where x_r ~ p(x), iid
Literally just the average of the function f applied on the samples taken from the p(x) distribution. Must be iid samples to be unbiased f_hat, i.e. E[f_hat - f] = 0
This only assumes that we can sample iid x_r ~ p(x).
Variance shrinks as well, proportional to 1/R, independent of dimension

Now our problem is how to sample x_r ~ p(x), iid?
Simple if a common dist, like gaussians, not great with generic distributions

P(x) = P'(x) / Z = e^-E(x) / Z
Assume P'(x) and E(x) is relatively to evaluate relative to the Z

Even if we have cheap P'(x) or P(x) (i.e. Z known)
Still difficult to sample

Want samples from volumes with high density p(x)
How to find regions w/ high p(x) w/o visiting every x?
Much much more difficult in higher dimensions

The higher density area provides more value to the expectation, i.e. want to find regions that contribute to E and ignore ones that don't, i.e. the ones that are dominant

Can be dominant if f(x) is larger, but we usually assume its smooth, so ignore f for now
p(x), the density, contributes more to the expectation when it is large

In lower dimensions, norms are small, in higher dimensions, samples are further away, but the samples dont come from very close to the origin

Volume is Weird.
The volume near us as dimension grows becomes an exponentially smaller fraction
Same thing with radial spaces
Curse of dimensionality

Lets consider a n-D Gaussian
As Distance away from peak p(x) (origin) increases, the density drops
But the volume dx increases exponentially
So in high dimensions, the volume at a point further away than you are is always larger than yours
So the mass is the largest at around where the dx and p(x) contribute equally to the Expectation, i.e. most of the mass is somewhat far away from the origin, and is where we want to sample from

Want to sample from typical set: the area in which the large mass lies
Typical set of the High dimensional gaussian is a thinner and thinner bubble centered around the center
For a general p(x), the typical set will still be a narrow sheet, but will likely not have a nice spherical shape
Want to sample x_i ~ p(x), iid. So basically we want to sample iid from this thin sheet

Lattice Quadriture
Partition X into a regular grid, i.e. lattice
x_i = grid

E_{x ~ p(x)} [f(x)] approx 1/R sum_{i=1}^R f(x_i)
This takes a lot of computation, and a lot of it is wasted since we hit a lot of points outside this thin typical set
How fine should this grid be? Characteristic Length, i.e. annoying to tune

MCMC is an adaptive quadriture
Markov Chain Monte Carlo

Monte Carlo Integration
Approximates E_{x~p} [f(x)] with 1/N sum_n f(x_n)
where x_n ~ p iid

There can be areas of higher likelihoods within the typical set, but the typical set doesn't include them since its a thin surface
Want to generate samples near the typical set

Lattice Quadriative
Difficult since finite bounding box is neccessary

Let's use another distribution q(x) = q'(x) / Z instead
Simpler distribution q', ie. Gaussian
Must be easy to sample and to compute density
Support of q must also be the support of p

Importance Sampling
Areas where q > p and others where q < p
Overrepresented and underrepresented areas, good idea to resample with importance weighting:
For sample x_r ~ q, importance weights w'_r = p'(x_r) / q'(x_r), and if we have access to normalized weights, we have: w_r = p(x_r) / q(x_r)
int f(x) p(x) dx = int f(x) p(x) q(x) / q(x) dx
= int f(x) w(x) q(x) dx
= E_{x ~ q} [f(x) w(x)]
So we only need to sample from q, which we know how to do already
This is approximately equal to
1/N sum f(x_r) w_r
where x_r ~ q.
This is our importance weighted estimator

Lets consider the unormalized ones
p = p' / Z_p, q = q' / Z_q
w'_r = p' / q'
w_r = (p' / Z_p) / (q' / Z_q)
int f(x) w(x) q(x) dx = Z_q/Z_p int f(x) w'(x) q(x) dx

Z_p / Z_q approx 1/R sum_r w'(x_r)

Issue: if p << q, then w -> 0, and if q << p, then w -> inf
Numerical issues, especially in high dimensions

Rejection Sampling
Consider cq', where c is a scalar multiple s.t. cq' > p over the entire support
This approximates a bounding box
1. Sample x ~ q, the proposal
2. Sample u ~ Uniform[0, cq'(x)]
3. if p'(x) < u, reject
else, accept
Therefore, x ~ p
Works only if p approx q, which becomes difficult in higher dimensions, namely since small differences in max heights in small dimensions grow exponentially as dimension increases, i.e. our c -> inf, and the ratio of area under cq' and p is 1/c, so very unlikely to accept

Metropolis idea
Local proposals based on the current sample
Let's say we start with sample x^0, can evaluate p'(x^0)
Proposal: x^{t+1} ~ q(x | x^t)
Correction: a = p'(x^{t+1}) / p'(x^t)

example
q = N(x | mean = x^{t})

If a < 1, then proposal is less likely
If a > 1, then proposal is better, so we go there

Accept bad samples sometimes, in order to not be stuck
accept x^{t+1} with probability a

Metropolis Hastings adds on the usage of other distributions, i.e. nonsymmetric distributions
So we modify our correction term
a = p'(x^{t+1}) q(x^t | x^{t+1}) / p'(x^t) q(x^{t+1} | x^t)
So this accounts for the lack of symmetry in the acceptance step

This sampling is no longer iid, we will fix this later with MC
Finding a proper MCMC proposal distribution to traverse this is difficult

Markov Chain generates a chain of points inside typical set of p
{x^0, x^1, x^2, ..., x^N} ~ p
Done by specifying "Markov Transitions" want to generate x^{t+1} ~ T(x^{t+1} | x^t)
But x^{t+1} is not independent of x^t

p(x) is invariant under T, ie. p(x) = int T(x|x') p(x') dx'
If x' ~ p and x ~ T(x|x'), then E_{x' ~ p} [T(x|x')] = p(x), i.e. x ~ p
Basically, once we get in there, we stay there

p(x) is Ergodic if p^(t) (x) -> p(x) for all p^0(x)
i.e. the distribution approaches p(x) no matter the starting distribution p^0(x)

If both these are true, then asymptotically (t -> inf), x ~ p iid

Can slide around this typical set using gradients of the likelihood function, and then go perpendicular to it, i.e. the vector field made by the normals, so we turn it into a problem from a postion, into a problem related to the velocity



## Lecture 8

Variational Inference

Recall that we care about the joint p(x) = p(x1, x2, ..., xn)
Exact Infernce with Variable Elimination, pretty expensive
Approximate Inference with:
- MCMC (sampling), things like hamiltonian with the gradients, or metropolis hastings
- Variational Methods

As t->inf, the MCMC model goes to p(x) (likely a very complicated distribution), but we do not have infinite time
Variational methods have no guarantee that we go to p(x), but we get different, non asymptotic guarantees

Our main goal is to approximate p(x) = 1/Z p'(x) = 1/Z e^-E(x)
All the complexity lies in the 1/Z integral

Variational approach: approximate p(x) with a distribution q_phi(x) in Q (the variational family), i.e. 1 parameterization of a distribution
Q might be Gaussians with different mu's, and phi specifies the parameter
We want phi s.t. p(x) and q_phi(x) are "close".

In the space of ALL possible distributions, our target joint distribution p(x) is a point P, and our variational family is a subset of this entire space Q. Then, we want to find the point in the variational family closest to the P, this gives us the parameterized q_phi(x)

If p is inside Q, then we could ideally get to p exactly. However, its more realistic to expect p to exist outside of Q. The more expressive our variational family is, the closer we can get to p, but also the harder it is to work with.

How to measure distance between p and q_phi(x)?
Naive: compute distance in parameter space, impossible to do unless p in Q (unlikely).
Good: Want to consider the overlapping mass of the 2 distributions, i.e. Kullback-Leibler KL Divergence
D_KL(q || p) = sum_x q(x) log q(x)/p(x) = E_{x ~ q} log q(x)/p(x)

q(x)/p(x) is not symmetric
D_KL(p || q) = sum_x p(x) log p(x)/q(x) = E_{x ~ p} log p(x)/q(x)

D_KL >= 0 always
D_KL(q||p) = 0 IFF p = q
D_KL(q||p) != D_KL(p||q), which is different from distances

For both log q/p and log p/q
If p ~= q, then both are small (since log 1 = 0)
If p >> q, then log q/p goes negative, and log p/q goes positive
If q >> p, then log q/p goes positive, and log p/q goes negative

Whichever one we choose, we need to optimize it to be minimal

For min_phi D_KL(q_phi || p), doesn't care if p >> q, since negative is good, but REALLY doesn't like q >> p, since that goes positive. Doesn't care if p mass isn't represented, only cares about if q mass is overrepresented.

For min_phi D_KL(p || q_phi), now, p >> q matters a lot. Now, the overrepresentation of q mass doesn't matter. Only care that p mass is not too much bigger than q mass.

We call D_KL(q_phi || p) the "Reverse KL", or "Information Projection"
We call D_KL(p || q_phi) the "Forward KL", or "Moment Projection"

Consider a 2 mode 2D Gaussian distribution
The Reverse KL will lock onto one of them and basically only sample from that mode
The Forward KL will try to cover the entire mass by sitting in the center of the 2 modes and with a larger variance
Called the moment since mean of q is mean of p and same with variance

Want to use D_KL(q||p) since we can sample from q. If we could sample from p already, we would be done

Want argmin_phi D_KL(q||p) = sum_x q(x) log q(x)/p(x), the Reverse/Information KL
We choose Q so E_{x ~ q} is tractible (either analytic or can sample x ~ q and MC it)

p(x) as the denominator is still an issue. But we assume that we can write
p(x) = 1/Z p'(x)
such that Z is the difficult integral and p'(x) is easy to compute, so we have

= sum_x q(x) [log q(x) - log 1/Z p'(x)]
= sum_x q(x) [log q(x) - log p'(x) + log Z]
Recall that Z = int p'(x) dx, so constant wrt x
= sum_x q(x) log q(x)/p'(x) + sum_x q(x) log Z
= sum_x q(x) log q(x)/p'(x) + log Z
= D_KL(q || p') + log Z

Since D_KL are all >= 0, we have
D_KL(q || p') = D_KL(q || p) - log Z >= - log Z

Define J(q) = D_KL(q || p') as the upper bound on nll, so we want to minimize it.
Same thing as defining L(q) = -J(q) <= log Z, which we call the Expectation Lower BOund (ELBO)
So we've turned inference into an optimization problem, which we will soon solve with gradients on the ELBO

Basically as we push down J(q), - log(Z) stays constant so D_KL(q||p) must get smaller as well.
Better than sampling since if D_KL(q||p) goes to 0 we know we are done. But we can only compute D_KL(q || p') which upper bounds it







