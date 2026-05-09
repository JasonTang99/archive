---
course: "MAT337"
title: "MAT337 - Notes"
tags: [undergrad, notes]
---


## Lecture 1

Need more than just real rational numbers

Assume sqrt(2) rational:
sqrt(2) = p/q, p,q in Z, assume p, q have no common factors (otherwise they can just cancel out)
2 = p^2/q^2
p^2 = 2q^2
p is even, and p = 2k
(2k)^2 = 2q^2
4k^2 = 2q^2
2k^2 = q^2
so q is even, but they cant share factors, q.e.d.

Sets
a collection of objects
ordered sets: order on set S is a relation, denoted by <
- if x in S and y in S, then one and only one is true: x<y, x=y, y<x
- if x, y, z, in S, if x < y, x < z and y < z

Inequalities
Triangle inequality: |x+y| <= |x| + |y|
Cauchy Schwarz: forall vectors x, y in V, |<x, y>| <=

a, b in R are equal iff every real number epsilon > 0 => |a-b| < epsilon
suppose a = b, a - b = 0, |a-b| = 0 < epsilon
suppose suppose a!=b, choose epsilon = |a-b|/2, episilon > 0 and |a-b| > epsilon so contra

Functions
Dirichlet's function: X_Q (x) = 1 if x in Q, else 0
Like a dotted line on 0 and 1, infinite points

Axiom of completeness = Least upper bound property, every nonempty set of real numbers that is bound above has a least upper bound
Bounded above if exists b s.t. for all a in A, b > a
vice versa for lowerbound
Z is not bounded above

Supremum, infemum: lowest possible upper bound, highest lower bound

Axiom of completeness is not valid for set of rational numbers
let S = {r in Q, r^2 < 2}, bounded above by 4, smallest one is not rational?

Let A be a nonempty subset of R that is bounded above, let c in R, define c+A {c+a for a in A}, then sup(c+A) = c+sup(A)
By axiom of completeness, A has supremum sup(A), assume contra
Let M = c + supA, want to show M is sup(c+A), i.e. M is upper bound and any upper bound is >=
M is upper bound since for all a in A, a < sup(A), => a+c < sup(A) + c = M
Assume contra that M is not least upper bound



## Lecture 2

Lemma
Assume s in R, and A set of R, then s = supA iff forall epsilon > 0, exists a in A s.t. s-epsilon < a

Proof
Need to prove both directions,
suppose s = sup A, let epsilon > 0, s - epsilon < s, so then so it is not an upper bound, and therefore there should be a in A, s.t. s - epsilon < a
suppose s is upper bound and epsilon >0 and a in A s.t. a > s-epsilon, want to show that s is supremum, suppose not smallest upper bound, by completeness axiom, know there exists a smaller real upper bound s'. Let epsilon = s-s' / 2, so no a is to be found between s and s + s' / 2, therefore, contradiction, since s is

Field, set F with addition and multiplication, s.t.
(A1) if x, y in F, then x+y in F
(A2) if x, y in F, then x+y = y+x
(A3) if x, y, z in F, then (x+y)+z = x+(y+z)
(A4) if x in F, exists 0 in F s.t. 0+x=x
(A5) if x in F, exists -x in F s.t. x + (-x) = 0

(M1) if x, y in F, then xy in F
(M2) if x, y in F, then xy=yx
(M3) if x, y, z in F, then (xy)z = x(yz)
(M4) if x in F, then exists 1 != 0 in F s.t. 1x = x
(M5) if x in F, x != 0, exists 1/x in F s.t. x 1/x = 1

(D) if x, y, z in F, x(y+z) = xy + xz

Ordered Field is one which is also an ordered set:
if x,y,z in F and y < z, then x+y < x+z
if x,y in F, x,y > 0, then xy > 0

Theorem, exists ordered field R which has the least upper bound property and contains Q as the subfield

Theorem, Nested Interval Property
For each n in N, assume we are given a closed interval I_n = [a_n, b_n], and each I_n+1 subset I_n, then, intersection of all n=1 to n=infty I_n != emptyset

Assume we have intersection of open interval (0, 1/n)
Intersection goes to empty

Proof:
Want to show exists x in I_n for n in N
Let A = {a_n for n in N}, A is bounded above by any b, by axiom of completeness, exists least upper bound property exists supA = x
x in I_n, for n in N, due to a_n <= x <= b_n

Theorem
Archimedean Property, for any x in R, exists n in N s.t. n > x
Corollary: Any positive x in R exists n in N s.t. 1/n < x
Proof:
(i) Show N is unbounded above. Suppose not, by completeness axiom, has least upper bound. Let d = sup N, so d-1 is not an upper bound, therefore, should exist n in N, s.t. d-1 < n, therefore, d<n+1, i.e. since n+1 in N, contradiction
(ii) For y > 0 in R, exists n in N s.t. 1/n < y. Let y > 0, let x = 1/y, therefore, exists n in N s.t. 1/y = x < n => y > 1/n

Theorem
For a, b in R with a < b, exists r in Q s.t. a < r < b
Let a, b in R s.t. a < b, would like to find m, n in N, s.t. a < m/n < b
Want jumps 1/n, and perform m jumps to end up between a and b
Want n < b-a


## Lecture 3

Theorem
forall a,b in R s.t. a < b, exists r in Q s.t. a < r < b
Choose n in N, 1/n < b-a, using archimedes property
Find m smallest integer s.t. na < m < nb
Let r be real, by archimedean property, we know that exists m s.t. m-1 <= r < m
q = m/n
Assume r positive, same applies to negative. Exists positive k such that 1/k < 1/r

Theorem
Exists a in R, a^2 = 2
Consider subset T such that t in T is real s.t. t^2 < 2
By axiom of completeness, exists sup T, let a = sup T
Assume contradiction a^2 < 2, then a^2 in T since





## Lecture 4

Monotone Convergence Theorem: (a_n) is increasing if a_n <= a_n+1 for n in N
Theorem: If sequence is monotone and bounded, then it converges
Proof: WLOG assume (a_n) is increasing and bounded. Consider set of points (a_n) = S
By axiom of completeness, there exists a real number supremum for S
Want to show lim a_n = sup S. Let eps > 0. Know that exists N s.t. a_N > supS - eps
Suppose n>=N => a_n>=a_N > supS - eps
so we have s-eps < a_n <= s < s+eps => |a_n - s| < eps
so a_n -> s as n -> infty

Bolzano Weierstrass Theorem
Let (a_n) be a sequence of real numbers, and let n1 < n2 < n3 ... be a increasing sequence of natural numbers. (a_n_1, a_n_2, a_n_3, ...) is a subsequence of (a_n) denoted with (a_n_k)
Subsequences of a convergent sequence converge to the same limit
Let a_n -> l as n -> infty. So eps > 0 exists N s.t. n >= N => |a_n - l| < eps
Let a_n_k be a subsequence. WTS ank goes to l. Let eps be given. Let K=N, fpr n_k >= k => |a_n_k - l| < eps

Divergence criteria: if we can find 2 subsequences that converge to different limits, then converges
(1, -1/2, 1/3, -1/4, 1/5, -1/5...)
Can find subsequences of the form (1/5, 1/5, 1/5, ...) and another w/ (-1/5, -1/5, -1/5, ...) so diverges

BW: every bounded sequence contains a convergent subseq.
Proof: bounded by interval I = [-M, M], subdivide in half, at least one of these contains infinite number of elements from a_n, call this one I_1 (if there are 2 choose either). WLOG choose left, then divide again. Obtain I1 superset I2 superset I3 ... Ik where the intersection of all does not equal 0. Let x in this intersection. For every k, select a_n_k in I_k.
Claim: ank->x. Length of I_n_k = M/2^(k-1) -> 0. Given eps > 0, exists K s.t. k>=K => |ank - x| < eps

Cauchy Sequences. sequence (a_n) if for every eps > 0, exists N s.t. m, n >= N, |a_n - a_m| < eps
Theorem: Every cauchy seq is bounded
Proof: Take eps = 1. by def, exists N s.t. n, m >= N, |x_n - x_m| < 1
In particular, take |x_N - x_m| < 1. By triangle inequality |b| = |b-a+a| <= |b-a| + |a|
|x_m| - |x_N| <= |x_m - X_N| < 1
So |x_m| < 1 + |x_N| for m >= N
Now we have {|x1|, |x2|, ..., |x_N-1|, then the rest is bounded by |x_N| + 1}, so we take M = max of this set as the bound.



## Lecture 5

Theorem: Every sequence of real numbers converges iff it is a cauchy sequence.
Proof: Converges => cauchy was already proven
WTS cauchy => convergence. Let (x_n) be cauchy. Have shown that every cauchy sequence is bounded sequences. We know by Bolzano Weierstrass, there exists a convergent subsequence. Call this xnk -> l as k -> infty. We expect that the cauchy sequence also converges to this l.
WTS x_n -> l as xnk. Let eps>0, wts exists N in N, s.t. n >= N => |x_n - l| < eps
since x_n cauchy, exists ~N, s.t. n, m >= ~N => |x_n - x_m| < eps/2. Also exists K s.t. for k >=K => |xnk - l| <= eps/2
Take N = max(~N, K). suppose n >= N, then |x_n - xnk + xnk - l| <= |x_n - xnk| + |xnk - l| < eps/2 + eps/2 = eps

Def: subset S of real numbers is complete if every cauchy sequence in S converges to a point in S.

Series: consider sequence (a_n). Make new sequence of partial sums
S_1, S_2, ..., S_n = a_1, a_1 + a_2, ..., a_1 + a_2 + ... + a_n
We can consider this as a new sequence

