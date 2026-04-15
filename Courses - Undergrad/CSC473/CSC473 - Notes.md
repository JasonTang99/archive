---
course: "CSC473"
title: "CSC473 - Notes"
tags: [undergrad, notes]
---


## Lecture 2

Solve Min Cut: n runs of Edmonds Karp each is O(nm^2) = O(n^5) => O(n^6)
Fastest known Max Flow runs each in O(n^2.5)
Simple randomized algo runs each in O(n^2log^2n)

Contraction Algo
While G > 2 supernodes:
pick e uniformly random
contract e, remove self loops
return cut (S, V\S) corresponding to the 2 supernodes

MC Algo: Bound on worst case time, product correct output with probability >= 2/3
Las Vegs Algo: Bound on expected value of running time, but output is always correct

Theorem: Let (S, V\S) be a min cut for G, then Contraction(G) outputs (S, V\S) with probability >= 1/(|V| C 2)
Run T times, take the min of T cuts.
P(Success) = 1-P(Fail) >= 1-(1 - 1/(nC2))^T
Property, 1-x <= e^-x for any x
>=1 - e^(-T / nC2) >= 2/3
So
T >= nC2 * ln(2/3)
i.e. we need to run T = O(n^2) times, each which takes n^2 times, so O(n^4) total time

Need all the edges to be never in the min cut
Probability that e1 is not in the min cut = 1 - P(e in E(S, V/S))
= 1 - |E(S, V\S)| / |E|
Note: min cut upper bounded by minimum degree of all nodes
Note: 2|E| = sum deg(v) >= nk for v in V (undirected graph)
therefore,
k/|E| <= 2/n

Claim: a cut in the contracted graph is a cut in G
Probability that P(A_i | A_1, ..., A_i-1), the probability that we do not fuck up on A_i edge selection given no failures so far
= 1 - P(not A_i | A_1, ..., A_i-1)
= 1 - k / |E_i-1| (the number of edges after i-1 contracts)
Note: k <= min degree of any supernode
Note: 2|E_i-1| >= k * supernodes = n - i + 1
>= 1-2/(n-i+1) = (n-i-1)/(n-i+1)

P(All success) = P(A_1) P(A_2|A_1) ... Chain Rule
= (n-2)/n * (n-3)/(n-1) * ... * 2/4 * 1/3 = 2/n(n-1) = 1/ nC2


Karger Stein
Notice that early on, hard to fail
want to show:
P(A_1, ..., A_i) >= (n-i)(n-i-1)/n(n-1) >= 1/2
Want n-i-1 >= n/sqrt(2)
i.e. i <= n - n/sqrt(2) - 1
So
>= (n/sqrt(2) * n/sqrt(2)) / n^2 = 1/2

Make contractions until n/sqrt(2) nodes remain
Then make the early contractions few times, and repeat the later contractions more
Theorem: runs in O(n^2 log n) and outputs min cut of G w/ probability >= 1/O(logn)
Repeat theta(log n) times

T(n) running time
T(n) = 2T(n/sqrt(2)) + O(n^2)
About 2 logn levels in recursion tree
O(n^2 logn)



## Lecture 3 - ??

Call a node successful if a min cut makes it through its subtree to it
P(node successful | ancestors successful) >= 1/2
P(d) = prob of a path of successful nodes from root to node at depth d
P(0) = 1/2 = prob root successful
P(d) = 1/2 * (1 - (1-P(d-1))^2)
This represents the root success * 1 minus prob of all 2 children failing
P(d) = 1/2 ( 1 - (1 - 2P(d-1) + P(d-1)^2))
= P(d-1) - 1/2 P(d-1)^2
P(0) = 1/2
Guess: P(d) = 1/d+2
Holds for P(0), wts recursion works
Observation: f(p) = p - 1/2 p^2 is increasing on the range p in [0, 1]
Assume inductive P(d-1) >= 1/d+1
P(d) >= 1/d+1 - 1/2 1/(d+1)^2 >= 1/d+2

Closest Pair of Points (Example of Las Vegas Algorithm)
Set of points (p1, p2) in R2, assume p1, p2 in {0, ..., N} for very large N
Output distinct points p, q in P that ar closest together, using euclidean distance, L2
Brute Force: O(n^2), from nC2 pairs of points in P
Divide and Conquer: O(nlogn), the delta distance thing
Rabin's Algorithm: Always right, but will work in expected O(n) time
Randomly order P as p1, ..., pn
cp = {p1, p2}
delta = dist(p1, p2)
from i=3 to n
if exists q in P_i-1 = {p1, ..., p^i-1}	s.t. dist(p^i, q) < delta
- cp = {p^i, q}
- delta = dist(p^i, q)
Will need order i time to update the data structures were using
Use randomness to argue that we do not require a new pair very often



## Lecture 5