Series of sum_n=1^infty 1/n^2. WTS converges.
S_n = 1 + 1/4 + 1/9 + 1/16 + ... + 1/n^2
All these are positive terms. Also monotonically increasing. If we show bounded above, then by monotone convergence theorem it is convergent.
S_n = 1 + 1/2*2 + 1/3*3 + ... + 1/n*n
< 1 + 1/2*1 + 1/3*2 + 1/4*3 + ... + 1/n(n-1)
= 1 + (1 - 1/2) + (1/2 - 1/3) + (1/3 - 1/4) + (1/n-1 - 1/n)
= 2 - 1/n < 2
So monotone and bounded above

Harmonic series. sum_n=1^infty 1/n. Diverges
To converge, requires bounded. WTS unbounded
S_m = 1 + 1/2 ... 1/m
S_2^k = 1 + 1/2 + (1/3 + 1/4) + (1/5 + 1/6 + 1/7 + 1/8) + ... + (1/(2^k-1 + 1) + ... + 1/2^k)
grouped in powers of 2.
> 1 + 1/2 + (1/4 + 1/4) + (1/8 + 1/8 + 1/8 + 1/8) + ... + (1/2^k + ... + 1/2^k)
= 1 + 1/2 + 1/2 + 1/2 + ... + 1/2 = 1 + k/2
As k becomes large, so does the value of S_2^k. So no limit

Convergent test for series
nth term test. If sum a_n is convergent, then lim a_n = 0
(i.e. lim a_n != 0 => a_n divergent)
S_n is a sequence of parital sums. Then a_n = S_n - S_n-1
lim S_n = l, lim S_n-1 = l as well
So lim a_n = lim S_n - S_n-1 = lim S_n - lim S_n-1 = l - l = 0

Theorem. Properties below are equivalent for series sum a_n
1) Series converges
2) For eps > 0, exists N s.t. n >= N, |sum_n+1^infty a_k| < eps
3) For eps > 0, exists N s.t. n, m >= N we have |sum_n+1^m a_k| < eps

Proof
1) = 2). Let (S_n) be the series of partial sums over (a_n).
If S_n converges to l, then for eps>0, exists N s.t. n > N => |l - S_n| < eps
|l - S_n| = lim_m->infty s_m - s_n = lim_m(s_m - s_n) = lim_m(sum_k=n+1^m a_k = sum_k=n+1^infty a_k

If 2) holds, exists N s.t. n>=N, |sum_n+1^infty a_k| < eps
If 3) holds, |S_m - S_n| = |sum_n+1^m a_k| => series is cauchy and converges

For series of partial sum over non negative terms, bounded above implies converge, else diverge

Geometric series: a_n = a_0 r^n. S_n = a_0 + a_0r + ... + a_0 r^n
sum_n=0^infty a_0 r^n
a_0 is the first term and r is the ratio
Converges when |r| < 1, otherwise diverge
Formula of limit is a_0 (1-r^{n+1}) / 1-r
lim S_n = a_0/1-r for |r| < 1

Comparison Test
2 seqs (a_n), (b_n) and |a_n| <= b_n for n >=1, if (b_n) summable, i.e. convergent, then (a_n) also summable and |sum a_n| <= sum b_n, if (a_n) not summable, neither is (b_n)
Proof
We know (b_n) has non negative terms. If the dominating converges, then a_n does too.
Let eps > 0, wts exists N s.t. N <= n <= m, implies |sum_n+1^m a_k| < eps, implies cauchy and convergent
Know exists N s.t. N <= n <= m, sum_n+1^m b_k < eps (since we know b_k converges)
|sum_n+1^m a_k| <= sum_n+1^m |a_k| <= sum_n+1^m b_k < eps when N <= n <= m

Opposite direction
Suppose (a_n) does not converge, wts (b_n) does not converge



## Lecture 6

Limit superior and limit inferior
Let (a_n) be bounded sequence. Define sequence (b_n), where b_n = sup{a_k: k >= n} for n>=1
b_1 = sup{a_1, a_2, ...}
b_2 = sup{a_2, a_3, ...}
So b_n >= b_n+1, so (b_n) is monotone and since (a_n) is bounded, this converges
limsup a_n = lim_{n -> infty) b_n
liminf a_n = lim_{n -> infty) (inf_k>=n a_k), basically opposite of sup
if a_1 is the min/max of the set, then the liminf/sup goes up/down

Example
a_i = frac(i/7) = i/7 - floor(i/7)
(a_n) = 1/7, 2/7, 3/7, ..., 6/7, 0/7, 1/7, 2/7, 3/7, ...
(b_n) = 6/7, 6/7, 6/7 ...
(c_n) = 0, 0, 0 ...
limsup = 6/7, liminf = 0

Example
(a_n) = 3-1/2, 5+1/3, 3-1/4, 5+1/5, ...
(b_n) = 5+1/3, 5+1/3, 5+1/5, 5+1/5, ...
(c_n) = 3-1/2, 3-1/4, 3-1/4, 3-1/6, ...
So limsup = 5, liminf = 3

n-th root test
Suppose a_n >= 0 for n in N, let l = limsup a_n^{1/n}. Only need this to be bounded in some way

If l < 1, then sum a_n converges
If l > 1, then sum a_n diverges
If l = 1, inconclusive, can do either

Proof
Suppose l < 1, wts sum a_n converges
Proven by comparison test to geometric series with |r| < 1
Pick r s.t. l < r < 1, let eps = r - l > 0
Claim: exists N > 0, s.t. a_n ^{1/n} < l + eps = r for n >= N
Since limsup a_n^{1/n} = lim_n->infty sup_k>=n a_k^{1/n}
For eps > 0, exists N s.t. n > N => |sup_k>=n a_k^{1/k} - l| < eps
so -eps < sup_k>=n a_k^{1/k} - l < eps
so l - eps < sup_k>=n a_k^{1/n} < l + eps

actually its sup_k>=n a_k^{l/k}
a_n^{1/n} <= sup_k>=n a_k^{1/k} < l + eps
So when n is sufficiently large, a_n^{1/n} < l + eps = r < 1
For all n >= N a_n < r^n
Define (b_n)
b_n = a_n for N-1 terms
Rest is the geometric r^n
|a_n| <= b_n always
b_n converges, since r < 1 implies the geometric part converges and the finite first part is bounded
By comparision test, since b_n >= |a_n|, and b_n converges, a_n converges too

Suppose l > 1, wts sum a_n diverges
All we need to do is show lim a_n != 0
Let eps = l - 1
From definition of limsup, exists a sequence n1 < n2 < ... such that
a_n_k ^{1/n_k} > l - eps = 1
Always find numbers past n above 1, no matter the n
Thus, lim a_n != 0 and series diverges

Leibniz Alternating Series Test
E.g. sum (-1)^n-1 /n -> 1, -1/2, 1/3, -1/4, ...
This alternating harmonic series converges whereas the regular one diverges
Suppose (a_n) is nonnegatic monotone decreasing sequence where lim a_n = 0. Then the alternating series sum (-1)^n a_n converges

The first term becomes negative, then positive, then negative, etc.
On a number line, s_2 is to the right of s_1, then s_3 goes inbetween (s_1, s_2), then s_4 inbetween (s_3, s_2), etc.
(1) s_1 <= s_3 <= s_5 <= s_7 ..., a monotone increasing sequence
(2) s_2 >= s_4 >= s_6 >= s_8 ..., a monotone decreasing sequence
(3) All even sums upper bound the odd sums, and vice versa
By monotonic bounded theorem, even sums and odd sums converge
Say that odd sums converge to M, and even sums to L
L - M = lim_{n->infty} (s_{2n} - s_{2n-1}) = lim a_2n = 0
So L = M

Limit comparision test
sum a_n and sum b_n are series with b_n >= 0 such that limsup |a_n|/b_n < infty and sum b_n < infty, then series sum a_n converges

Ratio Test
(a_n) is a sequence of positive terms, if limsup a_{n+1}/a_n < 1, then sum a_n converges. If > 1, then diverges
Similar to n-th root test and we can use it to prove this


Lecture smth
Midterm: review proofs, do sample, look at recommended problems, learn statements of theorems

Schwarz Inequality
For x,y in Rn, |<x,y>| <= ||x||||y||. Equality holds iff x and y are collinear
WTS 2||x||^2 ||y||^2 >= 2|<x,y>|^2
2||x||^2 ||y||^2 - 2|<x,y>|^2 >= 0 is a sum of squares
LHS is sum_i=1^n sum_j=1^n (xiyj - xjyi)^2 >= 0
Equality holds when for all i,j, xiyj = xjyi
Assume x or y are not 0
WLOG assume x not 0, means at least 1 coord is nonzero, wlog assume x1
So x1yj = xjy1
yj = xj y1/x1, let e = y1/x1
y = c x, i.e. are colinear

Triangle Inequality
holds for euclidean norm in Rn
||x+y|| <= ||x|| + ||y||
= holds if either x or y is 0 or y=cx for c > 0

Proof uses cauchy schwarz
WTS ||x+y|| <= ||x|| + ||y||
Start with
||x+y||^2 = <x+y, x+y> (inner product) = <x,x> + <x,y> + <y,x> + <y,y>
= ||x||^2 + 2<x,y> + ||y||^2
<= ||x||^2 + 2|<x,y>| + ||y||^2
<= ||x||^2 + 2||x||||y|| + ||y||^2
which is a square
= (||x|| + ||y||)^2
i.e.
||x+y|| <= ||x|| + ||y||
If equality holds, then <x,y> = ||x||||y||
So either x = 0 or colinear, then we want to show that c is positive. Assume y = cx
c<x,x> = ||x||||y||
c||x||^2 = ||x||||y||
c=||y||/||x||
Dividing 2 non negatives so >= 0

Convergence in Rn
Sequence of points (x_k) in Rn converges to a point a if for all eps>0, there is an integer N = N(eps) s.t. ||x_k - a||<eps for k >= N

Lemma: lim x_k = a iff lim ||x_k - a|| = 0

Proof
Assume lim x_k = a, let eps >0, wts exists N(eps) s.t. k>=N implies ||x_k - a|| < eps
implies | ||x_k - a|| - 0| < eps
iff lim ||x_k - a|| = 0

Lemma: sequence x_k = (x_k,1 , ..., x_k,n) converges to a point a=(a1, ..., an) iff each coefficient converges, i.e.
lim x_k = a iff lim x_k,i = a_i for i in [1, n]
Suppose, first that lim x_k = a. Let eps>0 be given.
WTS |x_k,i - a_i| < eps for all k >= K_i
Consider norm ||x_k - a|| = (sum_i |x_k,i - a_i|^2)^1/2
|x_k,i - a_i| <= ||x_k - a|| < eps, when k >= N(eps)

now suppose each coefficient converges, i.e. x_k,i -> a_i for all i
Given eps>0, WTS exists N = N(eps) s.t. forall k>=N. We have
||x_k - a|| < eps
||x_k - a|| = sqrt( sum_i (x_k,i - a_i)^2 )
We can make each very small
Let N_i be such that for all n >= Ni
We have |x_k,i - a_i| < eps/n
So that the sum of all n is less than eps
Let N = max{N_i}
Therefore, for all k >= N
||x_k - a|| = sqrt(sum squared residuals) <= sqrt(sum (eps/n)^2) = sqrt(eps^2/n) = eps/sqrt(n) < eps

Definition of cauchy sequences
(x_k) in R^n is cauchy if for eps>0, there is integer N s.t. ||x_k - x_l|| < eps for all k, l >= N

Set S subset Rn is complete if every cacuhy sequence of points in S converges to a point in S
e.g. (0, 1), but cauchy sequence can go to 0

Completeness theorem in Rn
Every cauchy sequence in Rn converges
Remark: convergent sequences are cauchy (similar proof as seen before)
Proof: Let (x_k) be a cauchy sequence of points in Rn, x_k = (x_k,1, ...)
Let eps>0
Since (x_k) is cauchy, exists N s.t. for all k,l >= N, ||x_k - x_l|| < eps
Consider |x_k,i - x_l,i| <= ||x_k - x_l|| < eps, if k,l >= N
Therefore
(x_k,i) is cauchy for all i
implies lim x_k,i = a_i for some a
implies x_k approaches (a1, a2, ..., an) = a

Limit points and closed sets
x in Rn is a limit point of subset A of Rn if there is an infinite sequence (a_n) with a_n in A s.t. x = lim a_n. A set A subset Rn is closed if it contains all of its limit points

V_0 = 0,0
x_n+1 = (x_n + y_n + 1)/2, y_n+1 = (x_n - y_n + 1)/2
Does this converge?
v1 = 1/2, 1/2
v2 = 1, 1/2
v3 =


Lecture
v3 = 5/4, 3/4
v4 = 3/2, 3/4
So the difference between the x and y seems to be getting smaller and smaller
Consider T(x,y) = (x+y+1)/2, (x-y+1)/2
Want to find a fixed point T(x,y) = x,y
x = (x+y+1)/2
y = (x-y+1)/2

2x = x+y+1
2y = x-y+1

soln is 2,1
Proof
Consider ||x_n+1 - 2, y_n+1 - 1||^2 = || (x_n + y_n - 3)/2, (x_n - y_n - 1)/2 || ^2
= (x_n - 2)^2 / 2 + (y_n - 1)^2 = 1/2||v_n - l||^2
||v_n - l|| = 1/2^{n/2} ||v_0 - l|| = sqrt(5)/2^{n/2} approaches 0

Empty set is closed
Unions and Intersections of closed sets are closed
Proof
Let A, B be closed subsets of Rn. We will show that their union is closed.
Let (x_n) be a seq in A union B that converges to x
Infinitely many xs that are either in A or in B, wlog assume in B
B is a closed set
then exists subsequence in B, so then it converges

Suppose (x_n) in intersection A_i with limit x
so (x_n) in Ai for all i
so x in Ai for all i since each Ai is closed
so x in intersection of Ai
so intersection of Ai is closed.

Closure
A subset Rn, colsure of A is set barA consisting of all limit points of A
e.g. Ball of size eps, ||x|| < eps, closure is ball of ||x|| <= eps
Properties of closure, barA is closed, is the smallest such set that contains A, and that barbarA = barA

Proof A subset barA
Let a in A, limit point for (a_n) = a for all n
Since all limit points of A are in barA, we know that a in barA

WTS barA closed. Will show that it contains all limit points of barA. Let (x_n) be seq of pts in barA s.t. lim x_n = x

Inside A
For each point in (x_n), there is a seq of pts in A that converge to it, but we don't know for x. We can find a_n sufficiently close to each x_n. Pick distance eps = 1/n (gets closer and closer to x_n's as we approach x)

For each n, exists a_n s.t. ||x_n - a_n|| < 1/n, where a_n in A
lim_n->infty a_n = lim_n->infty x_n + a_n - x_n
= lim_n->infty x_n
= x
So x is a limit point of a
So x is in the closure of a

WTS barA is the smallest such set
Let C be a closed set containing A, so contains all limit points of itself, and therefore A
So C contains the closure of A, i.e. barA subset C

barbarA is the smallest closed set containing the closure of A, as shown above, is itself.
So barbarA = barA

Open sets
Ball about a in R^n of radius r is the set B_r(a) = {x in Rn: ||x-a|| < r}


Lecture
A subset U of Rn is open iff for every a in U, there is a some r = r(a) > 0 s.t. ball B_r(a) is contained in U

(a, b) is open in R, is it open in R2? Nah.
emptyset and Rn are both open in Rn. Also closed. kinda neat.
(0, inf) is open
B_r(a) is open

Theorem
Set A subset Rn is open iff A', the complement of A, = {x in Rn: x not in A}, is closed.
Proof
Let A be open in Rn. WTS A^c is closed, i.e. contains all its limit points.
Let x be a limit point of the complement. Every neighborhood (ball around x) must contain a point x_n in A^c. Meaning that this ball does not lie in A, no matter how small the radius is. Therefore, x cannot be in A (contradicts openness), therefore x is in A^c.

Suppose A^c is closed. WTS A is open in Rn
Consider a point x in A, i.e. not a limit point of A^c. Therefore, exists eps > 0 s.t. B_eps (x) intersect A^c = emptyset. So A is open.

Proposition
If U, V are open subsets of Rn, then U intersect V is open. If U_i, i in I is a famility of open subsets of Rn, then Union_{i in I} U_i is open.
Proof
Let U, V be open, i.e. Uc, Uv are closed. WTS U intersect V is open, i.e. show Uc union Uv is closed, which we know already. So U intersect V is open.

Let U_i be a family of open sets. WTS union of all U_i is also open.
Can show that intersect U_i^c is closed.

Compact Sets
Subset A of Rn is compact if every sequence (a_k) of points in A has a convergent subsequence (a_k_i) with limit a = lim a_k_i in A.

Example
(0, 1]. Not compact. Consider 1/n
[a, b]. Compact. By Bolzano Weistrass, since it is bounded, it has a convergent subsequence.

Subset S of Rn is called bounded if there is a real number R s.t. S is contained in the ball B_R (0).

Note that cubes in Rn ([A, A]^n) are bounded.

Lemma. Compact subsets of Rn are closed and bounded. Specifically iff, but other way around is harder.
Proof
Let C be compact. First show closed.
Let x be limit point of C. x = lim c_n for some sequence c_n in C. By compactness of C, exists c_n_i such that c_n_i is a convergent subsequence of C. since c_n converges to x, all subsequences must converge to the same limit, i.e. c_n_i converges to x, so x in C, i.e. closed.

Now show bounded. Suppose not. Ball centered at origin with increasing radii 1, 2, 3, 4, ... Since C not bounded, there exists a point c_i outside that ball always. Exists (x_n) in C s.t. ||x_n|| >= n, for any n > 1 => no convergent subsequences.
Therefore, ||x_n_i|| >= n_i -> infty, so no convergent subsequence for this sequence, therefore not compact and therefore contradictory.

Lemma
If C is a closed subset of a compact subset of Rn, then C is compact.
Let K be compact, C subset K. Let (x_n) be sequence of elements of C => exists convergent subsequence by compactness of K (x_n_i) -> x in K. Since (x_n_i) has elements in C, we know that x is a limit point of C, and therefore is in C. Therefore C is compact.

Lemma
Cube [a, b]^n is a compact subset of Rn.
Sequence X_k = (x_k,1, ..., x_k,n) be a sequence in the cube. The first coordinate: a <= x_k,i <= b for all k, and i. We know that this sequence is bounded and by Bolzano Weierstrass theorem it has a convergent subsequence (x_k_j,1) -> z_1
Consider this x_k_j, for the second coordinate x_k_j,2. Bounded by a and b, repeat Bolzano Weierstrass again, another subsequence convergent to z_2, repeat.

After n steps, we have some mess of a subsequence of X_k that converges to z_n

Now we are ready to show Heine-Borel Theorem
A subset of Rn is compact iff it is closed and bounded.
Suppose C is closed and bounded subset of Rn.
Since bounded, we know that we can fit it into a ball of large enough radius, which itself can be put into a ball. I.e. C subset [-M, M]^n for large enough M.
Now we know that C is closed subset of cube, which is also closed, therefore C is compact by the 2 prior lemmas

Let A be a subset of Rn. Open cover of A is a possibly infinite collection of open sets {O_lambda: lambda in I} whose union contains A.

K is compact if every open cover of A contains a finite subcover.

Lecture Oct 13
Cantor Intersection Theorem
If A1 superset A2 superset A3 superset ... is a decreasing sequence of nonempty compact subsets of Rn, then intersection_{k >= 1} A_k is not empty.

This is a generalization of Nested Interval