Worst case O(n^2), expected O(n)
Inner loop takes O(i) w/ naive sturcture
Will use data structure to reduce:
store a set Q of points, Q = P_i = {p1, p2, ..., pi}
delta(Q) = min_p,q in Q, p != q { dist(p,q) }
Insert-Fast(p), inserts p into Q assuming delta(Q) doesnt change, O(1)
Insert-Slow(p), inserts p into Q even if min(dist(p,q), q in Q) < delta(Q), this one is time O(|Q|)
Check-Closest(p), checks if min(dist(p,q)) < delta, and if so returns closest point q in Q to P, otherwise NULL O(1)

Random order P in O(n)
cp = {p1, p2}
delta = dist(p1, p2)
init data structure w/ {p1, p2}
for i = 3 to n
q = Check closest(pi)
if q == NIL
- Insert Fast(pi)
else
- cp = {pi, q}
- delta = dist(pi, q)
- insert slow(pi) O(i)

worst case n^2 if the random order is in decreasing distance
DS: draw grid w/ side length delta(Q)/2
No 2 points in Q land in same square, hash grid squares
Max distance between 2 in the same are delta(Q) / sqrt(2) < delta(Q), which is what we care about
then hash all the squares w/ a point into a hash table
to get lower left point, divide the point coords by side length of square, then floor
How to check closest(p)? Need to check a circle of radius delta around p, i.e. a constant number of squares (25 for |Q|/2)
Return if closer, otherwise NIL
Insert Fast is insert into hash table
Insert Slow rebuilds the structure w/ new delta(Q)/2

Let Z_i = 1 if delta(Pi) < delta(P_i-1) else 0
E[Z_i] = P(Z_i = 1) = P(delta(P_i) < delta(P_i-1))
{p_j, p_k}, closest pair of points in P_i, crucial obs. pj or pk need to be last among Pi (otherwise wouldve been calculated before) to require slow insert
P(Z_i = 1) <= P(pj or pk last in Pi) = 2/i

Running time claim: T = O(sum_i=3^n (1 + iZ_i))
E[sum(1+iZi) = n-3 + sum E(iZi) = n-3 + sum i 2/i = O(n)



## Lecture 6

Data structure problems
NNS maintains a set P of n points
Insert(P, x): insert x into P
NN(P, q): output closest point x to q in P
Sort of generalizes a dictionary
Different variants depending on distance measures

Analogies
Solve Toronto:Ontario, then Edmonton:_?
Word2Vec: Edmonton + Ontario - Toronto = Alberta hopefully
Distances: euclidean (L2), manhattan (L1), p-norm (LP)
String Distances: Hamming (equal or not indicator), Edit distance (DP problem)

d is the degree of the vectors, think of d as theta(logn) or theta(log^2n)
Want Insert and NN to be fast

P is a list:
O(1), O(nd)

P is a hash table with key x:
O(d) has to hash each of the d dimensions
O(2^d) since we might need to check all possible {0,1}^d distances
Think of n as bigger than d but potentially larger than 2^d

At least one operation takes time omega(n) or omega(2^d)
Can we have a data structure that lets us do each step in O(n) and in O(poly(d))
Likely to be impossible, curse of dimensionality


## Lecture 7

Approximate Nearest Neighbor Search
set of points P and query q, outputs x in P s.t.
dist(x,q) <= c min{dist(y, q) for y in P}
where c > 1 known to the data structure

NearNeighbour(P, q) is a function fulfilling:
1. if there exists point x in P s.t. dist(p, x) <= r, then NearNeighbour outputs some y in P such that dist(p, y) <= Cr
2. If every x in P satisfies dist(q,x) > Cr, outputs FAIL, i.e. if theres nothing in range Cr
C and r are params known to this func

A form of a promise problem. 1 and 2 do not exhaust all possibilities and we require certain promises in order for it to work

Assume for given r, we can implement a DS that inserts and nearNeighbor in time T(n), where property 1 has at least 2/3 probability, and property 2 with probability 1
How can we Insert and ApxNN in time O(T(n) log d) so that ApxNN achieves approximatoin factor 2C and success probabilty 2/3

Build the NearNeighbour data structure for every r in {0, 1, 2, 4, 8, ..., d}
i.e. 2^ceil{log_2 d}
Size is O(log d)
Insert(x): inserts into each of these log d
ApxNN(q): Iterate up thourgh the r data structures in ascending order and output the first
If the min dist falls between 2 of the rs, what is returned is at most 2C the minimal dist

If we instead used a grid for this like we used in 2d, there are exponentially many cells to check

Random Buckets
Randomly divide {0,1}^d into buckets s.t.
1. dist(x,y) <= r implies x,y fall into the same bucket w/ probability >= p1
2. dist(x,y) >= Cr implies x,y fall into the same bucket w/ probability <= p2
s.t. p1 > p2
i.e. far points are less likely to fall into the same bucket

NN(P, q) now checks the bucket with q in it, and repeats the whole thing couple times

LSH family for Hamming distance
for any i in [d], g_i: {0,1}^d -> {0,1} defined by g_i(x) = x_i
Pick i uniformly random from [d], then
P_i(g_i(x) = g_i(y)) = 1 - P(g_i(x) != g_i(y))
= 1 - P(x_i != y_i)
= 1 - |{i: x_i != y_i}|/d = 1 - dist(x,y)/d



## Lecture 8

The bigger the p1 is compared to p2, the better off we are

dist(x,y) <= r implies P(g_i(x) = g_i(y)) >= 1 - r/d = p1
dist(x,y) >= Cr implies P(g_i(x) = g_i(y)) <= 1 - Cr/d = p2

Want to make p2 as small as possible
For I = (i1, ..., ik) a sequence of indices picked uniformly and independently randomly from [d], g_I(x) = (x_i1, x_i2, ..., x_ik)

e.g.
x = 11001110
I = (1,4,4,2)
g_I(x) = (1, 0, 0, 1)

g_I divides {0,1}^d into <= 2^k buckets
P(g_I(x) = g_I(y)) = P(x_i1 = y_i1, ..., x_ik = y_ik)
= P(x_i1 = y_i1) ... P(x_ik = y_ik)
= (1 - dist(x,y)/d)^k

dist(x,y) <= r implies P(g_I(x) = g_I(y)) >= p_1^k = (1 - r/d)^k
dist(x,y) >= cr implies P(g_I(x) = g_I(y)) <= p_2^k = (1 - cr/d)^k

This makes both p1 smaller (bad) and p2 bigger (good) so tradeoff

Data Structure
L and k are parameters we will choose later
L hash tables, T_1, ..., T_L with m >= n slots each. Resolves collisions with chaining
L random, independent, quick to compute hash funcs, h_1, ..., h_L: {0,1}^k -> [m], sampled from a universal family
For all i, and u,v in {0,1}^k has a collision probability of <= 1/m <= 1/n

L locality sensitive hash functions g_I_1, ..., g_I_L : {0,1}^d -> {0,1}^k
There are functions that are more likely to bucket closer points together, similar to the previous g_I(x) thing

2 level hashing
Each x in P is stored in T_l[h_l(g_I_l(x))], where l in 1, ..., L
g_I_l(x) hashes the locality sensitive function into {0,1}^k
h_l() hashes the {0,1}^k into [m], giving it a slot in T_l

So each T_l is a hash table that stores x's
Insert(x):
for l in 1...L
add x to T_l[h_l(g_I_l(x))]

So g_I_l divides {0,1}^d into <= 2^k buckets
which are then hashed by h_l

NN(P, q)
num_checked=0
for l = 1 to L
i = h_l(g_I_l(q))
x = head(T_l[i])
while x
- if dist(q, x) <= Cr: return x
- num_checked += 1
- if num_checked == 12L + 1: return FAIL
- else: set x to next element of T_l[i]
return FAIL

Start going through the hashes, look at where q is in the hash, keep going until we find a neighbor closer than Cr
num_checked is the number of far points encountered. After encountering 12L (arbitrary but easy to prove) far points, quit.

Note that the running time is O(dL) time

Analysis
Assume exists x* in P s.t. dist(q, x*) <= r. Need to output x in P s.t. dist(q, x) <= Cr with probability >= 2/3
Far points F = {x in P: dist(q, x) > Cr}
Want to make sure we don't output a point in set F, i.e. want to make sure we encounter some point in the 12L + 1 we encounter in the algo is not > Cr


## Lecture 9 - ?

Take q, hash it with h_l(g_I_l(q)) and look in the corresponding hash table entryin T_l
Satisfies (2): never outputs anything > Cr away from q
2. Some point x in P\F hashes to the same bucket as q in at least 1 T_l
Additionally, Want to encounter x before timeout at 12L + 1
1. <= 12L collisions between q and pts in F
-> Hash collisions with multiplicity (if a point collides in 2 different tables counted twice)

Strengthen 2. x* hashes to the same bucket as q
Cause worse case x* is the only one within Cr of q


Choose k s.t. p_2^k = (1-Cr/d)^k <= 1/n (from before)
i.e. k = log(n)/log(1/p2)
Indicator Z_{x,l} = 1 if h_l(g_I_l(x)) == h_l(g_I_l(q)) else 0
E [# collisions with q and points in F] = sum_{l=1}^L sum_{x in F} E[Z_{x,l}]
= sum_l sum_{x in F} P(Z_{x,l} = 1)

We know that
P(Z_{x,l}) = P(g_I_l(x) = g_I_l(q)) + P(h_l(g_I_l(x)) = h_l(g_I_l(q)) and g_I_l(x) != g_I_l(q))

first term is <= 1/n
h_l is a universal family such that collison of different elements is <= 1/m <= 1/n

So P(Z_{x, l}) <= 2/n
E[# far collisions] <= L |F| 2/n <= 2L
i.e. expected 2L collisions, we allow 12L to give some room

Markov Inequality: for any real RV Z>=0, P(Z >= t) <= E[Z]/t
EZ <= 2L implies P(Z >= 12L) <= 1/6
i.e. Condition 1 holds with probability >= 5/6

Probability x* collides w/ q in T_l >= P(g_I_l(x*) = g_I_l(q))
we dont use h_l hash cos it tries its hardest to make sure not same bucket if the g_I_l's are different
>= p_1^k = (1 - r/d)^k >> p_2^k = 1/n
P(x* ever collides with q) >= P(exists l such that g_I_l(x*) = g_I_l(q))
= 1 - P(for all l, g_I_l(x*) != g_I_l(q))
>= 1 - (1-p_1^k)^l
By the inequality 1-x <= e^-x
>= 1 - e^{-p_1^k L}
where p_1^k = p_1^{log(n)/log(1/p2)} = e^{-log(1/p1) - log(n)/log(1/p2)} = (1/n)^rho
where rho = log(1/p1)/log(1/p2)
set L = 2n^rho
>= 1 - 1/e^2
P(success) >= 1 - 1/6 - 1/e^2 >= 2/3
Running time is O(L = n^rho)


## Lecture 10 - ?

Streaming Algos and sampling
Process large amounts of data coming very fast
Want to go though big dataset in one pass and no random access reads, and low ram cost

Updates recieved online: sigma = (i1, i2, ..., im) where i_t in [n]
Algo must process i_t before i_t+1
Must maintain memory << n, m (think of them as large numbers, usually O(log(mn)^c))
each update should be fast

Frequency vector representation
Useful to represent the input as f in Z^n >=0 defined by f_i = |{t: i_t = i}|
i.e. number of times each input shows up in the stream
f = (f1, ..., fn)
Not explicitly given f and we don't have the space to solve it. But it provides all answers to our problems

Distinct count problem: number of distinct numbers that appear in the stream
F_0 = sum_{i=1}^n f_i^0 = |{i in [n]: f_i > 0}|
(1 +- eps)-approximation of F_0 in O(log(mn)/eps^2) space

Length of stream
F_1 = sum_{i=1}^n f_i = m
(1 +- eps)-approx in O(log(log(m))/eps^2) bits
which is far smaller than the amount of space to store m, given that eps isnt too small

F_k = sum_{i=1}^n f_i^k
k-th frequency moment, shows how concentrated the points are
Large => concentrated, small => spread out
(1 +- eps)-approx in O(log(mn)/eps^2) space if k <= 2 (doesnt need to be int)
Otherwise we need polynomial space

Back to distinct count
Suppose some oracle tells us a F_0~ such that F_0 <= F_0~ <= 2F_0
How to we use F_0~ to compute hatF_0 in the streaming model s.t.
(1-eps)F_0 <= hatF_0 <= (1+eps)F_0
with probability 1-delta, where eps, delta > 0

Idea: sample subset S of [n] and maintain information for S. i.e. how much of S appears in the stream sigma approximately how much of [n] appears in sigma

Distinct simple algorithm, takes in sigma, k and F_0~
think of k as roughly 1/eps^2

S = emptyset
d = ceil(log_2 (F_0~/k))
L = ceil(log_2 (n))
Pick universal hash function h: [n] -> {0,1}^L
Assume for all i in [n], h(i) is independently and uniformly distributed in {0,1}^L
Ignoring the space required to store h

for t=1 to m
if h(i_t) in 0^d {0,1}^{L-d} and i_t not in S
- S = S union {i_t}
return hatF_0 = 2^d |S|

The space requirement will be later relaxed

D = {i in [n]: exists t s.t. i_t = i} = {i: f_i > 0}
S = {i in D: h(i) starts with d zeros}

Main idea is the zero checking for hash picks each i in [n] with probability
2^L(1/2)^d/2^L = 2^{-d} approximately = k / F_0~

sigma = (1,4,1,3,4,4)
n = 4
d = 1
h(1, 2, 3, 4) = {000, 100, 111, 010}
S = {1, 4}

Note that
d = ceil{log(F_0~/k)}
2F_0~/k >= 2^d >= F_0~/k (since 2^d is the first power of 2 that is bigger that F_0~/k)

k/4F_0 <= k/2F_0~ <= 2^-d <= k/F_0~ <= k/F_0
k/4 <= 2^d F_0 <= k

E[ |S| ] = E[ {i in sigma_distinct: h(i) in 0^d {0,1}^{L-d}} ]

X_i = 1 if h(i) in 0^d{0,1}^{L-d} otherwise 0
|S| = sum_{i in sigma_distinct} X_i
E[|S|] = sum_{i in sigma_distinct} E[X_i] = sum_{i in sigma_distinct} P(X_i = 1)
= F_0 * 2^{-d} <= k
i.e. the size of set S is expected to be lower than k

implies P(|S| <= 4k) > 3/4, by markov inequality
k scales how much space we expect to keep

Accuracy
Another result of the above is:
E[2^d|S|] = F_0
where 2^d|S| = F_0~

var(|S|) = Var( sum_{i in D} X_i ) = sum_{i in D} Var(X_i), since iid
Var(X_i) = E[X_i^2] - E[X_i]^2
= 2^{-d} - 2^{-2d} = 2^{-d} (1 - 2^{-d})
<= E[X_i] = 2^{-d}

i.e.
Var(|S|) <= F_0 2^{-d}

P(|hatF_0 - F_0| >= epsF_0) multiply by 2^-d
= P(||S| - E|S|| >= eps E|S|) <= Var(|S|) / {eps^2 E(|S|)^2} <= 1/{eps^2 E[|S|]}
Want this to be <= 1/4, i.e. want eps^2 E[|S|]^2 is large


Lecture Sampling 3
k/4 <= 2^d F_0 = E|S| <= k
P(|hatF_0 - F_0| > eps F_0) <= 1/(eps^2 E|S|) <= 1/(eps^2 k/4) = 4/(eps^2 k) <= 1/4
As long as k >= 16/eps^2

How much space to store hash function h, that gives a uniform distribution over 2^L
Don't actually need all of them to be mutually independent, only need pairwise independence
Only used when we said Var(sum_i X_i) = sum_i(Var X_i), which only requires pairwise
so the hash table can be stored in log n bits

Lemma: Let S be sampled from a set D by including each i in D into S independently (or pairwise) with prob p. If E|S| = p|D| >= 1/eps^2 delta, then |S| is an 1+-eps approximation for E|S| with error delta

needed the oracle to choose d s.t. k/4 <= E|S| = 2^-d F_0 <= k
upper bound is for space bound, lower bonud is for accuracy bound

To remove this, need to adaptively find the right d as we run the algo
d=0 sample everything, when memory is too much we sample less and less by increasing d

Adaptive sampling
Distinct(sigma, k)
S = emptyset
d = 0
L = ceil{log_2 n}
Pick hash function h: [n] -> {0,1}^L
for t in {1, ..., m}
if h(i_t) in 0^d {0,1}^{L-d} and i_t not in S
- S union {i_t}
while |S| > k (too big)
- d = d+1
- T = {i in S: h(i) in 0^d {0,1}^{L-d}}
- S = T
return hatF_0 = 2^d |S|

Not optimized but
Let 0<=eps<=1/3, and k >= 16/eps^2. Then, with probability >= 1/2, the estimate hatF_0 output by Distinct(sigma, k) is 1+-eps approximation


Lecture Sampling 4
D is the set of distinct elements
S_l = {i in D: h(i) in 0^l {0,1}^{L-l}}
such that S_l+1 subset S_l
i.e. S_L+1 = emptyset

hatF_0 = 2^d |S|
d = min {l: |S_l| <= k}

Analysis:
a = floor{log_2( (1-eps)F_0 / k)} such that (1-eps)F_0/k >= 2^a >= (1-eps)F_0/2k
b = ceil{log_2( (1+eps)F_0 / k)} such that 2(1+eps)F_0/k >= 2^b >= (1+eps)F_0/k

implies
(1-eps)2^{-a} F_0 >= k, i.e.
(1-eps) E|S_a| >= k

(1+eps)2^{-b} F_0 <= k i.e.
(1+eps) E|S_b| <= k

Gives bounds around
a < d <= b
in expectation
Exercise: For any eps b <= a+2, i.e. d = b-1 or d = b

WTS w/ probability >= 1/2
(1-eps)F_0 < 2^a|S_a| < (1+eps)F_0
so that |S_a| > (1-eps) 2^{-a} F_0 >= k from above. So a < d

(1-eps)F_0 <= 2^b|S_b| <= (1+eps)F_0
So that |S_b| <= (1+eps) 2^{-b}F_0 <= k from above. So d <= b

(1-eps)F_0 <= 2^{b-1}|S_{b-1}| <= (1+eps)F_0
Just so that both outputs are correct

want all the above to be successful w/ 5/6, so total prob of none failing is 1/2
Lemma gives us that we need bounded by 1/eps^2 delta. i.e. 6/eps^2 is the expected value of |S_b|, coz S_b is the smallest set

By choice of b, we know that
2^{-b} >= 2/k(1+eps)
Need k/2(1+eps) >= 6/eps^2
For small enough eps (<= 1/3), need k >> 1/eps^2


Markov Chains
Random walk, start at random one, uniform randomly choose on outgoing edge to go
Its a way to traverse a graph

BFS DFS both use O(n+m) time and O(n) space

Markov Chain is just random walk but with weighted edges
Transition matrix P. Is a stochastic matrix since all rows sum up to 1.
Initial distribution for X_0 represented as p

Markov Property: Future not dependent on past, given the present
P(X_t = y | X_{t-1} = x, ..., X_0 = x_0) = P(X_t = y | X_{t-1} = x) = P_{x,y}


P(X_1 = y) = sum_{x in Omega} P(X_0 = x) * P(X_1 = y | X_0 = x) = (pP)_y (at row y)

P(X_t = y) = (pP^t)_y

Over time, X_t depends less and less on X_0

Irreducible if for all states x, y in Omega, there exists t s.t.
P(X_t = y | X_0 = x) = P^t_{x,y} > 0
i.e. some way to end up at y from x after enough steps
i.e. Strongly connected

Aperiodic if for all states x in Omega, we have
gcd{t >= 1: P(X_t = x | X_0 = x) = P^t_{x,x} > 0} = 1

If irreducible and aperiodic, then exists t_0 s.t. for all t >= t_0, for any x,y in Omega
(P^t)_x,y > 0

Stationary Distribution
Dist pi is stationary if piP = pi

time reversible if there is distribution pi s.t. forall x,y in Omega, pi_x P_{x,y} = pi_y P_{y,x}
i.e. P(X_0 = x, X_1 = y) = P(X_0 = y | X_1 = x)

If this ^ is the case, then pi is stationary

For any irreducible and aperiodic MC, there exists unique stationary distribution pi. Moreover, for all x,y in Omega, P^t_{x,y} -> pi_y >0 as t -> infty
i.e.
P(X_t = y | X_0 = x) -> pi_y


Total Variation Distance
For 2 rv's taking values in Omega (assume finite for simplicity)
d_{tv} (X,Y) = max_{S subseteq Omega} |P(X in S) - P(Y in S)|
i.e. max difference in probabilities assigned to any event by distributions X and Y
If this distance is small, then X and Y are fairly similar

d_tv(X,Y) = 1/2 sum_{omega in Omega} | P(X = omega) - P(Y = omega) |


Restate fundamental theorem,
For any random X_0 and Y ~ pi, d_tv(X_t, Y) -> 0 as t -> infty

This is approximate sampling, i.e. to sample from y by sampling X_t for large t by running MC


Coupling
Given 2 RV's X and Y. A coupling is a RV Z = (Z_1, Z_2) where Z_1 has the same distribution as X, and Z_2 has the same distribution as Y
Usually just write (X,Y) instead of Z and say "X and Y are coupled"

E.g.
(1-q)(1-p) (1-p)q
p(1-q)	   pq

1-p	   0
p-q	   q
This maximizes X = Y

Couplings bound TV distance
2 RV's X and Y have d_tv(X,Y) <= alpha iff there exists a coupling (X,Y) s.t. P(X != Y) <= alpha
We will be mainly using <= direction


Proof of Fundamental Theorem of Markov Chains
Show the chain has a stationary distribution pi (time reversible so exists pi s.t. pi_x P_x,y = pi_y P_y,x, i.e. pi is stationary)
Start X_0 arbitrarily and start another Y_0 ~ pi, so Y_t is always pi distributed
Couple Xt Yt so once Xt = Yt, then Xs = Ys for all s >= t. Argue that P(Xt neq Yt) -> 0 as t -> infty


## Lecture 19

Graph Coloring of G = (V, E)
c: V -> [k] is a coloring of G if (u,v) in E => c(u) != c(v)

Theorem
Let Delta be the max degree of G, then there exists a coloring of G with k <= Delta + 1 colors

Inputs: G, k
G = (V, E) with max degree Delta
Omega = {c coloring of G with k colors}
k >= Delta + 1 (So that Omega not equal empty)
Sample a random coloring approximately uniformly from Omega
Approximately uniformly means d_tv (C, Uniform) <= epsilon

Can do this efficiently for k > 4Delta
Make a Markov Chain C_0, ..., C_t, ...
Pick U in V and I subset [k] iid from uniform
Change C_t(U) to I if it gives a valid coloring, otherwise C_t = C_t-1
Is this irreducible and aperiodic?
Is this MC aperiodic?
Yes can be replaced in order to the desired colors? Unless uncolored is counted. So aperiodic if initially colored.
Color can always transfer to itself.

When is this MC not irreducible with k = Delta + 1 (consider Delta = 2 and k = 3)
Triangle with 1,2,3 (Delta = 2), and cannot change anything so 2,1,3 is not possible (neither is any other possible coloring)

Exercise, if k >= Delta + 2, then the MC is irreducible.

Theorem
Let D be a uniform random coloring in Omega
For k >= 4Delta + 1, and t >= 13 n ln(n/eps), d_tv (C_t, D) <= eps

Uniform distribution is stationary since MC is time reversible
Proof Sketch
Pick D_0 uniform in Omega, independent of C_0
Coupling C_t, D_t:
Pick U in V and I in [k] iid uniformly
Change C_t(U) to I if its valid
Change D_t(U) to I if its valid

Distance is Z_t = |{u in V: C_t(i) neq D_t(u)}|
Main claim
E[Z_t | Z_{t-1}] <= Z_{t-1} (1 - 1/13n)

E[Z_t] = E[E[Z_t | Z_t-1]] <= (1-1/13n) E[Z_t-1]
E[Z_t] <= (1-1/13n)^t E[Z_0] < = n exp{-t/13n}
If t >= 13n log(n/eps), E[Z_t] <= eps
By Markov
P(Z_t >= 1) <= eps IFF P(C_t neq D_t) <= eps
IFF d_tv(C_t, D_t) <= eps



## Lecture 20

Linear Programming
min x1 + x2 + x3 s.t.
x1 + x2 >= 1
x2 + x3 >= 1
x1 + x3 >= 1
x1, x2, x3 >= 0

Always an optimization problem
Standard Form
min c1x1 + c2x2 + ... + cnxn
s.t.
a_11 x1 + a_12 x2 + ... >= b1
...
a_m1 x1 + a_m2 x2 + ... >= bm
x_i >= 0 for all i

Same as
min c^T x s.t.
Ax >= b
x >= 0

all other forms can be turned into this. Maximization problems are
max c^T x, s.t.
Ax <= b (Sometimes also Ax = b)
x >= 0

To find point in feasible region, i.e. in P = {x in Rn, Ax <= b, x >= 0}
that goes as far as possible in the direction of c.

Each restriction can be represented as a half space in geometric space
In 2d, its bounded by a line. In 3d, a plane. In general a hyperplane.

Polyhedron: is an intersection of finitely many halfspaces
Polytope: a bounded intersection of finitely many halfspaces

Unbounded if exists x in P s.t. exists v in Rn s.t. for all t >= 0, x + tv in P


## Lecture 21

Vertex of a polytope P = {x in Rn: Ax <= b} is a point in P we can get by setting n linearly independent constraints to equality.

Theorem
any polytop P with vertices v_[N], any x in P can be written as
x = lambda_1 v_1 + ... + lambda_N v_N
Where all lambda >= 0 and sum to 1.
In other words, all x in P are a weighted combination of vertices

Duality
max c^T x s.t. Ax <= b, x >= 0
Prove lower bound by giving feasible example
Prove upper bound by taking weighted combination of the constraints
specifically, m weights y >= 0
such that A^Ty >= c
For any feasible x, c^Tx <= y^T b

This is the dual linear program.
min b^T y s.t. A^Ty >= c, y >= 0
Usually max is called primal, and this is called dual, but usually its the more important one thats called primal

Theorem
If both LPs are feasible, then their values are equal (strong)
For any feasible x for PLP and feasible y for DLP,
c^Tx <= b^Ty (weak)

n variables x_i in primal, m variables y_i in dual


Weak duality proof
For any feasible x for PLP and feasible y for DLP,
c^Tx <= b^Ty (weak)

c^Tx, we know x >= 0 and A^T y >= c, same as y^T A >= c^T
Also Ax <= b, and y >= 0
so
c^Tx <= y^TAx <= y^Tb = b^T y



## Lecture 22

Best upper bound on the dual is the solution to the primal

Farkas' Lemma
For mxn matrix A and mx1 vector b, exactly 1 of the following statements is true.
1. Exists x in Rn, x >= 0, s.t. Ax = b.
2. Exists y in Rm, s.t. A^Ty >= 0, b^Ty < 0

Let C = {b in Rm: Ax = b and x >= 0}
Space of nonnegative weighted combinations of columns of A.
A shape called a cone, unbounded.

1. says b is in C, the cone.
2. exists H = {z in Rm: y^Tz >= 0}, a halfspace that contains all columns of A, but b is not in the halfspace H. In other words, b is not in C


Can modify Farkas' to be
1. Exists x in Rn, x >= 0, s.t. Ax <= b.
2. Exists y in Rm, y >= 0, s.t. A^Ty >= 0, b^Ty < 0

Strong Duality Proof
H_t^+ = {x in Rn: c^Tx >= t}
P = {x in Rn: Ax <= b, x >= 0}
P is feasible region, H_t^+ is all x with objective function >= t

The value of PLP is >= t iff P intersect H_t^+ != empty
Value of PLP < t implies P intersect H_t^+ = empty. I.e.
does not exist x >= 0, where -c^Tx <= -t
Then by Farkas and the fact that P != empty, we get
exists y >= 0, s.t. A^Ty >= c, b^Ty < t, i.e.
value of dual < t.

I.e. value of PLP < t => value of dual < t
IFF value of dual <= value of primal

Combine with weak duality, therefore
value of dual = value of primal


Matchings: Max Cardinality and Min Cost
Graph Matching
G = (V, E) is a subset M of E s.t. no 2 edges of M share an endpoint
Maximum cardinality matching: given G, find a matching M of maximal size
Perfect matching is size |V|/2, i.e. all vertices are matched
Solvable in poly time

Bipartite Graphs
G = (V, E) where we can partition V into A and B, s.t. all edges E with one endpoint in A and another in B

Can tell if G is bipartite in O(n+m) time
Can compute A, B in O(n+m) time as well

Bipartite IFF no odd cycle

Greedy does not work, how to get a polynomial time algo to find max matching?
We can use max flow to do it in poly time, ford fulkerson algorithm
1 source connected to all A, 1 target to all B
Capacity of 1 on each edge, saturated edges are the matching.
Only works on bipartite graphs



## Lecture 23

For graph G and matching M, a path P is alternating if edges in P alternate between being in M and outside of M.
An alternating path is augmenting if it starts and ends in unmatched vertices

Let P be an augmenting path. Set M' = M delta P = (M union P) \ (M intersect P)
Where delta is the symmetric difference
Basically, switch edges in the matching and edges not in the matching

There is 1 additional edge as a result of this (starts and ends with nonmatching edges)
|M'| = |M| + 1

M' is still a matching since vertices not in first or last one just switch which vertex they are matched to.
First and last vertex are never matched before


Theorem
Matching M is of max cardinality IFF no augmenting paths
=> because augmenting paths lead to larger matching
<= assume there is larger matching M', |M'| > |M|, graph H with edges M delta M'
I.e. take all edges but remove any edge in both matchings

Max degree of vertex in H is <= 2. Any vertex has <= 1 edges from M and <= 1 edge from M'

Start at any vertex, take an edge if it exists, next edge has at most 1 outgoing edge not the same as the one we came from
Graph is a union of disjoint cycles (end up back where we started) and paths (if we reach a dead end with degree 1).
Each edge in these paths and cycles alternate edges between M and M'
All cycles must be even length, i.e. equal number of edges from M and M'
Since |M'| > |M|, there must exist a path with more M' edges than M
i.e. it must start with an M' edge and end with an M' edge
Therefore, its augmenting with respect to G and M.

Algorithm is keep augmenting while there are such paths
Correct due to theorem
At most n/2 iterations, each iteration adds an edge to M
How to find an augmenting path? O(n+m) time, for a total of O(n^2 + nm) time algorithm


## Lecture 24

We will construct a directed graph G_M = (V, E_M)
Alternating paths in G correspond to directed paths in G_M

If (a,b) in M, then directed edge is b -> a
If (a,b) not in M, then directed edge goes a -> b

Alternating because if we're in A, then only edges are not in M
if we're in B, then only edges are in M

Paths must alternate between A and B since bipartite, and therefore edges in the directed path alternate between M and not in M

Let U be the set of unmatched vertices
To find augmenting path, use DFS/BFS from something in U until reaches a unmatched vertex on the other side

Konig's Theorem
Vertex Cover: a set C of vertices in G = (V, E), so that for any edge (a,b) in E, a in C or b in C

Theorem
For any bipartite G, the size of minimum cardinality vertex cover equals the size of the maximum cardinality matching

For any vertex cover C and matching M, |M| <= |C|. (easy)
Any u in C covers at most 1 edge in the matching. So need at least as many vertices in C as the number of edges in |M|

For the max matching M, there exists a v.c. C s.t. |C| = |M| (hard)

Let M be a max matching, let U be the exposed vertices (not matched)
let L = vertices reachable in directed G_M from U intersect A
C = (A \ L) union (B intersect L), i.e. unreachable in A and reachable in B.
Claim C is a vertex cover with size |C| = |M|
No edges (a, b) with a in A intersect L and b in B\L
a -> b does not exist since if a in A intersect L then b in B_L, so b in C
a <- b, in the matching, so a is matched, so a not in U, so it must be reachable by an unreachable one. But if b in B\L, then a cannot be reached either, since b->a is the only edge going into a, since only edges going from B to A are in M.
So a is unreachable and a in C.

Now show size is the same
Every vertex in C touches exactly 1 edge in M
For every u in C is matched, since
A\L subset A\U, i.e. the matched vertices of A
B intersect L, if some b in B intersect L is unmatched, then exists augmenting path. So impossible