Proof
We know that A_n neq emptyset forall n
Let a_n in An => we get a sequence (a_n) in a compact sets. Must have convergent subsequence (a_n_k) that converges to a point x in A_1. We claim that x in A_n for all n.
We know that a_n_k in A_i for all k >= i
Consider subsequences that we get from original sequence by ignoring the first terms of the original subsequences
I.e. if we ignore the first 4 terms then x is in A_5. So x is a limit point in all A_i. So x_t is in the intersection of A_n


Given an open cover, then a finite subcover is a finite subcollection of the open sets.
Claim: K is compact iff every open cover of K contains a finite subcover.

Example: (0,1) in R. Construct O_x = (x/2, 1) for x in (0,1). This is an open cover of (0,1). Because x in (0,1) => x in O_x, i.e. the union contains (0,1).
This is an open cover that does not have a finite subcover. Consider any finite subcollection. Consider x' = min{x's}, the interval (0,x'/2) is not in the union but is still in (0,1).

So [0,1] is different somehow, i.e. every open cover must have a finite subcover. O_x needs to add O_0 and O_1, which is (-eps, eps) and (1-eps, 1+eps) so as to include the points 0 and 1 in an open cover. This has a finite subcover choose O_x large enough that x/2 < eps.

Back to the proof. K is closed and bounded iff every open cover of K has a finite subcover.

<= Assume every open cover of K has a finite subcover.
First show bounded. Consider a special open cover of K in Rn, a cover of balls with radii in natural numbers centered at 0. The union of these balls is Rn, covers anything in Rn. Since finite subcover, must exist a biggest ball, which is bounded by cube, so bounded.\

Now show closed. Suppose not, i.e. does not contain all its limit points. Let y be one of those points not in K. Consider all points x in K, make ball of radius half the distance from x to y centered at x, call it B_x. Clearly, y is not in any of these balls, but the union of the balls contains K.
No finite subcover, since any finite subcollection of balls, there is a smallest radius ball. Since y is a limit point, for any eps, then exists N s.t. forall n >= N, ||y_n - y|| < eps. Take eps = min radius, so y_n is not in any of these balls. Contradicts the finite subcover.

=> Assume K closed and bounded.
For simplicity, will only do it for subsets of R.
Enough to show that every open cover of [-M, M] has a finite subcover. Cause its bounded and closed.
Let A be an open cover of [-M, M]. Suppose no finite subcover. Consider [-M, 0] and [0, M]. At least one of these sets has no finite subcover. Call that one I_1, divide it by half, get I_2. Each I_n of length M/2^{n-1} and has no finite subcover. We get a sequence of nested intervals that converges to 0 length. Contradiction because approaching 0 length and intersection not empty (as shown above) means that x in the intersection, and x in some open set of the cover. So eps > 0 s.t. (x-eps, x+eps) in that open set. Since length goes to 0, there must exist some N such that I_N subset (x-eps, x+eps), i.e. contradiction.


Cantor Set
Interval [0,1], split into thirds. Remove the middle one. Repeat for each subinterval. Define each iteration as S_i
C = intersection of S_i for all i >= 1
We know that this is not empty since it contains 0, 1 and nested interval
Has uncountably many points. Consider a point in the middle. Call each third as I_0, I_1, I_2, where I_1 is empty. once we decide whether to go to the left or right, we again have another decision between 2. I.e. a complete binary tree. So each point can be represented by an infinite length {0,2}-string

Cantor set is compact, since closed and bounded.
Also has an Empty interior: nowhere is dense. No open interval can be placed within the cantor set. For anything of the form (a, b) to be inside the cantor set, it must be in S_n for every S_n. Lengths of each S_n goes to 0, so eventually all S_n where n >= some N will be smaller than a-b

Also no isolation points, i.e. perfect set. Isolated point x of A if exists eps > 0 s.t. B_eps (x) intersect A = {x}
Perfect set means every point of C is a limit of other points in C.
Proof
Let x be a point in c. 2 possibilities
x is not a right endpoint of one of the intervals. For each n, let x_n be the right endpoint of one of the subintervals that contains x.
Since x_n != x => |x_n - x| < 1/3^n which approaches 0, so x_n approaches x
x is a right endpoint. Take left endpoint, same shit

Cantor set is large, as in uncountably infinite cardinality. But is small in the sense of that it has a lebesque measure zero, so can be covered by a countable collection of open intervals with arbitrarily small total length. In other words, len(C) = 1 - length of removed pieces. Set S_n contains 2^n intervals of length 1/3^n, limit of this sum is 0.

Functions
Let S subset Rn and f:S->Rm. If a is a limit point of S = {a}, then point v in Rm is the limit of f at a if for all eps > 0, exists delta > 0 s.t. ||f(x) - v|| < eps whenever 0 < ||x-a|| < delta and x in S. (Delta bounds the space in S, and eps bounds the space in Rm).

Do not have x = a in case of point discontinuities. I.e. is a limit point

Continuity
f is continuous at a in S if forall eps>0, exists delta>0 s.t. forall x in S with ||x-a|| < delta, then ||f(x) - f(a)|| < eps. I.e. all mapped values within delta ball fall within eps ball.
Different since close to f(a), rather than some limit which might be different.

f: Rn - {0} -> R given by f(x) = 1/||x||. Show that the function is continuous on its domain.
Let a be a point in the domain. Let eps > 0. wts exists delta s.t. for ||x - a|| < delta, then | 1/||x|| - 1/||a|| | < eps
| (||a|| - ||x||) / ||x|| ||a|| |
= | ||a|| - ||x|| | / ||x||||a||
Want to assume delta < ||a||/2, so x is not close to origin, which would explode our eps function.

By Triangle
||x|| >= ||a|| - ||a - x|| > ||a|| - ||a||/2 = ||a||/2

So 1/||x|| < 2/||a||
| ||a|| - ||x|| | <= ||x-a||
Combine these 2 and we have
||f(x) - f(a)|| <= 2||x-a|| / ||a||^2
So take delta < min{ eps||a||^2 / 2, ||a||/2}


Lecture Monday - 4
Define f(x) =
0 if x <= 0
exp{-1/x} o.w.
Claim f(x) continuous at 0.
Let eps > 0. Find delta s.t. |x| < delta => |exp{-1/x}| < eps
WLOG assume eps < 1
ln exp{-1/x} < ln eps
-1/x < ln eps
both are negative
1/x > -ln eps
x < 1/-ln eps

Lipschitz function
f takes Rn to Rm is Lipschitz if there is a constant ||f(x) - f(y)|| <= C ||x - y|| for all x,y in S subset Rn. The Lipschitz constant is the smallest such constant

Theorem: Every Lipschitz function is continuous
Let eps > 0. WTS exists delta s.t. whenever ||x - y|| < delta => ||f(x) - f(y)|| < eps
Take delta = eps/C, so when ||x - y|| < eps/C
then ||f(x) - f(y)|| < C||x - y|| < C eps/C = eps

Every linear map A taking Rn to Rm is Lipschitz and therefore continuous.
Proof
A(x_1, ..., x_n) = (sum_j a_1j xj, ..., sum_j a_mj x_j)
||Ax - Ay|| = ||A(x - y)||
= (sum_i^m (sum_j^n a_ij (x_j - y_j))^2)^{1/2}
By cauchy schwatz we know that
|sum_j^n a_ij (x_j - y_j)|^2 <= sum_j^n |a_ij|^2 sum_j^n |x_j - y_j|^2
= sum_j^n |a_ij|^2 ||x - y||^2

Let C = (sum_i^m sum_j^n |a_ij|^2)^{1/2}
||Ax - Ay|| <= C ||x-y||

Removable Discontinuities
Singularity is removable when lim_{x->a} f(x) exists but != f(a)

Jump Discontinuities
Have a jump that moves, unfixable since left lim != right lim
f(x) = 0 for x < 0 and 1 otherwise

Suppose lim_x->0 f(x) = L
WTS exists eps such that no delta exists
Take eps = 1/2
Let x >= 0, and |L - f(x)| < 1/2 => |L - 1| < 1/2
Consider x < 0, then |L| > 1/2

Limit from Left and right
Forall a < x < a + delta
Forall a - delta < x < a

f(x) = 1/||x||. Show that lim_x->0 = inf
Given M, we want to find delta > 0 such that
1/||x|| > M whenever ||x|| < delta
Take delta < 1/M

f(x,y) = x^2 / (x^2 + y^2) otherwise 0
Not continuous at 0. Not even removal, limit does not exist
Consider polar coordinates, we have
r^2 cos^2 theta / r^2 = cos^2 theta

On y = x, we have limit of 1/2
On x = 0, we have limit of 0

f(x) = sin 1/x when x neq 0, and 0 otherwise

Dirichlet function
f(x) = 1 when x is rational, f(x) = 0 if irrational
Continuous nowhere

Thomae function
f(x) = 1/q when x = p/q in lowest terms and q > 0 and f(x) = 0 when irrational
Continuous at every irrational number, discontinuous at every rational point

Need to show limit to any irrational number a is 0
Given eps > 0 s.t. whenever |x - a| < delta => |f(x)| < eps

Assume a in [0, 1]
We would like to find delta > 0 such that
|x - a| < delta => |f(x)| < eps

We know exists N s.t. forall n >= N, 1/n < eps by archimedean property
Let N be such a number.

We know that rational numbers are countable. Make list of rational numbers with denominators smaller than N, i.e.
1, 1/2, 1/3, 2/3, 1/4, ..., 1/N, 2/N, ..., (N-1)/N
If a is in this list, remove that number from the list
Let S be the new list, a finite set
Let s_i in S.
|s_i - a| > 0 for all s_i
Let delta = min_i |s_i - a| / 2
From a-delta to a+delta, there are no elements from S.
Let x in this interval, we know that
f(x) = 1/q if x is rational, then q > N
so f(x) < eps, i.e. f(x) goes to 0, so its continuous

Relatively Open Sets
A subset V subset S subset Rn is open in S (aka relatively open w.r.t. S) if there is an open set U in Rn s.t. U intersect S = V

S = [0, 1]
Is (0,1] open?
Not open in R, but open in S. Since [0,1] intersect (0, inf) = (0,1]

Sequential Criterion of Continuity (and Topological criterion of Continuity)
Theorem for function f: S subset Rn -> Rm
1. f is continuous on S
2. (Sequential) For every convergent sequence (x_k) with lim x_k = a in S, lim f(x_k) = f(a)
3. (Topological) For every open set U in Rm, the set f^{-1}(U) = {x in S: f(x) in U} is open in S

WTS 1 IMP 2
Let f(x) be continuous at a. Let (x_k) be a sequence of points of S converging to a. WTS f(x_k) converges to f(a).
Given eps > 0, WTS exists N s.t. k >= N => ||f(x_k) - f(a)|| < eps.
We know that f is continuous at a, i.e. exists delta > 0 s.t. ||x - a|| < delta => ||f(x) - f(a)|| < eps.
When ||x_k - a|| < delta => ||f(x_k) - f(a)|| < eps
Since x_k -> a, exists N such that forall k > N, => ||x_k - a|| < delta => ||f(x_k) - f(a)|| < eps

WTS 2 IMP 1
Assume for all sequences (x_k) converging to a, we have f(x_k) converging to a. WTS f(x) is continuous at a, for all a in S.
Suppose not, exists a in S that is not continuous, i.e. exists eps > 0 such that for all delta > 0, exists x s.t. ||x - a|| < delta and ||f(x) - f(a)|| >= eps
Take delta = 1/k, i.e.
exists eps > 0 such that exists x_k, ||x_k - a|| < 1/k and ||f(x) - f(a)|| >= eps
I.e. this is a sequence of x_k converging to a, but does not have that f(x_k) converges to f(a)

WTS 1 IMP 3
Assume continuous, wts inverses of open sets are open in S.
Let U be open in Rm. Consider x in S => f(x) = y in U. Since U is open in Rm, we know that exists eps > 0 such that B_eps(y) subset U (epsilon radius ball).
f(x~) continuous means ||x - x~|| < delta => ||f(x) - f(x~)|| < eps
Meaning that f(x) is inside B_eps(f(x~))
Given that x is inside B_delta(x~), and is also inside S (all of ball is not necessarily in S, but the intersection is), i.e. f^{-1}(U) is open in S.


Lecture Friday - 7
Observation: U is open in S if for every element s in U, exists eps > 0 s.t. B_eps(s) intersect S is a subset of U
Proof: To show openness in S, we need to come up with a set V open in Rn s.t. S intersect V = U.
Define V as union of all epsilon balls for each point s in U (eps depends on s).
V is open because its the union of a family of open sets
Why is V intersect S = U? Coz each of the balls intersected with S is in U. So V intersect S subset U
Also know that each ball contains s in U, so U subset V intersect S
So V intersect S = U

WTS 3 IMP 1
WTS for every a in S, f(x) is continuous at a. Let eps > 0. WTS exists delta > 0 s.t. ||x-a|| < delta => ||f(x) - f(a)|| < eps
By 3, we know that f^{-1}(B_eps (f(a))) is open in S
Exists delta > 0 s.t. B_delta (a) intersect S subset f^{-1}(B_eps(f(a)))
Implies ||x-a|| < delta => ||f(x) - f(a)|| < eps

Example of usage
f(x) = sin 1/x when x neq 0, and 0 otherwise
Use sequential criterion
Pick sequence of points converging to x s.t. limit of the sequence is not equal to f(0)
Let a_n = 1/(2pi n + pi/2)
Limit a_n = 0
Limit f(a_n) = 1
f(0) = 0 != 1
So by sequential criterion for continuity, this function is not continuous at 0

f(x) = xsin 1/x if x != 0, otherwise 0
Yes, continuous
lim_x->0 xsin1/x = 0 = f(0)
by squeeze

h(x) = x Chi_Q
where Chi_Q is the dirichlet function, i.e. 1 at rational and 0 otherwise.
Continuous at 0 only.

Algebraic Limit Theorem for Functional Limits
Let f,g be 2 funcs from common domain S subset Rn into Rm
Let a in S s.t. lim_x->a f(x) = u and lim_x->a g(x) = v, then
lim (f(x) + g(x)) = u+v
lim alpha f(x) = alpha u for alpha in R
lim f(x)g(x) = uv
lim f(x)/g(x) = u/v when v!=0

Continuity of Composition
Suppose f maps S subset Rn into T subset Rm, and g maps T subset Rm into Rl. If f is continuous at a and g is continuous at f(a), then g f is continuous at a.

Proof
Use sequential criterion. Let a in S, wts g f is continuous at a. Given any sequence (x_k) of S that converge to a. g(f(x_k)) converges to g(f(a))
f is continuous, so f(x_k) converges to f(a). so now we have some sequence of points f(x_k) that converges to f(a). By continuity of g, we know that g(f(x_k)) converges to g(f(a)). Done.

example
Let f: S subset Rn -> Rm. Let f(x) = (f_1(x), ..., f_m(x)). Claim that f is continuous iff each f_i is continuous.
Each of f_i takes Rn -> R
Define pi_i as the projection onto the i-th coordinate, all of which are continuous.
Define eps_i(t) = t e_i, taking R -> Rn. Continuous as well.

Define f_i(x) = pi_i(f(x))
Suppose f(x) is continuous, since composition of continuous functions is continuous we know that all f_i(x) are continuous as well.

Define f(x) = sum_i eps_i(f_i(x))
Since compositions of continuous functions are continuous and sum of continuous functions are continuous, then we know that f(x) is continuous as well.

Extreme Value Theorem
f(x) = -1/(1+||x||^2), for x in Rn. Is this function bounded? Does it attain its extremum
Extremum are global min = -1 and global max = 0, which is not obtained

g(x) = ||x||, is this bounded? only below. Does it attain its extremum? Yes, min of 0, not max tho

f(x) = -x for x in (0, 1]. Yes bounded, global min = -1 which is obtianed, max is 0 but not obtained

f(x) = 1/x, x in (0, 1]. Bounded no. Doesnt attain max, but does obtain min.

Compact sets are mapped to compact sets by continuous maps
Let C be a compact subset of Rn, let f:C->Rm be a continuous map, then f(C) is compact.
f(open) is not neccesarily open. f(closed) is not neccesarily closed.


Lecture Monday - 5
Proof of the above.
By definition of compactness. The sequential definition (as opposed to the closed and bounded definition) is useful since closed sets do not neccesarilly map to closed sets with continuous maps.

Let (y_k) be a sequence of points in f(C) subset Rm.
Want sequence of points x_k in C. Consider f^{-1}(y_k) (can be many elements in C if not one to one). Let x_k be any point such that y_k = f(x_k). Since C is compact, there is a convergent subsequence x_k_l that converges to a point a in C.
f(x_k_l) = y_k_l is a sequence in f(C) that converges to f(a) in f(C). By sequential criterion of continuity.


Proof of Extreme Value Theorem
Let C be a compact subset of Rn, let f be a continuous map from C into R. Then exists points a, b in C attaining the min and max values of f on C.
Since C is compact, then f(C) is compact as shown above. I.e. f(C) is closed and bounded.
Since bounded, exists m = inf(f(C)) and M = sup(f(C)).
Since f(C) is closed, m in f(C) and M in f(C) => exists a, b in C s.t. f(a) = m and f(b) = M.


Uniform Continuous
f: S subset Rn -> Rm is uniformly continuous if for all eps > 0, there is a positive real number delta s.t. ||f(x) - f(a)|| < eps whenever ||x-a|| < delta and x, a in S.

Different because delta used to depend on a. But uniform delta only depends on eps.

f(x) = x^2, S = [c, d]
WTS f(x) is uniform continuous
||x^2 - a^2|| = |(x-a)(x+a)| = |x-a||x+a| (we want to bound x+a)
<= |x-a|(|x| + |a|), by triangle
Let M = max{ |c|, |d| }
|x|, |a| <= M
<= 2M|x-a|
Let eps > 0. Let delta = eps/2M. (Nothing depends on a).
|x - a| < delta => |x^2 - a^2| < eps

f(x) = x^2, S = R
Is this uniform continuous? No.

Theorem
f: S subset Rn -> Rm fails to be uniformly continuous on S iff exists eps > 0 and 2 sequences (x_n) and (y_n) s.t. ||x_n - y_n|| -> 0 but ||f(x_n) - f(y_n)|| >= eps

Proof
Suppose f is not uniformly continuous on S, i.e. exists eps > 0 such that some delta = 1/n, and sequences x_n, y_n s.t.
||x_n - y_n|| < 1/n, but ||f(x_n) - f(y_n)|| >= eps
So ||x_n - y_n|| -> 0 but ||f(x_n) - f(y_n)|| >= eps (the sequences are constructed for each n in N)

Back to f(x) = x^2
Take x_n = n and y_n = n + 1/n
|x_n - y_n| = 1/n -> 0
|f(x_n) - f(y_n)| = 2 + 1/n^2 > 2
Take eps = 2
have 2 sequences (x_n), (y_n) such that |x_n - y_n| -> 0 but |f(x_n) - f(y_n)| >= 2


Lecture Tuesday - 7
Example
h(x) = sin 1/x, is continuous on (0, 1)
Is it uniformly continuous? No. Construct 2 sequences of values 1 and values -1 going to 0.
||h(x_n) - h(y_n)|| = 2 but |x_n - y_n| -> 0

Theorem: Every Lipschitz function is uniformly continuous.
Proof
Let eps > 0. f is Lipschitz on S => exists c s.t. ||f(x) - f(y)|| <= c ||x-y||
Take delta = eps/c. So
||x - y|| < delta = eps/c
||f(x) - f(y)|| < c ||x-y|| < c eps/c = eps

Theorem
Let C subset Rn be compact and f: C -> Rm be continuous.
Then f is uniformly continuous.

Proof
Suppose f is not uniformly continuous, i.e. exists eps > 0 s.t. forall k in N, exists x_k, y_k ||x_k - y_k|| -> 0 but ||f(x_k) - f(y_k)|| >= eps
C compact means (y_k) has a convergent subsequence (y_k_i) to some value y in C. For the equivalent sequence x_k_i, the limit is also equal to y. By continuity of f, lim f(y_k_i) = f(y) = lim f(x_k_i)
Therefore, ||f(y_k_i) - f(x_k_i)|| -> 0, a contradiction.

IVT
If f is a continuous real valued function on [a, b] and z in R satisfies f(a) < z < f(b), then there exists a point c in (a, b) such that f(c) = z.

Proof
Define A = { x in [a,b]: f(x) < z }. Nonempty since a in A.
Bounded above and below. Upper bound of b, lower bound of a. Let c = supA. WTS f(c) = z.
Since sup is the smallest upper bound, we know that there exists a sequence of points (a_n) subset A s.t. c - 1/n < a_n <= c. So limit a_n = c. And f(a_n) < z, and the limit must f(c) <= z.

Since c < b and consider b_n s.t. c < b_n <= b such that lim b_n = c. So c is an upper bound for A, so f(b_n) >= z forall n, so b_n not in A. Therefore, lim f(b_n) >= z, i.e. f(c) >= z.

Corollary
If f is a continuous real valued function on [a,b], then f([a,b]) is a closed interval.

Define
A path in S subset Rn from a to b is the image of a continuous function gamma: [0, 1] -> S such that gamma(0) = a and gamma(1) = b
Rotman defines it as a map, rather than an image.

Corollary to IVT
Suppose S subset Rn and f is a continuous real-valued function on S. If there is a path a to b in S, and z in R with f(a) < z < f(b), then there is a point c on the path such that f(c) = z.

f compose gamma takes [0, 1] to R, by IVT exists c in (0, 1) s.t. f(gamma(c)) = z

Connectedness
Subset A of Rn is not connected if there are disjoing open sets U and V s.t. A subset U union V and neither A intersect V or A intersect U are empty. Otherwise, A is connected

Monotone functions
Increasing on interval if f(x) <= f(y) when a < x < y < b
Strictly if f(x) < f(y)
Can only have jump discontinuities

If f is increasing on (a, b) then one sided limits of f exist at each point c in (a, b), and lim_x->c^- f(x) <= f(c) <= lim_x->c^+ f(x)
Reversed for decreasing.

Proof
Consider set F = {f(x) : a < x < c}. Not empty coz of a, bounded above by f(c), and below by f(a)
Let L = sup F <= f(c) (since least upper bound and f(c) is an upper bound)
WTS L is the left limit

Lecture Friday - 8
Let eps > 0 be given. Since L is upper bound, we know that for all eps > 0, exists some point in F with L-eps < f(x_0) < L
Let delta = c - x_0
So if c - x < delta, then |f(x) - L| < eps

Corollary: can only have jump discontinuities
Consider point c. 2 possibilities.
f(c-) = lim_x->c^- f(x) = f(c+), i.e. continuous
f(c-) != f(c+). So jump discontinuity

Corollary: if f is monotone on [a,b], and if range of f intersects every nonempty open interval in [f(a), f(b)], then f continuous
WLOG assume f increasing. Suppose jump at c. f(c-) < f(c+). Then, there is an open set (f(c-), f(c+)) or (f(c-), f(c)) which is not intersected.


Monotone function on [a,b] has at most countably many discontinuities.
WLOG f is increasing. Each discontinuity must be a jump of distance J(x) = f(x+) - f(x-)
if f is discontinuous, then J(x) > 0. There exists k in N s.t. J(x) > 1/k
Let N_k be the number of discontinuities such that J(x) >= 1/k.
N_k * 1/k <= D = f(b) - f(a)
N_k <= kD, i.e. finitely many
Union_k>0 {x : J(x) > 1/k}
So countable

Theorem
Let f be continuous, strictly increasing function on [a, b]. Then f maps [a, b] one to one and onto [f(a), f(b)]. The inverse function f^-1 is also continuous and strictly increasing.


Metric Spaces
Metric on set X is a function rho defined on X x X -> [0, inf) with properties:
rho(x, y) = 0 iff x = y (positive definiteness)
rho(x, y) = rho(y, x) (symmetric)
rho(x, z) + rho(z, y) >= rho(x, y) (triangle inequality)

Metric Space is a set with a metric, denoted (X, rho)

Normed Spaces. ||x||
Let V be a vector space over R. Norm on V is
||*|| taking values [0, inf) s.t.
||x|| = 0 iff x = 0
||dx|| = |d| ||x|| (homogeneous)
||x + y|| <= ||x|| + ||y||

Norm generates a metric. rho(x, y) = ||x - y||
Geodesic: shortest path from x to y on the surface of a sphere
Discrete: 0 if x=y else 1
p-adic: Consider 2.
rho_2(n,n) = 0
rho_2(m,n) = 1/2^d
where d is the largest power of 2 that divides m-n

Hausdorff Metric
K(X). X is closed subset of Rn. K(X) are all nonempty compact subsets of X.
dist(x, A) = inf_{a in A} ||x-a||
d_H (A, B) = max {sup_{a in A} dist(a, B), sup_{b in B} dist(b, A)}

Lecure Monday - 6
Since A is closed, dist(x, A) = 0 iff x in A
If dist d_H (A, B) = 0 then all a in B and all b in A.
Symmetric is easy.
Triangle inequality.
Let A, B, C be compact subsets of X
For a in A, by EVT, exists b in B s.t. ||a - b|| = dist(a, B)
exists c in C, which is closest to b. dist(a, C) <= dist(a, c) <= ||a-b|| + ||b-c|| = dist(a, B) + dist(b, C) <= d_H (A, B) + d_H (B, C)
So
sup_{a in A} dist(a, C) <= d_H (A, B) + d_H (B, C)
Flip roles of a/A and c/C and we have the triangle

B_r(x) of r > 0 about point x is {y in X: rho(x, y) < r}. Denoted B_r^rho (x) when unclear
Subset U is open if for every x in U, there exists r > 0 s.t. B_r(x) subset U
interior of set A, denoted intA is the largest open set in A.

(x_n) converges to x if lim rho(x, x_n) = 0. Closed if contains all limit points. Closure is set of all limit points.

Cauchy if for eps > 0, exists integer N s.t. rho(xi, xj) < eps for all i, j >= N.
Doesn't necessary converge, consider boundary of open sets
Complete if every Cauchy sequence converges
Subsets of complete metric spaces are complete iff closed.

For discrete metric, any convergence sequence must eventually become constant, otherwise, it will have value 1.

2-adic. B_{2^-d} (n) = {m in Z : m === n mod 2^d}
Let m = n + 2^d k
rho(m, n) = 1/2^d
So this is a closed ball

Consider (2^n), converges to 0. rho(2^n, 0) = 1/2^n = 0

Is this metric space complete? Not complete.

f from (X, rho) to (Y, sigma) is continuous if for every x_0 in X and eps > 0, exists delta > 0 s.t. sigma(f(x), f(x_0)) < eps whenever rho(x, x_0) < delta.
The following are equivalent:
- f continuous on X
- Sequential criterion: for all sequences (x_n) with lim x_n = a in X, we have lim f(x_n) = f(a)
- Topological criterion: f^{-1}(U) is open in X for every open set U in Y.

Let C_b(X, R^m) be the set of all bounded continuous functions f: X -> R^m.
Define sup norm as ||f||_inf = sup_{x in X} ||f(x)||, so its a metric
So (C_b(X, R^m), sup norm) is a metric space

Theorem
The space C_b(X, R^m) with sup norm is complete metric space

K is compact in Rn when every sequence has a convergent subsequence
This is not the topological definition


A collection of open sets {U_a : a in A} in X is called an open subcover of Y subset X if Y subset Union of all U_a.
A subcover is a subset of U_a's that is still a cover of Y. It is a finite subcover if B is finite

Finite Intersection Property
Collection of closed sets {C_a : a in A} has the finite intersection property if every finite subcollection has nonempty intersection

Example: {[n, n+1] for n in N} does not have this property, say for example [0,1] and [2,3]

Metric Space X is compact if every open cover of X has a finite subcover.
X is sequentially compact if every sequecnce of points in X has a convergent subsequence.
X is totally bounded if for all eps > 0, exists finitely many points x_[k] in X s.t. {B_e(x_i) : 1 <= i <= k} is an open cover

Borel Lebesgue Theorem
For metric space X, these are equivalent
1. X is compact (every open cover of X has a finite subcover)
2. Every collection of closed subsets of X with finite intersection property has nonempty intersection
3. X is sequentially compact
4. X is complete and totally bounded

Let X be a metric space that is complete and bounded. Is it compact? No. Bounded is not a topological property

Proof
1. => 2.
Let X be compact. WTS 2.
If A is open in X, then A^c is closed. And the opposite as well.
Let {C_a : a in A} be a collection of closed sets. Suppose intersection of all C_a = empty
Since X is compact, consider U_a = C_a^c open sets. Union of all the U_a = Union (X - C_a) = X - intersection C_a = X
By de morgans law
So Union U_a = X
{U_a : a in A} is an open cover. So this must have a finite subcover. U_[n]
Intersection of C_[n] = intersection (X - U_[n])
= X - union U_i = empty
So {C_d: d in A} does not have finite intersection property.

Means 2. is the same as 1.


Lecture Tuesday 8
WTS 2 => 3
WTS X is sequentially compact. Let (x_i) be a sequence in X.
Define a collection of closed sets
C_1 = closure of {x1, x2, x3, ...}
C_2 = closure of {x2, x3, ...}
C_n = closure of {xi, i >= n}
Do they have finite intersection property? Yes, if we take a finite number of sets, take max and then intersection is not empty, i.e x_{max{n_i}} is in all of em
We can say the intersection of all this collection C_n for all n is nonempty, containing x

WTS exists subsequence of points (x_i) that converge to x
Can do Bolzano Weistrass with balls of radius 1/k around x.


WTS 3 => 4
Assume X is sequentially compact. WTS X is complete and totally bounded
a. Let (x_i) be a cauchy sequence in X. So there exists a convergent subsequence x_i_k -> x
Given eps > 0, exists N, s.t. i, j >= N. Choose such that
rho(x_i, x_j) < eps/2
Also know there exists n_k > N s.t.
rho(x, x_n_k) < eps/2
For all i >= n_k, we have:
rho(x, x_i) <= rho(x, x_n_k) + rho(x_n_k, x_i) < eps/2 + eps/2 < eps

b. WTS totally bounded. Suppose no. I.e. exists epsilon > 0 s.t. no finite collection of eps-balls covers X.
x1 in X, its epsilon ball doesnt cover X. So there exists x2 in X outside B_eps(x_1). Also doesn't cover. Keep going. xk in X not in the union of all previous balls.
So we have a sequence (x_k), but with no convergent subsequence, since all points are are at least 2eps apart from each other
So contradiction and we done

WTS 4 => 1
Assume X complete and totally bounded.
Note: given integer k >= 1, we can find a finite set X_k s.t. union_{x in X_k} of B_{1/k} (x)
I.e. X_1 is a set of n_1 points with radius 1 s.t. the union is X
X_2 is set of n_2 points with radius 1/2 s.t. ....

Suppose X not compact. Exists an open cover of X with no finite subcover.
pi = {U_x : x in A}
Construct sequence of points (y_k)

Consider the set X_1, and pts x in X_1
Consider closed B_1(x), for all x in X_1
Claim that one of these balls has no finite subcover. Otherwise, we can take finite union of all balls to get a finite subcover of X_1
Call the center of that ball y_1.

Now consider X_2, and pts x in X_2
All of X is covered so so is the ball y_1. Claim that the intersection of one of these balls with Ball y_1 has no finite subcover. Otherwise ball of y_1 would have finite subcover

Choose y_k in this way. This is a cauchy sequence. Let k, j in N, with k >= j. We know that the intersection of balls up to k is nonempty, otherwise, there is finite subcover
Let x be in this intersection.
Then, x in the intersection of the closure of the balls k and j. By triangle inequality, rho(yj, yk) <= rho(yj, x) + rho(x, yk) <= 1/j + 1/k

Take N > 2/eps by archimedean. Now we have cauchy sequence of balls, since space is complete, y_k converges to some point y in X.

X has an open cover. We can find V in pi s.t. y in V. V is open, so there is a ball around y s.t. it is contained within V.

Choose k > 2/eps, s.t. rho(y_k, y) < eps/2
1/k < eps/2
So if we take the intersection of all the closed balls around y_i up to k, that is a subset of y_k closed ball, which is a subset of B_eps(y) subset V
So there is a finite subcover and we have our contradiction.


Friday 9
if f is a continuous map between metric spaces, then if C is compact, f(C) is compact as well
(Note: does not necessarily map open sets to open sets or closed sets to closed sets)

Proof
f: C -> Y
Assume C is compact, WTS f(C) is compact, i.e. every open cover has a finite subcover

Let pi = {U_a : a in A} be an open cover of f(C).
Use topological criterion for continuity
Since f continuous, we know that f^{-1}(U_a) is open.
Let V_a = f^{-1}(U_a)
Consider B = {V_a : a in A}, an open cover of C.
Since C is compact, B must have a finite subcover V_[n]
So C subset union of V_a's
So f(C) subset union f(V_[n]) = union U_[n]
So f(C) has a finite subcover and is therefore compact.


Limits of sequences of functions
Let (f_k) be a sequence of functions from S subset Rn -> Rm.
(f_k) converges pointwise to a function f if
lim f_k(x) = f(x) for all x in S.

Examples
f_n(x) = (x^2 + nx)/n
lim_n (x^2 + nx)/n = x

f_k(x) =
k^2x if 0 <= x <= 1/k
k^2 (2/k - x) if 1/k <= x <= 2/k
0 if 2/k <= x <= 1

This is the triangle looking thing with peak that gets closer and closer to 0
Pointwise limit is 0.

Consider g_n(x) = x^n on [0,1]
g_n(x) approaches g(x) = 1 if x = 1 and 0 otherwise, not continuous

Uniform Convergence
For every eps > 0, exists N s.t. for all x in S and k >= N, ||f_k(x) - f(x)|| < eps
So fixed N for all x.
This implies pointwise convergence as well

Let K be a compact subset of Rn. Define norm on the space C(K) of all real valued continuous functions on K by
||f||_inf = sup_{x in K} |f(x)|

When S is not compact, there are unbounded functions, but we only consider subset C_b(S).The continuous bounded functions from S to R. Or evern C_b(S, Rm).
||f||_inf = sup_{x in S} ||f(x)||_2
This makes the subspace of C_b(S, Rm) into a metric space. I.e. we have a metric over a space of continuous and bounded functions

Theorem
Given S subset Rn and sequence of continuous functions (f_k) in C(S, Rm)
(f_k) converges uniformly to f iff f_k - f in C_b(S, Rm), i.e. are bounded and continuous for k sufficiently large
AND lim_{k->inf} ||f_k - f||_inf = 0

Proof
Let eps > 0. uniform convergence means exists N in N s.t. for all k >= N, and x in S,
||f_k - f||_2 < eps
This happens iff
sup_{x in S} ||f_k - f||_2 < eps
iff
||f_k - f||_inf < eps
iff
lim_k ||f_k - f||_inf = 0

Consider
f_n(x) = 1/n sin(nx) on [0, pi]
We can see that the pointwise limit is 0
Is it uniform convergence? Yes
||f_n - 0||_inf = ||f_n||_inf = sup_{x in [0, pi]} 1/n |sin(nx)| = 1/n -> 0

Let (f_k) be a sequence of cont funcs mapping S -> Rm uniformly converging to f. Then f is continuous.

Proof
WTS f cont. i.e. f(x) is continuous at each x in S
Let eps > 0. WTS exists delta s.t. ||f(x) - f(a)|| < eps whenever ||x-a|| < delta
||f(x) - f(a)|| <= ||f(x) - f_k(x)|| + ||f_k(x) - f_k(a)|| + ||f_k(a) - f(a)||
WTS <= eps/3 + eps/3 + eps/3
Last term is <eps/3 by uniform convergence, since exists N s.t. for all k >= N, ||f_k(x) - f(x)|| < eps/3.
Fix N.
||f(x) - f(a)|| <= ||f(x) - f_N(x)|| + ||f_N(x) - f_N(a)|| + ||f_N(a) - f(a)||
<= 2eps/3 + ||f_N(x) - f_N(a)||
which also goes to eps/3 due to continuity of f_N
<= eps
So done.

Monday 7
Completeness Theorem for C(K, Rm)
If K is a compact set and C(K, Rm) the space of all continuous Rm valued functions on K with the sup norm is complete

||f||_inf = sup_{x in K} f(x)

WTS all cauchy sequences (f_k) in C(K, Rm) converges to f(x) in C(K, Rm).
Where cauchy means

Uniformly Cauchy
Let (f_k) in C(K, Rm) be cauchy, i.e. let eps > 0 be given. Exists N in N s.t.
||f_k - f_l||_inf < eps for all k, l >= N

WTS f_k -> f. Fix x in K, consider ||f_k(x) - f_l(x)||_2 <= ||f_k - f_l||_inf < eps
for all k, l >= N
i.e. once we fix x, (f_k(x)) is cauchy in the space Rm, which is complete. So f_k(x) -> f(x) in Rm.
So our f should be the pointwise limits of f_k

WTS f_k(x) -> f(x) uniformly, and therefore is continuous.
||f(x) - f_m(x)|| = lim_n ||f_n(x) - f_m(x)||
For some large N, we have ||f_n(x) - f_m(x)|| < eps/2 for all m, n, so
||f(x) - f_m(x)|| <= eps/2 < eps

Theorem
Let (f_n) be a sequence of cont funcs on closed interval [a, b] converging uniformly to f(x). Fix c in [a, b]. Then functions F_n(x) = int_c^x f_n(t) dt for n >= 1 converges uniformly on [a, b] to the function F(x) = int_c^x f(t) dt.

Proof
Let eps > 0. WTS |F_n(x) - F(x)| < eps for n >= N for some N in N.
|F_n(x) - F(x)| = |int_c^x (f_n(t - f(t)) dt|
<= int_c^x |f_n(t) - f(t)| dt
<= int_c^x ||f_n - f||_inf dt
<= (b-a) ||f_n - f||_inf
So
||F_n - F||_inf <= (b-a) ||f_n - f||_inf
lim_n ||F_n - F||_inf <= (b-a) lim_n ||f_n - f||_inf = 0
So F_n -> F uniformly.

Corollary
Suppose (f_n) is sequence of cont diff funcs on [a,b] s.t. (F_n') converges uniformly to g. And exists c in [a,b] s.t. lim_n f_n(c) = gamma exists. Then (f_n) converges uniformly to a diffable func f w/ f(c) = gamma and f' = g.

Proof
By fundamental theorem of calculus
f_n(x) = f_n(c) + int_c^x f_n'(t) dt
By the theorem above, let F_n = int_c^x f_n'(t)dt -> F(x) = int_c^x g(t)dt uniformly
lim_n ||f_n - (gamma + F)||_inf <= lim_n (||f_n(c) - gamma|| + ||F_n - F||_inf) = 0


Let f(x,t) be a cont func on [a,b]x[c,d]. Define F(x) = int_c^d f(x,t)dt. Then F is continuous on [a,b].

Leibniz's Rule
Let f(x,t) and d/dx f(x,t) be cont funcs on [a,b]x[c,d]. Then func F(x) on [a,b] given by F(x) = int_c^d f(x,t)dt is diffablea dna F'(x) = int_c^d d/dx f(x,t) dt
i.e. integration and differentiation is swappable

Series of functions
Convergence might depend on x. Convergence is conververgence of a sequence of partial sums
2 different types, pointwise and uniform

sum_n sin(nx)/n^2
WTS sequence of partial sums is cauchy and therefore converges. Consider
|sum_n^k f_n(x) - sum_n^l f_n(x)| = |sum_l+1^k f_n(x)|
<= sum_l+1^k |f_n(x)| by triangle
= sum_l+1^k |sin nx|/n^2
<= sum_l+1^k 1/n^2
which converges, i.e. can be made aribtrarily small

So this sequence of partial sums is uniformly cauchy
So this sequence of partial sums converges uniformly

Let f_n = chi_(0, 1/n) on [0, 1]. This series converges
S_n = chi_(0,1) + chi_(0,1/2) + ... + chi_(0,1/n)

|sum^k f_n(x) - sum^l f_n(x)| >= f_{l+1}(x) = l for all x in (0, 1/l+1)
So no uniform convergence is possible

However, sum_k^inf f_k(x) = n for 1/n+1 <= x < 1/n
So there is pointwise convergence

Power series: sum_n a_n x^n
e.g. Taylor series

sum_n x^n/n! = e^x
Converges pointwise, by ratio test
lim_n x/n = 0 < 1
So pointwise convergence for all x in R

Does it converge uniformly? on interval [-R, R]
i.e. |x^n / n!| <= R^n / n!
This converges so it looks like uniform convergence

Theorems
Let (f_k) be sequence of cont funcs. If sum_k f_k(x) converges uniformly, then it is also continuous.

Series of funcs converges uniformly iff it is uniformly cauchy

Tuesday 9

Weierstrass M-Test
Suppose a_k(x) is a sequence of funcs S -> Rm. (M_k) is a sequence of real numbers, and there is N s.t. for all k >= N and all x in S,
||a_k||_inf <= M_k

If series M_k converges, then the series a_k(x) converges uniformly on S.

Proof
We know that for each x in S, the sequence (a_k(x)) has
sum_k ||a_k(x)|| <= sum_k ||a_k||_inf
Starting from N, we can dominate it with M_k
<= sum_{k=1}^{N-1} ||a_k||_inf + sum_{k=N}^inf ||a_k||_inf
<= sum_{k=1}^{N-1} ||a_k||_inf + sum_{k=N}^inf M_k
< inf
Since the first term is a finite sum and series M_k converges

Now, we know there is pointwise convergence to the above and we can define
f(x) = sum_k a_k(x)

WTS uniform convergence, i.e. for sufficiently large l
||f(x) - sum_{k=1}^l a_k(x)|| is small
with l independent of x

||f(x) - sum_{k=1}^l a_k(x)|| = ||sum_{k=l+1}^inf a_k(x)||
<= sum_{k=l+1}^inf ||a_k(x)|| <= sum_{k=l+1}^inf ||a_k||_inf
<= sum_{k=l+1}^inf M_k
So lim_l ||f - sum_{k=1}^l a_k||_inf <= lim_l sum_{k=l+1}^inf M_k = 0
so uniform convergence

sum_n x^n/n!. Claim converges uniformly on interval [-A, A]
|x^n/n!| <= A^n/n!
Consider a corresponding series of numbers
sum_n A^n / n!
By ratio test
lim_n A^{n+1} / A^n * n!/(n+1)!
= lim_n A/n = 0 < 1
So converges
By Weistrass-M test, know it converges uniformly on interval [-A, A]

sum_n (-x^2)^n
For |x| < 1 converges, for |x| > 1 diverges, what if x = +- 1
x=1 diverges and so does x = -1
So converges on (-1, 1), and
sum_n (-x^2)^n = 1/(1+x^2)

Convergence on (-1,1) is not uniform
Consider [-r, r] for r < 1
sup_{|x|<=r} |(-x^2)^n| = r^{2n}
sum_n r^{2n} = 1/(1-r^2)
So series converges uniformly on [-r, r] by weierstrass M-test

Care about uniform convergence since we want to know that the limit of function is continuous

Let f(x) = arctan x. Find taylor series expansion

Continuous Function that is nowhere differentiable
Weierstrass function
Let f(x) = sum_k 2^{-l} cos(10^k pi x)

First show continuous
Let f_k(x) = cos(10^k pi x) / 2^k
||f_k(x)||_inf = sup_{x in R} ||f_k(x)||_2 <= 1/2^k
We can see that the period of cos(10^k pi x) gets smaller with larger k

if we look at sum_k 1/2^k, it converges to 1
Now, by the weierstrass M-test, this means that f_k(x) converges uniformly.
And therefore to a continuous function.

Now WTS that sum_k f_k(x) = f is nowhere differentiable
Let x in R, x = x_0.x_1x_2x_3... decimal expansion
Construct sequence of points z_n -> x s.t.
|f(z_n) - f(x)| / |z_n - x| -> inf, i.e. there is a corner at that point

By definition
f'(x) = lim_{h -> 0} (f(x+h) - f(x)) / h

For each n in N, construct pair of points y_0, y_1 and take z_n to be one of those
Want y_0 <= x <= y_1

Choose y_0 = x_0.x_1x_2x_3...x_n
and y_1 = x_0.x_1x_2x_3...(x_n + 1)

What is |f(y_0) - f(y_1)|?
10^n pi y_0 = x_0x_1...x_n pi (integer multiple of pi)
10^n pi y_1 = x_0x_1...(x_n + 1) pi (also integer multiple of pi)

Friday 10

Case 1: k = n. Then f_k(y_0) - f_k(y_1) = 2/2^n = 1/2^{n-1}
Case 2: k > n. Then f_k(y_0) = x_0...x_n00...000 pi (even multiple) and same with y_1, so f_k(y_0) - f_k(y_1) = 1-1 = 0
Case 3: k < n. Want to use mean value theorem between [y_0, y_1].
|f_k(y0) - f_k(y1)| = |f_k'(c)||y_0 - y_1| <= ||f'_k||_inf |y0 - y1|

f'k(x) = -10^k / 2^k pi sin(10^k pi x)
So sup norm is 10^k / 2^k pi
|f_k(y0) - f_k(y1)| <= 2^{-n} pi 5^{k-n}


Hadamard's Theorem
Given a power series sum_n a_n x^n, there is a R > 0 (maybe inf) s.t. the series converges for all x with |x| < R and diverges for all |x| > R. This is the radius of convergence

The series converges uniformly for all closed intervals [a,b] within (-R, R). And if a = limsup_n |a_n|^{1/n}, then
R = inf if a = 0
R = 0 if a = inf
R = 1/a if a in (0, inf)

Proof
sum_n an x^n. Use nth root test
limsup_n (a_n x^n)^{1/n} = limsup_n |x| |a_n|^{1/n} = x limsup_n |a_n|^{1/n} = |x| a
a=0 => |x| a < 1 so converges everywhere, i.e. R = inf
a=inf => |x| a > 1 so converges nowhere except x = 0
Otherwise, series converges if x < 1/a and diverges if x > 1/a
If equality, we do not know.

Claim that this converges uniformly on each interval [a,b] subset (-R, R).
Proof
Exists c s.t. [a, b] subset [-c, c], with c < R. If x in [-c, c], then
|a_n x^n| <= |a_n| c^n
We know this series of real numbers converges by root test. So the original series converges uniformly, by Weierstrass M-test.

Monday 1
sum_n x^n / 2^n n^2
Ratio test is equivalent to n-th root, so
lim_n | a_{n+1}/a_n | = lim_n (n/n+1)^2 |x|/2 = |x|/2 < 1
So radius of convergence is 2. Converges on (-2, 2). And diverges on (-inf, -2) union (2, inf)
Edge points
x = -2, sum_n (-1)^n/n^2 which converges
x = 2, sum_n 1/n^2 which converges as well
Interval of convergence is [-2, 2]

sum_n x^n / 2^n n has interval of convergence [-2, 2)

Term by Term ops
If sum_n a_n x^n has radius of convergence R, then
sum_n n a_n x^{n-1} also has radius R, and the sum is differentiable on (-R, R) for any x in there.

Same with integrals

Proof
sum_n n a_n x^{n-1} has the same radius as x times it
Using hadamards theorem
limsup_n |n a_n|^{1/n} = lim_n n^{1/n} limsup |a_n|^{1/n}
= limsup |a_n|^{1/n} = 1/R
so the radius is also R

The partial sums of the diffenentiated one on [-a, a] converge uniformly

Space of Functions
Sup norm is defined for either cont bounded functions or cont functions from compact sets
Let F subset C(K) where K is compact set of Rn.
Compact if every sequence (f_n) of functions of F has a subsequence (f_n_i) that converges uniformly to f in F

Suppose F compact, then it is closed, and also bounded. By Heine Borel proof doesnt depend on euclidean spaces in this direction.
But F being closed and bounded does not mean compact!!

Example
F = {f_n(x) = x^n, n >= 1}, with f_n : [0,1] -> R

For some family of functions F taking S to Rm
it is equicontinuous at point a if for eps > 0, exists delta > 0 s.t. for all f in F,
||x-a|| < delta implies ||f(x) - f(a)|| < eps

equicontinuous on a set S if equicontinuous at every point S.
uniformly so if the delta is fixed for all points S.

Let K be compact subset of Rn. Compact subset F of C(K, Rm) is equicontinuous




