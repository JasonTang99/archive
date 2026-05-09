---
course: "MAT315"
title: "MAT315 - Notes"
tags: [undergrad, notes]
---

a = bq + r, 0 <= r < b
a | b <=> a = bk
div(a) = {d in N s.t. d | a}
div(0) = N, div(12) = {1, 2, 3, 4, 6, 12}

If d | a, then a = dk, |a| = |d||k| => d <= |a|, i.e. all divisors of a are smaller than a

If not a,b both zero
comdiv(a, b) = {d in N s.t. d | a and d | b} subset N
By above, comdiv(a, b) = div(a) intersect div(b) <= max{|a|, |b|}
By WOP, has greatest element and call this greatest common divisor GCD

Note gcd(0, b) = |b|
assume b > 0
compute gcd(a,b)
a = qb + r
comdiv(a, b) = comdiv(b, r)
repeat until r is 0

if a = qb + r
then aZ + bZ = bZ + rZ

where aZ = {ak, k in Z}
and aZ + bZ = {au + bv, u,v in Z}

aZ + bZ = gcd(a,b)Z

Solve Back Algorithm: go from end of Euclid's algorithm and replace the smaller number with the previous formula rearranged

Coprime if gcd(a,b) = 1

gcd(a1, a2, a3, ..., an) = greatest element of comdiv(a1, ..., an)

The set is coprime if gcd(a1, ..., an) = 1
Set can also be pairwise (or mutually) coprime

If gcd(a, b) = d, gcd(ma, mb) = md and gcd(a/d, b/d) = 1
Proof
aZ + bZ = dZ, i.e. d is the least element of (aZ + bZ) intersect N
maZ + mbZ = m(aZ + bZ). GCD is smallest element of m(aZ + bZ) intersect N = md

Suppose gcd(a,b) = 1.
1. If a|c and b|c, then ab|c
Proof: coprime so
1 = au + bv for some int u, v
c = cau + cbv
c = (bf)au + (ae)bv, since a|c and b|c
c = ab(fu + ev) so ab|c

2. If a|bc, then a|c
1 = au + bv
c = cau + cbv
c = acu + aev, since a|bc
c = a(cu + ev) so a|c

Linear Diophantine Equations
79x + 21y = 12
requires x, y to be integers
gcd(79, 21) = 1, and 1 = 4*79 - 15*21
so 12 = (12*4) 79 - (12*15) 21

Jan 18
LCMs
if either a or b are 0, then lcm = 0, assume otherwise
So commult(a,b) intersect N is not empty

Theorem
Assume a,b > 0, then lcm(a,b) = ab/d
Proof
a=de, b=df
ab = d^2 ef
ab/d = def (which is a multiple of a) = edf (which is a multiple of b)
so ab/d in commult(a,b)
WTS its the least element. Suppose c is commult(a,b) intersect N. We will show that it is a multiple of ab/d (check if def|c)
d = gcd(a,b) = au + bv
c/def = dc/dedf = c(au+bv)/ab = cu/b + cv/a
Since b|c and a|c, we know that both these are integers, therefore, def|c
Therefore C (where C = commult(a,b) intersect N) subset ab/d Z
Also know ab/d in C (from above), so abn/d in C as well, i.e. ab/d N subset C
So C = ab/d Z intersect N

ax + by = c, where x, y in integers

Theorem
1. it only has a solution if d = gcd(a,b) and d|c
2. If d|c and c = ax_0 + by_0 is one solution, then
x = x_0 + b/d n
y = y_0 - a/d n
for all n in Z, gives all solutions

Proof
ax + by = aZ + bZ = dZ
So if c can be made from ax + by, then d|c

If c = de = eau + ebv = a(eu) + b(ev), i.e. x = eu and y = ev solve this
d = au + bv (Bezout Equality)


2.
l = ab/d = lcm(a,b)
ax_0 + by_0 = c (some other solution) = ax + by
a(x_0 - x) = b(y - y_0) (this can be written as both a multiple of a and b, so its a common multiple of a,b)
a(x_0 - x) = ln for some n in Z
ax = ax_0 - ln
x = x_0 - l/a n = x_0 - ab/d * 1/a n = x_0 - b/d n
Similarly
y = y_0 + a/d n

Primes
p is prime is an integer p > 1 with div(p) = {1, p}

Fundamental Theorem of Arithmetic
Every n > 1 has a unique factorization as a product of powers of prime numbers

Proof
Let P(n) state that n has a factorization into prmes

P(2): 2 = prime so done

Assume P(2), ..., P(n-1), WTS P(n)
If n is a prime, we can write it as n = n
Else, we can write n = ab where 1 < a,b < n, so by complete induction we can multiple both a and b factorizations together, we also get a prime factorization for n

WTS Unique
Assume 2 factorizations
n = p1^a1...pn^an = q1^b1...qs^bs

Let U(n) say that n has a unique factorization
p1 | n, so by our coprime thing p|ab => p|a or p|b, we know that p1 must divide some qi (so p1 = qi coz qi is prime)

Theorem: Infinite primes
Suppose exists {p1, ..., pn} of all primes,
n = p1...pn + 1 = q1^a1...qr^ar by FTA
q1 | n
claim q1 not in list, since if q1 = pj, then p1 | M and p1 | M-1, which doesnt work

Jan 20
Proof of unique prime factorization
Assume
n = p1^a1...pr^ar = q1^b1 ... qs^bs
p1|n. So it divides some qi. Since prime and p1 != 1, p1 = qi
Repeat
so {p1, ..., pr} subset {q1, ..., qs}
By symmetry, repeat and they must be equal

n = p1^a1...pr^ar = p1^b1...pr^br
wts ai = bi, suppose not ai > bi wlog
divide both sides by pi^bi, so pi|term without pi, so contradiction

Theorem
If m is not a perfect square, m > 1, then sqrt(m) is irrational
Suppose not, sqrt(m) = a/b
i.e. bsqrt(m) = a
b^2m = a^2
prime factorize
(p1^2b1...pr^2br)m = p1^2a1...pr^2ar
m = q1^c1...qs^cs
Since LHS = RHS, we know that the prime exponents for each prime must equal, meaning that for all c1..cs must be even numbers, i.e. m is a perfect square

Primes
How fast do they grow?
Are there patterns? Formula?
Gaps between primes?

Formula
Is 2^m + 1 a prime? 3, 5, 9?, 17,
If 2^m + 1 is a prime, then m = 2^r
f(t) = t^q + 1, where q is odd
then f(-1) = (-1)^q + 1 = 0, so
f(t) = (t-1)(t^q + 1)/(t-1) = (t-1) E_q(t)
where E_q(t) is a poly of degree q-1

Suppose m = 2^r * q and 2^m + 1 is prime
2^{2^r q} + 1 = (2^r)^q + 1


Mersenne primes
a^m - 1 = prime?
if a^m - 1 is prime, then a=2 and m is prime
Mersenne numbers 2^p - 1, where p is prime.

Jan 22
f(t) = t^m - 1 = (t-1) (t^{m-1} + ... + t + 1)
f(1) = 0, so (t-1) | f(t)

a^m - 1 = (a-1) (a^{m-1} + ... + a + 1) is prime?
Require a-1 = 1, a=2, and the second term to be prime
Suppose m = rs (not prime).
t^m - 1 = t^rs - 1 = (t^r)^s - 1 = (t^r - 1) (t^r(s-1) + ... + t^r + 1)
2^rs - 1 = (2^r - 1) (2^r(s-1) ... 2^r + 1)
if r > 1, then the entire thing is not prime. So m must be a prime

Zeckendorf's Theorem: every m in N has a unique expression as a sum of non-consecutive fibonacci numbers:
n = sum_{i=1}^r F_{c_i}
where c_i >= 2, c_{i+1} > c_i + 1 (non consecutive)

Additive version of fundamental theorem of arithmetic
Much easier as well

Just look for the next smallest fib number less than n

Proof
Complete induction. n=1, n=2 is trivial
wts n
if n is fib F_c, then F_c is it, done.
otherwise, F_{c} < n < F_{c+1}, where F_c is the next smallest fib
m = n - F_c < n so m = sum_i=1^r F_c_i from inductive hypo
So n = F_c + sum_{i = 1}^r F_c_i
Need to make sure c > c_r + 1 (i.e. non consecutive)
Know that F_c + F_c_r <= n < F_{c+1}
F_c_r < F_{c+1} - F_c = F_{c-1}
So c_r < c - 1

Uniqueness.
S = {c_i}_{i=1}^r, indicies for Z-decomp
and sum S = sum_{i=1}^r F_c_i
Allow S = emptyset, define sum empty = 0

F_S = F_{c_r} where c_r = max S
F_{S + 1} = F_{c_r + 1}
F_{S - 1} = F_{c_r - 1}

Lemma: (i) sum S = 0 iff S = empty
(ii) sum S < F_{S+1}

Proof (ii)
induction on |S|
|S| = 1, then sum S = F_c < F_{c+1}
Let S' = S - {c_r}. F_S' < F_{S-1} (coz nonconsecutive)
sum S = sum S' + F_S < F_{S' + 1} + F_S <= F_{S + 1}


Jan 25
Define pi(x) = |{p_n | p_n <= x}|, i.e. number of primes less than or equal to x

Proposition: p_n <= 2^{2^{n-1}} for n >= 1
n = 1, p_1 = 2 = 2^2^0 = 2 so true
n = 2, p_2 = 3 <= 4
Complete induction. For all 1 <= m <= n, p_m <= 2^2^{m-1}. WTS n+1
Consider M = p_1...p_n + 1, i.e. euclids prime proof thing. There exists p not in p_1...p_n that divides M, must be larger than all other ones since we are counting upwards.
So p_{n+1} <= p <= M, so
p_{n+1} <= p1...pn + 1 = M
By complete induction
p_{n+1} <= 2^2^0 * 2^2^1 * ... * 2^2^{n-1} + 1
= 2^{2^n - 1} + 1
= 1/2 2^{2^n} + 1
<= 2^2^n

Corollary
pi(x) >= [log_2 log_2 (x)] + 1
where [] means integer part (floor)

Suppose 2^2^{n-1} <= x < 2^2^n
log_2 log_2 it
n-1 <= log_2 log_2 x < n
Floor it
n = [log_2 log_2 x] + 1

since p_n <= 2^2^{n-1}, pi(x) >= n
So pi(x) >= [log_2 log_2 (x)] + 1

Prime number Theorem
x in R, f(x), g(x)
say f(x) asymptotic to g(x) if f(x)/g(x) -> 1 as x -> inf
Does not say that f(x) - g(x) -> 0

PNT
pi(x) ~ x/lnx
How big is the error term pi(x)
Basically primes are getting sparser

li(x) = int_0^x 1/lnt dt
improper at the lower endpoint
Li(x) = int_2^x 1/lnt dt

Li(x) ~ x/lnx (by l'Hopitals)
PNT: pi(x) ~ li(x) (by transitivity)
li(x) - pi(x) = Err(x) > 0 and growing slowly
In fact, sometimes pi(x) > li(x), happens infinitely often
Smallest x where this happens is ~ 10^316

Riemann hypothesis
Err(x) = O(x e^{-a sqrt{logx}}) = O(sqrt(x) logx)

Jan 27
PNT says
pi(x) ~ x/logx ~ li(x)
li(x) - pi(x) = eps(x), error in PNT.
claimed that eps(x) = O(sqrt(x) logx) RH

Factorization
n = p1^a1...pr^ar
Try dividing by everything smaller

Lemma
If n is not prime, then n has a prime factor <= sqrt(n)
Proof
Take smallest prime factor of n, call it p.
n = p*q..., q is another prime >= p
n >= pq >= p^2
sqrt(n) >= p

This says we only need sqrt(n) tries to find a prime factor, i.e. pi(sqrt(n)) ~ 2sqrt(n) / logn
Grows pretty fast compared to digit count

Primality test:
for all p <= sqrt(n), p nmid n => n is prime

Fermat factorization
if we can write n = a^2 - b^2, for a,b > 0
n = (a+b)(a-b), repeat

Take [sqrt(n)] + 1 = m > sqrt(n)
Take m^2 - n, is it perfect square?
Increase to (m+k)^2 - n is an integer?


Jan 29
Congruences

Theorem: Infinite primes of the form p = 4k + 3
For p neq 2, only possible for
p = 1 mod 4
p = 3 mod 4

multiplication mod 4, multiply the prev mods and mod it again
Suppose not, p1, ..., pr with pi = 3 mod 4
Let M = 4p1...pr - 1 > 1
M has a prime factor q FTA, q neq 2 since M is odd, and pi !| M
q must be 1 mod 4, for any prime factor of M
M = q1^a1...qk^ak
by mod multiplication, means M = 1 mod 4, but M is 3 mod 4
so this is false

Definition
a = b mod n iff
n | a - b iff
a - b = nk iff
a = nk + b iff
b = a - nk

Facts:
(i) a = a mod n
(ii) a = b mod n, means b = a mod n
(iii) a = b mod n, and b = c mod n, then a = c mod n
i.e. congruence is an equivalence relation on Z

Definition
[a]_n = {b s.t. b = a mod n} = a + nZ subset Z
Congruence classes/Residue classes

Note [0]_3 = [9]_3, i.e. not unique
But every congruence representation can be written modulo n
[0]_n, [1]_n, ..., [n-1]_n makes up all integers
Called the complete set of residues mod n
Z/nZ = set of congruence classes mod n (the set above)
|Z/nZ| = n

Definitions
[a]_n + [b]_n = [a+b]_n
[a]_n [b]_n = [ab]_n

Must check that its well defined.

Feb 1
Linear Congruences
[a]_n x = [b]_n
ax == b mod n
n | ax - b
ax - b = cn
b = ax - cn
b = ax + ny
a, n and b are given
aZ + nZ = gcd(a,n)Z = dZ
so b better be in dZ, otherwise no solutions
then d = au + nv by Euclid
b = dk, b = dk = auk + nvk
Get rid of second term and we have our x_0 = uk
Note: since d|n and d|a, we can write an/d = dln/d = ln == 0(n)
so a(x_0 + n/d t) == b(n)
Claim x_0 + n/d t with 0 <= t < d gives all solutions

Suppose x1 is another solution
ax1 == b(n)
ax0 == b(n)
a(x1-x0) == 0(n)
n | a(x1-x0)
n/d | a/d (x1-x0)
gcd(a/d, n/d) = 1, relatively prime, so
n/d | x1-x0
x1-x0 = n/d t
x1 = x0 + n/d t

WTS unique
[x0 + n/d t]_n = [x0 + n/d t']_n
x0 + n/d t == x0 + n/d t' (n)
n/d(t - t') == 0 (n)
n/d (t-t') = nk = n/d dk
t-t' = dk
d | t-t'
t == t'(d)
So within 0 <= t < d, uniqueness

Example
45x == b(905)
gcd(45, 905) = 5 = -20(45) + 905
if 5 not | b, then no solutions
let b = 15, has 5 solutions since d = 5
5 = 45(-20) + 905
15 = 45(-20) + 905(3)
15 == 45(-60) mod 905
x = -60, equivalent x = 905 - 60 = 845
all solutions x_0 + 905/5 t with t = 0, 1, 2, 3, 4

Special case:
ax == 1(n)
[x]_n = [a]_n^-1, the inverse
[a]_n[x]_n = [1]_n
if gcd(a,n) > 1, then no solutions
otherwise, there exists a unique solution (congruence class)
3x == 1(11)
1 = 4(3) - 11
[3]^-1_11 = [4]_11

3x == 1(14) has solution
2x == 1(14) has no solution

Suppose n = n1n2, where gcd(n1, n2) = 1
if a == b(n), ie. n | a-b and n1n2 | a-b, so we have
n1 | a-b, a == b(n1)
n2 | a-b, a == b(n2)
coz relatively prime

Suppose ax1 == b(n1) and ax2 == b(n2)
i.e. we are given x1 and x2 and now want to find x

Chinese Remainder Theorem
n1, n2, ..., nr
gcd(ni, nj) = 1 for all. Pairwise relatively prime
Want an x mod n = n1n2...nr such that
x == x1 (n1)
x == x2 (n2)
...
Then there is unique x mod n such that this holds

Example
n = 6 = 3 * 2
x == 1(3)
x == 0(2)
x = 4 works

Algorithm
Method of switches
n = n1n2...nr
Want to solve
x == a1 (n1)
...
x == ar (nr)

Trick
construct switches s1, ..., sr
s1 == 1 (n1)
s1 == 0 (n2)
...
s1 == 0 (nr)
similarly
s2 == 0 (n1)
s2 == 1 (n2)
...

Given these, take
x = a1 s1 + ... + ar sr
claim this works
In mod a1
x == a1 1 + a2 0 + ... + ar 0 == a1 (n1)
...
x == a1 0 + ... + ai 1 + ... + ar 0 == ai (ni)

Once si is constructed, is easy to solve for different a1, ..., ar

How to make these switches?

Feb 3
let ci = n/ni, i.e. omit factor ni
ci == 0 (nj) for j neq i, since contains a factor of nj
ci == ? (ni). Know gcd(ci, ni) = 1, since every other factor is pairwise relatively prime
Take di such that ci di == 1(ni), which we know exists since gcd(ci, ni) = 1
So si = ci di is our i-th switch

Proves that a solution x exists

WTS unique mod n

Suppose x, x' are 2 solutions
x - x' == 0 (ni) for all i
ni | x-x'
Due to pairwise relative prime, we have
n | x-x', i.e.
x == x'(n)
So unique

Once we compute si, can easily solve for any ai's

x == 2(3)
x == 3(5)
x == 5(7)
n = 3*5*7 = 105
c1 = 35
c2 = 21
c3 = 15
c1y == 1(3) actual c1 == 2(3), so just take y = 2 to get s1 = 4(3) = 1(3)
s1 = 35*2 = 70

c2 == 1(5)
c3 == 1(7)
so those 2 are done already, i.e. s2 = 21, s3 = 15

x = 2*70 + 3*21 + 5*15

Notation
A, B are sets
AxB are sets of ordered pairs
same with A1 x ... x Ar

x mod n |-> x mod ni
Z/nZ -> Z/niZ

n = 6 = 2*3
Z/6Z -> Z/2Z x Z/3Z
[x]_6 -> ([x]_2, [x]_3)

Z/nZ -> Z/n1Z x ... x Z/nrZ
[x]_n -> ([x]_n1, ..., [x]_nr)

This is a bijection.

One to one.
Suppose C([x]_n) = C([y]_n)
[x]_ni = [y]_ni for all i
ni | x - y
n | x - y
x == y(n)
So x equals y mod n

Onto.
Let ([a1]_n1, [a2]_n2, ..., [ar]_nr) be an element of the right hand side
Want to find an x s.t. C(x) is this
x == a1(n1)
...
x == ar(nr)
solution by CRT

n = 3*5*7 = 105
s1 = 70, s2 = 21, s3 = 15
Z/105Z -> Z/3Z x Z/5Z x Z/7Z
[x]_105 -> [x]_3, [x]_5, [x]_7
Want element (1, 0, 4), make a backwards map:
1*70 + 0*21 + 4*15 mod 105

Helpful with arithmetic with large integer
Make an n bigger than any N we need
N mod n
Z/nZ -> Z/p1Z x ... x Z/prZ
where n is a product of primes
Convert it to the tuples, then component wise multiplication/addition, then use CRT backwards

Feb 5
C mapping is compatible with + and *, i.e. is a linear transformation in terms of linalg
Let f(x) be a polynomial with integer coefficients x^3 + 3x - 8
Solve congruence f(x) == 0(n)
Fact: if a == b(n), then f(a) == f(b) (n)
Can ask if f([a]_n) = [0]_n

if f(x) == 0(n), then f(x) == 0(ni) for all i
sol of f(x) == 0(n) in Z/nZ, i.e. f([x]_n) = 0
this gives a
sol of f(x) == 0(ni) for all i in Z/niZ, i.e. f([x]_ni) = 0

Let X_n(f) = { [x]_n | f([x]_n) = 0 in Z/nZ } subset Z/nZ
Let X_ni(f) = { [x]_ni | f([x]_ni) = 0 in Z/niZ } subset Z/niZ
C takes X_n(f) -> X_ni(f) x ... x X_nr(f)

Conversely, given x1, ..., xr sols mod n1, ..., nr
By the CRT Isomorphism, there is a unique x mod n s.t. x == xi (ni) for all i
f(x) == f(xi) (ni) == 0 (ni)
So ni | f(x) for all i
n | f(x)
so x in X_n(f)

so (*) is a bijection

Let N = num sols mod n of f(x) == 0(n)
Let Ni = num sols mod ni of f(x) == 0(ni)
N = N1...Nr

f(x) = x^3 + 3x - 8 mod 33 = 3*11
X_33(f) -> (*) -> X_3(f) x X_11(f)
C: Z/33Z -> Z/3Z x Z/11Z
c1 = 11, c2 = 3
c1 == 2 mod 3, so s1 = 22
c2 == 3 mod 11, so s2 = 12

Instead solve
x^3 + 3x - 8 == 0(3), and x^3 + 3x - 8 == 0(11)
x^3 - 8 == 0(3), so [2]_3 is only solution
x^3 + 3x - 8 == 0(11), plug in 0,1,2,3,4,5,6,7,8,9,10. We get 5, 8, 9 are roots

X_33(f) -> {[2]_3} x {[5]_11, [8]_11, [9]_11}
([2]_3, [5]_11) -> 2*22 + 5*12
([2]_3, [-3]_11) -> 2*22 - 3*12
([2]_3, [-2]_11) -> 2*22 - 2*12

Example
x^2 - 1 == 0 (n)
Write n = p1^e1...pr^er
Find solutions of
x^2 - 1 == 0 (pi^ei) for all i
This is as far as we can go down (otherwise not pairwise relatively prime)

Lets say p is odd
p^e | x^2 - 1 = (x+1)(x-1) means
p | (x+1)(x-1)
but only one of them, since if it divided both, then p would divide the difference, i.e. 2
So the only solutions are x = +- 1 for the single power of p
p^e | x + 1 or p^e | x-1 but not both
so x == +- 1 (p^e)
i.e. X_{p^e} (x^2 - 1) = {[1]_p^e, [-1]_p^e}
So if n is odd, then Number of solutions is 2^r

What about p = 2? Harder, deal with it later

Diophantine Equations

--------------------------- MIDTERM2 ---------------------------------
Feb 8
f(x) == 0 (n)
CRT tells us that if we factor n = p1^e1 ... pr^er
It is enough to solve the system: f(x) == 0(p1^e1) ... f(x) == 0 (pr^er)
Then, the CRT gives us a way to go back to an x s.t. f(x) == 0(n)

Main problem is we want to solve: f(x) == 0 (p^e)

Example:
x^2 == 1 (n) -> x^2 == 1 (p^e)
suppose p odd, then p^e | (x+1) (x-1) => p | (x+1)(x-1)
so either p | (x+1) or p | (x-1) but not both, coz then p | 2 i.e. p = 2 which contradicts
This means x == +-1 (p^e)

If p = 2, then we have 2^e | (x+1)(x-1), i.e. 2 | (x+1) or 2 | (x-1)
both are the same, since differ by 2.

Therefore, in the case of e = 1, x^2 == 1 (2) just says that x is odd
in e = 2, we have x^2 == 1 (4), then its just 1, 3
in e = 3, we have x^2 == 1 (8), 0, +- 1, +- 2, +- 3, 4, and the odd ones are, its 4 solutions
For e >= 3, 4 solutions

2^e | (x+1)(x-1)
8 | (x+1)(x-1)
Both x+1, x-1 are even, but 4 only can divide one of em
There are 2 cases, either 2^{e-1} divides x+1 or x-1 (and 2 divides the other one)
This means, x == -1(2^{e-1}) or x == 1(2^{e-1})
i.e. x = -1 + 2^{e-1} k or x = 1 + 2^{e-1} k
We only care about mod 2^e
-1, -1 + 2^{e-1}, 1, 1 + 2^{e-1} are all solutions mod 2^e

Lagrange Theorem
f(x) = adx^d + a_{d-1} x^{d-1} + ... + a1x + a0 for ai in Z
Want to solve f(x) == 0 (p)
Assume ai not == 0(p) for some i (otherwise trivial, i.e. any x works)
Then, there are most d solutions in Z/pZ

Induction on d,
d = 0, then f(x) = a0 and a0 not mod p, so no solutions, i.e. <= d solutions
d > 0, if f(x) == 0 (p) has no solutions, we are done. So assume at least 1 solution
f(a) == 0 (p)
Consider
f(x) - f(a) = a_d(x^d - a^d) + a_{d-1} (x^{d-1} - a^{d-1}) + ... + a_1 (x - a)
Note, x^i - a^i = (x-a) (x^{i-1} + a x^{i-2} + a^2 x^{i-3} + ... + a^{i-1})

f(x) - f(a) = (x-a)g(x) for some g(x) (dont wanna write down all the garbage)
know g(x) is at most degree d - 1.
Also know not all coefficients in g(x) are 0 mod p, otherwise, f(x) - f(a) == (x-a) g(x) mod p implies f(x) == 0 mod p (since g(x) and f(a) are 0 mod p), which is false due to our assumption that some a_i !== 0 mod p
By induction on g, at most d-1 solutions to g(x) == 0 mod p
Lets say f(b) == 0 (p) where b is a solution, then
0 == f(b) == (b-a) g(b) mod p, so
p | (b-a) g(b)
i.e.
p | (b-a) which is 1 solution, or
p | g(b), i.e. g(b) == 0 mod p which has at most d-1 solutions
So <= d roots to f(x) == 0 (p)


Corollary
Let deg f(x) <= d as above, if f(x) == 0 mod p has > d roots, then all ai == 0 mod p

Fermat's Little Theorem
Let p be prime, assume p does not divide a, then
a^{p-1} == 1 mod p

Proof
Z/pZ, has congruence classes [0], [1], [2], ..., [p-1]
So for all c in [1], [2], ..., [p-1], gcd(c, p) = 1
a must be in these classes, multiply them by a
[a], [2a], ..., [(p-1)a]
Claim that distinct classes [k], [l] in the first set, then [ak] and [al] are still distinct

If [ak] = [al], i.e. ak == al mod p
p | a(k-l)
BUT since p does not divide a, we know it must be that
p | k - l
i.e. [k] = [l], which contradicts

Therefore,
{[1], [2], ..., [p-1]} = {[a], [2a], ..., [(p-1)a]}
is a complete residue class aside from [0]
Therefore,
[1][2][3]...[p-1] = [a][2a][3a]...[(p-1)a]
[(p-1)!] = [a^{p-1} (p-1)!] = [a^{p-1}] [(p-1)!]
And since p does not divide (p-1)!, then [(p-1)!]^{-1} exists, so
a^{p-1} == 1 mod p

Many uses
Large powers mod primes
3^{36} == ? mod 17
By fermat, know 3^{16} == 1 mod 17
3^{2(16)} 3^4 mod 17 = 3^4 mod 17 = 81 mod 17 = whatever

Additional thing: a^p == a mod p even if p | a

Dumb proof
6 is not a prime
a=2, compute 2^6 = 64 == 4 mod 6
But if 6 = prime would need to get 2(6)
So 6 is not a prime

Feb 10
Group Theory
Def: Group is a set G with binary operation * satisfies
1. Associative f*(g*h) = (f*g)*h
2. Identity unique e where e*g = g*e = g
3. Inverse, for all g, exists unique h s.t. h*g = e = g*h

Commutative group if f*g = g*f (aka abelian group)

Let U_p = {[a]_p | such that [a]_p^{-1} exists} (i.e. p /| a)
U_p is an abelian group under multiplication

Consider a finite group G, we multiply element g from G
g*g = g^2
...
g*g*g...*g = g^n
eventually g^i repeats, i.e. g^a = g^b, so g^{b-a} = e
The smallest n >= 1 such that g^n = e is called the order of g
For a group G, its order is just |G|

Theorem: If g in G, and |G| = n, then g^n = e.
i.e. order of g | n

Corollary: FLT, since |U_p| = p-1, if [a] in U_p, then [a]^{p-1} = [1], i.e. a^{p-1} == 1 mod p

15^400 mod 23, since 23/| 15, FLT says 15^{22} == 1 mod 23
15^400 mod 23 = 15^4 mod 23

Consider
x^17 + 6x^14 + 2x^5 + 1 == 0 mod 5 (can plug in 0,1,2,3,4 but hard coz ^17)
Equivalent to
x^17 + x^14 + 2x^5 + 1 == 0 mod 5
Lets say we have x = a, then
a^17 = (a^5)^3 a^2 == a^3a^2 == a^5 == a mod 5

x + x^2 + 2x + 1 = x^2 + 3x + 1 == 0 mod 5
Now plug in and its easy (1 is the solution)

Wilson's Theorem (criterion for primes)
n = prime iff (n-1)! == -1 mod n
This is a primality test but the factorial makes it useless in terms of compute time

Proof
=>
Case of n = p = 2, 1! == -1 (2) which is true
Case of odd n, consider polynomial
f(x) = (1-x)(2-x)...(p-1-x)
has p-1 roots (every element of U_p)
= (-1)^{p-1}x^{p-1} + lower degree terms
= x^{p-1} + ...
delet dis
f(x) += 1 - x^{p-1}
f(x) = lower degree terms + 1, i.e. degree < p-1

Claim, for p /| a, then f(a) == 0 mod p, since a is one of the roots from U_p
Also, 1-a^{p-1} == 0 mod p by FLT
So f(x) == 0 mod p has p-1 solutions, which means all coefficients of f(x) are 0 mod p

Constant term of f(x) is gotten by x=0, so
f(0) = (p-1)! + 1 == 0 mod p

<= Suppose (n-1)! == -1(n), claim n is prime
Contradiction
Take 1<m<n with m | n (a factor of n).
(n-1)! == -1(n) => (n-1)! == -1(m)
but (n-1)! contains a factor of m, so (n-1)! == 0 mod m, i.e. contradiction


Feb 12
x^2 - 1 == 0 mod p
+- 1 always works

x^2 + 1 == 0 mod p has a solution iff p == 1 mod 4
Later on we will see if x^2 == a mod p is a square, but for now, a = -1

<=
Assume p odd (p=2 not interesting)
Let k = 1/2 (p-1)
(p-1)! = 1*2*...*k*...*(p-1)
= 1*2*...*k*(-k)*...*(-2)(-1)
(p-1)! = (k!)^2 (-1)^k == -1 mod p (by wilson's)
If k even, then (k!)^2 == -1 mod p
In other words, if k even (i.e. p == 1 mod 4), then exists a solution x = +- (k!)

=>
If k odd, suppose x^2 + 1 == 0 mod p is a solution, note that p /| x since otherwise p | 1, then by FLT
x^{p-1} == 1 mod p, so we have
1 == x^{p-1} = (x^2)^{(p-1)/2} == -1^{(p-1)/2} = (-1)^k = -1 (since k is odd)
1 /= -1 so done

Primality Testing
Could start by trying to divide by primes
Wilson's Theorem: n primes iff (n-1)! == -1 mod n, which is only useful for small n

FLT says a^p == a mod p
Start with a=2
2^n == 2 mod n? 2 Possibilities:
FALSE: n is 100% not prime
TRUE(1): n is prime
TRUE(2): n is not prime (pseudoprime base 2)

n = 23 (known prime)
2^{23} == ? mod 23
Not allowed to use FLT since dunno if 23 is prime
2^5 = 32 == 9 mod 23, square the 2^5 and the 9
2^10 == 81 == 12 mod 23, square again
2^20 == 144 == 6 mod 23
2^23 == 6*8 == 48 == 2 mod 23
So yes n passes primality test base 2

Lets say, you know that n = 341 = 11*31. Want to show that 341 is a pseudoprime base 2 (known).

Checking 2^{341} == 2 mod 341? is the same as checking
2^{341} == 2 mod 11
2^{341} == 2 mod 31

By FLT, 2^10 == 1 mod 11
2^341 == 2 mod 11
By FLT, 2^30 == 1 mod 31
2^341 == 2^11 mod 31
Also know 2^5 == 1 mod 31
2^341 == 2 mod 31

Fun fact 341 is the smallest pp base 2
Fairly rare
Theorem: infinitely many pseudoprimes base 2
Theorem: if n is a pp base 2, then 2^n - 1 is a pp base 2

Proof
Let n be a pp base 2 means n = ab , i.e. n not prime, and also that 2^n == 2 mod n

2^n - 1 = 2^{ab} - 1 = (2^a)^b - 1
= (2^a - 1)(2^{a(b-1)} + 2^{a(b-2)} + ... + 2^a + 1)
Both terms > 1

2^n - 1 has factors, i.e. not a prime. Now wts passes test

2^{2^n - 1} == 2 mod (2^n - 1) ?
Since 2^n == 2 mod n, know that 2^n = 2 + nk
2^{1 + nk} - 2 == 0 mod (2^n - 1) ?
Note that 2^n -1 is odd, remove the extra multiple of 2, useless
2^nk - 1 == 0 mod (2^n - 1)?
2^nk - 1 = (2^n - 1) (2^{n(k-1)} + 2^{n(k-2)} + ... + 2^n + 1)
so 2^n - 1 | 2^{2^n - 1} - 2
So passes the test

Pseudoprime base a
a^n == a mod n?

Feb 22
There are n's where n is not prime, but a^n == a mod n for all a, called Carmichael numbers
n = 561 = 3*11*17
a^561 == a mod 3
a^561 == a mod 11
a^561 == a mod 17

Infinitely many Carmicheal numbers

Lemma: suppose n square free (i.e. p | n => p^2 /| n)
Suppose p | n => p-1 | n-1
THEN one of:
1. n is prime
2. n is Carmichael Number
is true

If n is prime, then n = p since square free, and p-1 | n-1
Otherwise, if p | n, then p-1 | n-1, so
a^{n-1} = (a^{p-1})^k == 1^k == 1 mod p by FLT
Here assumes p /| a, otherwise
a^n == a mod p
so it passes the other FLT test, so just assume p /| a

So
a^{n-1} == 1 mod p for all p | n, so
p | a^{n-1} - 1
then
n = prod p | a^{n-1} - 1
so done

How to compute
a^n mod n
or more general case a^m mod n
We could multiply m-1 times then mod which is slow

Successive Squaring
computes a^m mod n in roughly C log_2 m steps (multiplications)
Write m in binary
m = (c_r...c_0)_2
m = c_0 + 2c_1 + 2^2c_2 + ... + 2^r c_r
a^m = a^{c_0} (a^2)^{c_1} (a^2^2)^{c_2} ... (a^2^r)^{c_r}
To compute all these, needs r multiplications
a -> a^2 -> a^{2^2} -> a^{2^3} -> ... -> a^{2^r}
Also can keep mod n'ing during and it keeps the numbers small
Then, take out the ones with c_i = 0 and multiply the rest (at most another r steps)
So 2 log_2 m steps


Feb 24
Korselt's Criterion
n is Carmicheal IFF n not prime, is square free and p|n => p-1 | n-1

Miller Rubin Test
Suppose n odd.
a^{n-1} == 1 mod n? Suppose yes
Recall for odd prime p, x^2 == 1 mod p has only solutions x = +- 1
(a^{(n-1)/2})^2 == 1 mod n
a^{(n-1)/2} == +- 1 mod n?
If no, then not prime
If yes and == -1 mod n, then n passes Miller test base a
If yes and == 1 mod n AND n-1 / 2 is odd, then pass.
If yes and == 1 mod n AND n-1 / 2 is even, then divide by 2 and repeat

MR test base a
n odd, write n-1 = 2^s * t, where t odd
n passes millers base a if
a^t == 1 mod n or
a^{2^r t} == -1 mod n for some 0 <= r <= s-1

If n passes MR test base a and is not prime, then n is a strong pp base a
No strong Carmicheal Numbers, i.e. every non prime fails Miller's for some a
Thm: Infinite number of strong pp base 2
Thm: Take k bases 2 <= a_i <= n-1, the probability that n passes Millers test base a_i for all i is <= (1/4)^k
Thm: n is odd and not prime, then n passes MR base a for at most n-1/4 bases 2<=a<=n-1

MR is strong test


Feb 26
f(x) poly with integer coefficients
f(x) == 0 mod n IFF f(x) == 0 mod p_i^e_i for all i
This is by CRT, and again using CRT we have:
Take x == x_i (p_i^e_i) for all i

So the main issue is want to solve f(x) == 0 mod p^e
Mainly been looking at f(x) == 0 mod p

Linear Case
2x == 3 mod 5^e, i.e.
5^e | 2x - 3
First find 5 | 2x - 3, x=4 works, call it x1 = 4 (1 since 5^1)
Actual solution to 2x == 3 mod 5^e must satisfy x == 4 mod 5

So finding x_2 requires us to only add multiples of 5
x_2 = x_1 + k_1 5 mod 5^2
x_2 = 4 + 5k_1 mod 25
2x_2 - 3 = 8 + 10k_1 - 3 = 5 + 10k_1
Want this to be 0 mod 25, divide both sides by 5
1 + 2k_1 == 0 mod 5
k_1 = 2 works, i.e. x_2 = 14
x_3 = 14 + 25k_2 mod 125
2x_3 - 3 = 25 + 25 * 2k_2 mod 125
1 + 2k_2 == 0 mod 5
k_2 = 2, i.e. x_3 = 64
etc...

f(x) = x^2 + 1
Solve f(x) == 0 mod 5^e
Look e = 1, x^2 == -1 mod 5
has solution x_1 = 2, and x_1 = 3
Look e = 2, x_2 = 2 + 5k_1
(2+5k_1)^2 + 1 = 4 + 20k_1 + 25k_1^2 + 1 mod 25
5 + 20k_1 mod 25
1 + 4k_1 mod 25 (want to be 0)
Take k_1 = 1, x_2 = 7
Look e = 3, x_3 = 7 + 25k_2 mod 125
(7 + 25k_2)^2 + 1 == 49 + 14k_2 5^2 + 1 mod 125
50 + 14*25*k_2 == 0 mod 125
2 + 14k_2 == 0 mod 5
2 - k_2 == 0 mod 5
k_2 = 2, x_3 = 7 + 2*25 = 57

Original problem is
x^2 + 1 == 0 mod 5^3
57 is 1 solution
Recall that 2 possibilities for x1, if we choose x1 = 3 instead, we get different answer

General Shit
f(x) == 0 mod p^e
1. Solve f(x) == 0 mod p. Maybe several solutions
2. Choose 1 can call it x1. Solve x2 = x1 + k1 p, s.t. f(x2) == f(x1 + k1 p) == 0 mod p^2.

Lemma
Let f(x) = an x^n + ... + a0 be a polynomial
f(x + h) = an(x+h)^n + ... + a1(x+h) + a0
Compare these 2, take diff f(x+h) - f(x)
= a_n ((x+h)^n - x^n) + ... + a1 h

Recall that x^n - 1 = (x-1)(x^{n-1} + x^{n-2} + ... + x + 1)
x^n - y^n = (x-y)(x^{n-1} + x^{n-2} y + ... + xy^{n-2} + y^{n-1})
So
(x+h)^n - x^n = (x+h-x)((x+h)^{n-1} + x(x+h)^{n-2} + ... + x^{n-2}(x+h) + x^{n-1})
= h ( nx^{n-1} + h(...))
where ... is some shit, and we extract out all the x^{n-1}

(x+h)^n = x^n + nx^{n-1}h + O(h^2)
where O(h^2) is some multiple of h^2
note that nx^{n-1} is the derivative of x^n

Basically, plug all that shit in
f(x+h) = f(x) + f'(x) h + O(h^2)

Back to it
f(x2) = f(x1 + k1 p) == 0 mod p^2
== f(x1) + k1p f'(x1) mod p^2
(where h = k1p)
Also know that p | f(x1), so we can have:
f(x1)/p + k1 f'(x1) == 0 mod p

Solve for k1 mod p

Possibilities:
1. f'(x1) =/= 0 mod p, then k1 f'(x1) == -f(x1)/p mod p, so
k1 = -f(x1) / (pf'(x1)) mod p
which is unique mod p
2. f'(x1) == 0 mod p, then have f(x1)/p == 0 mod p.
2a. if f(x1)/p =/= 0 mod p, then no solutions
2b. if f(x1)/p == 0 mod p, then infinite solutions (i.e. p solutions mod p)

General case:
x_r is sol to f(x) == 0 mod p^r
x_{r+1} = x_r + k_r p^r mod p^{r+1}
f(x_{r+1}) = f(x_r + k_r p^r)
0 == f(x_r) + kr p^r f'(x_r) mod p^{r+1}
0 == f(x_r)/p^r + kr f'(x_r) mod p

same cases 1, 2, 2a, 2b
f'(xr) mod p controls the cases


March 1
Want to solve f(x) == 0 (p^e)
1. Solve f(x) == 0 (p)
List of solutions, x1, ..., xn mod p
2. Refine solutions
x_2 = x1 + k1 p mod p^2
f(x_2) = f(x_1 + k1 p) = f(x_1) + k1 p f'(x1) mod p^2
Since f(x_1) is 0 mod p, we can divide p
0 == f(x1)/p + k1 f'(x1) mod p

1. f'(x1) =/= 0 mod p, then unique k1 solution
2. f'(x1) == 0 mod p and f(x1)/p == 0 mod p, then all solutions
3. f'(x1) == 0 mod p and f(x1)/p =/= 0 mod p, then no solutions

If x2 exists, then we continue

Example
f(x) = x^3 - x^2 + 4x + 1 == 0 mod 5^e
solve mod 5
Try all of 0,1,2,3,4. Output is 1,0,3,1,0 mod 5
So roots are x1 = 1, and x1 = 4

Refine
x1 == -1 mod 5
x2 = -1 + 5k1 mod 25
f(x2) == f(-1) + 5k1 f'(-1) mod 25
solve f(-1)/5 + k1 f'(-1) == 0 mod 5
f'(x) = 3x^2 - 2x + 4
-5/5 + k1 (3 +2 + 4)
-1 + 9k1 == 0 mod 5
-1 - k1 == 0 mod 5
k1 = -1
x2 = -1 -5 mod 25 = -6 mod 25

Now lets do
x1 == 1 mod 5
x2 = 1 + 5k1 mod 25
f(1) + 5k1 f'(x1) mod 25
5 + 5k1 5 mod 25
1 + 5k1 mod 5
Solve 0 == 1 mod 5
So no fucking solutions :'(

Show that 1/2 is not in Z
2x == 1 mod 3^e
f(x) = 2x - 1 in this case

Mod 3, x1 = 2 works
x2 = 2 + 3k1 mod 9
Want
2x_2 - 1 = 3 + 6k_1 == 0 mod 9
1 + 2k_1 == 0 mod 9
k_1 = 1 works, so x_2 = 5

Consider
1/2 = -1/(1-3)
which is of the form 1/(1-r) = 1 + r + r^2 + ...
1/2 = -1 (1 + 3 + 3^2 + ... )
Look mod 3^e

1/2 == -1 - 3 - 3^2 - ... - 3^{e-1} mod 3^e
So thats the solution to our f(x) = 2x - 1
Make it positive
= (2 - 3) - 3 - 3^2 - ... - 3^{e-1} mod 3^e
= 2 - 2(3) - 3^2 - ...
...
= 2 + 3 + 3^2 + ....

Solution to f(x) == 0 (3^e) is given by this series

Z_3 the 3-adic numbers
Metric: |x|_3, defined as (1/3)^r where 3^r exactly divides x
i.e., powers of 3 get smaller distances

2 + 3 + 3^2 + ...
actually converges in this metric

So 1/2 is in Z_3


March 3
Congruences f(x) == 0 (p^e)
2x == 1 (3^e)
solutions
x1, x2, x3 mod 3, 9, 27 are given by the series
2 + 3 + 3^2 + 3^3 + ...

Ring (R, +, *) satisfying axioms
Examples (Z, +, *), (Z/nZ, +, *), (Q, +, *), etc.

For every ring, assume 1 exists, i.e. multiplicative identity (1 * x = x = x * 1)
Units are R^x = {r in R | r * s = 1 for some s in R}
Assume commutative

(R^x, *) is a group of units of R.
Z^x = {1, -1}
Q^x = Q \ {0}, called a field
R^x = R \ {0}

Define
U_n = (Z/nZ)^x = group of units of Z/nZ
Recall that
[a]_n^{-1} exists IFF gcd(a, n) = 1
U_n = {[a]_n | gcd(a,n) = 1}

If G is a group, then order of G, |G|, is the number of elements in G
Def: |U_n| = phi(n), the Euler phi function

If n = 1, then Z/1Z has [0]_1 = [1]_1, i.e. |Z/1Z| = 1, and phi(1) = 1

n = p = prime, the relatively prime congruences are
[1]_p, ..., [p-1]_p (i.e. everything but [0]_p)
phi(p) = p-1

phi(p^e)? Consider p = 3
there are p - 1 (i.e. 2) units in p, and we can refine each of them by 3k_i in later layers, so
phi(p^e) = (p-1)p^{e-1}

CRT says that if gcd(m,n) = 1
then Z/mnZ -~> Z/mZ x Z/nZ
[a]_mn -> ([a]_m, [a]_n)
Bijection and compatible with +, *

If n = p1^e1 ... pr^er, then
Z/nZ -> Z/p1^e1Z x ... x Z/pr^erZ

Therefore,
(Z/mnZ)^x -> (Z/mZ)^x x (Z/nZ)^x
(Z/nZ)^x -> (Z/p1^e1Z)^x x ... x (Z/pr^erZ)^x

Cor
If gcd(m,n) = 1, then phi(mn) = phi(m) phi(n), i.e. phi is multiplicative
If n = p1^e1 ... pr^er, then
phi(n) = prod_i phi(pi^ei) = prod_i (pi - 1)pi^{ei-1}
= (prod_i pi^ei) (prod_i pi^{-1} (pi - 1))
= n prod_i (1 - 1/pi)

Don't need to know the ei's but only the pi's, pretty epic. B)

phi(36) = phi(4*9) = phi(4) phi(9) = 2(2-1)3(3-1) = 12

Recall that phi(p^2) = p(p-1) NOT phi(p)phi(p)

Recall that FLT says prime p with p /| a means a^{p-1} == 1 (p), i.e. [a]_p in U_p
|(Z/pZ)^x| = p-1

Euler's Theorem
n, with |(Z/nZ)^x| = phi(n)
If gcd(a, n) = 1 (i.e. [a]_n in U_n), then
a^{phi(n)} == 1 mod n

So FLT is special case of Euler's Theorem

Example
n = 36, phi(n) = 12
5^12 == 1 mod 36

FACTS
n = pq, with p,q primes
phi(n) = (p-1)(q-1)
a^{(p-1)(q-1)} == 1 mod n, by ET
Basis of RSA encryption algo
Given n, hard to compute phi(n) without knowing n = pq
phi(n) = (p-1)(q-1) = pq - p - q + 1
= n - p - q + 1

If we know n = pq, then phi(n) easy
But if only know n and phi(n), then we can use
n - phi(n) + 1 = p + q
and can find p, q by taking
(x-p)(x-q) = x^2 - (p+q)x + pq
we know p+q from above, and pq = n, so quadratic formula easy solve

March 5
Proof
Let b_1, ..., b_{phi(n)} residue classes in U_n, with 0 <= bi <= n-1, [b_i]_n, where gcd(bi, n) = 1

ab1, ..., ab_{phi(n)}
Claim these are distinct mod n
Consider
ab_i == ab_j mod n
a(b_i - b_j) == 0 mod n
but since gcd(a, n) = 1
n | b_i - b_j
b_i == b_j mod n
b_i = b_j
So all distinct, i.e. represent the same list of residue classes

Take products
b1...b_{phi(n)} = a^{phi(n)}b1...b_{phi(n)}
in U_n, and everything in a group has an inverse, so
a^{phi(n)} == 1 mod n

CRT: If n = p1^e1...pr^er, then
Z/nZ -> Z/p1^e1Z x ... x Z/pr^erZ

Consider n = 20 = 2^2 * 5
Z/20Z -> Z/4Z x Z/5Z
[a]_20 -> ([a]_4, [a]_5)

[0]_20 -> [0]_4, [0]_5
[1]_20 -> [1]_4, [1]_5
...
[13]_20 -> [1]_4, [3]_5
...
[19]_20 -> [3]_4, [4]_5

Computing switches allow use to go frmo
Z/4Z x Z/5Z -> Z/20Z

Also note that units in (Z/20Z)^x go to units in (Z/4Z)^x x (Z/5Z)^x

U_n -> U_{p1^e1} x U_{p2^e2} x ... x U_{pr^er}

phi(20) = phi(2^2) phi(5)
= 2(2-1) (5-1) = 8

phi(n) = 14 has no solutions
14 = 2*7
phi(n) = 2^{e_2 - 1} (2-1) * prod p^{e-1} (p-1)
where p is odd (since 2 is only even prime)
e_2 = 2 gives us the 2 term, but every other term in the in the prod is even, since (p-1) is even

Theorem
Sum_{d | n} phi(d) = n
i.e. d | n and d >= 1
Proof
For d | n, let S_d = { [a]_n | gcd(a,n) = n/d }
special case S_n = U_n
These are disjoint sets for different d's

Z/nZ = Union_d S_d
This is because every possible divisor is included in a S_d, so gcd(a, n) = n/d for all a and some d
n = |Z/nZ| = sum_d |S_d|

if a in S_d, then n/d | a
So gcd(ad/n, nd/n) = gcd(ad/n, d) = 1
So we have a isomorphic map between
S_d -> U_d
[a]_n -> [ad/n]_d

Check well defined
[a]_n = a + kn -> (a+kn)d/n = ad/n + kd = [ad/n]_d
So
n = sum_d |U_d| = sum_d phi(d)


March 8
Groups review
Normal // Abelian or Commutative
Associative: (ab)c = a(bc) // ab = ba
Identity: exists e in G s.t. ea = a // ea = a = ae
Inverses: exists a' in G s.t. aa' = e // aa' = e = a'a

This identity e is unique for the group, and the inverse a' is unique, written as a^-1

Let G be a finite group, i.e. |G| < inf, this is the order of G
But for each g in G, the order of g is the smallest integer n > 0 s.t. g^n = e (n can be infinity in an infinite group)

If G is a finite group, then order(g) is finite
By convention g^0 = e, but n > 0
Consider the set {g, g^2, g^3, ...}
Since this set is a subset of G, it must be a finite set
This means that g^r = g^s for some r, s > 0, r != s
Let's assume r > s, since inverses exist, we know that
g^{r-s} = e
i.e. e = g^m for some m > 0
Let S = { m in Z | g^m = e}, let S^+ = S intersect N
know its nonempty, by well ordered axiom, S^+ has a least element n = order(g) by definition

Claim that S = nZ
If m in S^+, then write by the division algo
m = nk + r, where 0 <= r < n
Know that
e = g^m = g^{nk + r} = (g^n)^k * g^r = e^k g^r = g^r
Since 0 <= r < n, r = 0 and m = nk, i.e. m in nZ

Lemma: if g^m = e, then order of g | m

Note that ord(g) = 1 IFF g=e
Consider U_5 = [1], [2], [3], [4]
These have orders 1, 4, 4, 2

Note by Euler's, if a in U_n
then ord(a) | phi(n)
Because a^phi(n) == 1 mod n

For n = 8, we have [1], [3], [5], [7] and phi(8) = 4
With orders 1, 2, 2, 2

Note that all the orders of elements divide phi(n) but do not necessarily = phi(n)

For groups A, B, a map theta: A -> B
Theta is a homomorphism if Theta(a1a2) = theta(a1)theta(a2)

Similar to linear transformation between vector spaces
Note: Theta(e_A) = e_B, must be

Isomorphism
An isomorphism from A to B is a homomorphism Theta: A->Bwhich is a bijection (1to1 and onto)

If theta: A -~> B (where -~> means isomorphism)
Then |A| = |B| since bijection
And ord(Theta(a)) = ord(a), since a^n = e_A,  so theta(a^n) = theta(a)^n = e_B

Therefore, Groups U_5 and U_8 are not isomorphic since U_5 has elements of order 4, where U_8 does not

If A, B are groups, then AxB is a group with multiplication defined as
(a1, b1) * (a2, b2) = (a1a2, b1b2), i.e. componentwise multiplication


CRT
Z/nZ -~> Z/p1^e1Z x … x Z/pr^erZ is a ring isomorphism
(Z/nZ)^x -~> (Z/p1^e1Z)^x  x … x (Z/pr^erZ)^x is a group isomorphism


Cyclic Groups
For m >= 1, define a group
C_m = {g, g^2, g^3, …, g^{m-1}, g^m = e} = <g>

Basically it makes it a cycle, i.e. g^r * g^s = g^{s+r} = e * g^{s+r mod m} = g^{s+r mod m}
The inverse of each g is g^{-r} = g^{m-r} for any r

A group G is cyclic if it is isomorphic to C_m for some m

Note that in <g>, ord(g) = m

Consider case m = 3, the elements are g, g^2, g^3 = e, and the orders are 3, 3, 1

Consider C_6 = <g> = {g, g^2, g^3, g^4, g^5, e}
Orders are 6, 3, 2, 3, 6, 1

Note that g^4 is the inverse of g^2 so they have the same order, and same with g^5 and g
Since g and g^5 have the same order, we know that <g> = <g^5>

Suppose A finite, Let an element a in A such that ord(a) = |A| = m, then A is cyclic, i.e. A -~> C_m


March 10
Want to understand structure of (Z/nZ)^x = U_n
Let A be an abelian group, then a in A has order(a) as the smallest int n >= 1 s.t. a^n = e

Lemmas
If a^m = e, then order(a) | m

Lemma
Suppose |A| = N, then a^N = e for all a in A (in the case of U_n, its just eulers theorem)
Proof
A = {a1, a2, …, aN}, and take a in A
Multiply through, {aa1, aa2, …, aaN}
If any aai = aaj, then take inverse a to both sides and we have ai = aj, so this set is also N distinct elements, i.e. A = {aa1, aa2, …, aaN}
Therefore,
Prod_i a_i = Prod_i aa_i = a^N Prod_i a_i
Take inverse of all a_i
a^N = e

Corollary
If a in A, and |A| = N, then ord(a) | N
Example: |U_n| = phi(n), so for any a in U_n, we have ord(a) | phi(n)

Recall cyclic group of order m is
C_m = <g> = {g, g^2, …, g^m = e}
And
(g^r)^{-1} = g^{m-r}

Lemma <g> = <g^r> IFF gcd(r, m) = 1
Proof
<=
if ord(g^r) = m, then this will have to have m elements

{g^r, g^2r, …, e} at some point, if we can show g in there, we can say that that set is equal to <g>

Write 1 = ru + mv for u, v in Z since gcd(r, m) = 1
g = g^{ru + mv}  = g^ru * g^mv = (g^r)^u * (g^m)^v = (g^r)^u
Therefore, every g^s is equal to (g^r)^us, i.e. <g> = <g^r>
Therefore, g is in the set, so that list consists everything.

=>
Suppose for contradiction, d = gcd(r, m) > 1, then, we can write m = d m/d, where m/d is an integer
(g^r)^m/d, since r is a multiple of d, we can write r = dk
g^dkm/d = g^km = (g^m)^k = e
But m/d < m, so the order of this g^r < m, i.e. we have shown IFF


Corollary
Number of elements of order m in C_m is equal to phi(m), e.g. g^r

|U_n| = phi(n)
If U_n is cyclic, then a generator (for <g>, we say g is the generator of C_m)
a is called a primitive root mod n

Example U_5 has elements 1, 2, 3, 4, with orders 1, 4, 4, 2
Since ord(2) = 4, this means 2 is a generator of U_5
Consider 2, 2^2 = 4, 2^3 = 8 = 3, 2^4 = 16 = 1, so all elements of U_5

Lemma
|A| = m there exists element a in A with ord(a) = m, then A -~> C_m, i.e. A is cyclic
A = {a, a^2, …, a^m = e}, with generator <a>

2 and 3 are primitive roots of mod 5
<[2]_5> = C_4
I.e. 2^r is also primitive root when gcd(r, phi(5)) = gcd(r, 4) = 1
r = 1, 3

If a is a PR mod n, then <a> = U_n = C_phi(n)
All PR are the set {a^r | gcd(r, phi(n)) = 1}, i.e. once we find 1 PR, we can find the rest with this

Warning, U_n is often not cyclic
U_8 = 1, 3, 5, 7 with orders 1, 2, 2, 2
Since none have order phi(8) = 4, there are no primitive roots mod 8 and U_8 is not cyclic

If U_n is cyclic, i.e. U_n ~-> C_m, where m = phi(n)
Then the number of PRs is the number of r’s that we can put ontop of a^r
Where gcd(r, phi(n)) = 1
So the number of PRs is phi(phi(n))

Lemma: Criterion for PR
a is a PR mod n IFF a^{phi(n) / q} =/= 1 (n)
For all primes q | phi(n)

a in U_n, the possible orders it can have are d’s where d | phi(n)
E.g. order(a) = phi(n) => U_n = <a> i.e. cyclic and a is a PR

Proof
=> Let a be a PR mod n, ie. ord(a) = phi(n), thus, a^phi(n)/q =/= 1 mod n since phi(n) / q < phi(n), i.e. if it did, a would have a smaller order and would not be a PR
<= Suppose a^phi(n)/q =/= 1 mod n for all primes q | phi(n)
Now, for contra, suppose a not PR, i.e. ord(a) = d where d | phi(n) and d < phi(n)
Write phi(n) = dk, k > 1, let q = prime factor of k
phi(n) / q = dk / q
a^{phi(n)/q} = a^dk/q = (a^d)^k/q = 1^k/q = 1
Which contradicts our supposed claim, therefore a is PR.

Example
n = 19, phi(n) = 18
a = 2, is it a primitive root? Could try to take 2, 2^2, 2^3, …, 2^18 = 1 (has to be 1 by Euler)
If we don’t hit a 1 earlier its a PR, but this takes a while
Consider prime divisors of 18 instead, 18 = 2*3^2, only need to consider q = 2 or 3
Criterion
2^18/2 = 2^9 = 512, and 2^18/3 = 2^6 = 64
By method of squaring
2, 2^2 = 4, 2^4 = 16 = -3, 2^8 = 9, 2^9 = 18 = -1 mod 19, so not 1 mod 19
2^6 = 2^2 * 2^4 = -12 = 7 mod 19, so not 1 mod 19
Therefore, 2 is a PR mod 19

Theorem
If p = prime, then U_p is cyclic.

Theorem
If p = odd prime, then U_{p^e} is cyclic for all e

March 12
Recall that for Finite Abelian Group A with |A| = N
Then for any a in A, a^N = e
If a^m = e, then ord(a) | m
ord(a) | N

Cyclic group C_m = <g>

Lemma
ord(g^r) = m / gcd(r,m)
where r mod m
let l = gcd(r, m), let m = ld and r = ls
Recall that gcd(r/l, m/l) = 1
So we have
ord(g^r) = m/l = d

Proof
(g^r)^d = (g^r)^m/l = g^m ^ r/l = e^r/l = e^s = e
So g^r^d is the identity, so ord(g^r) | d

If e = (g^r)^n = g^rn, then ord(g) | r n, i.e.
m | r n, remove l on both sides
m/l | r/l * n,  and since gcd(r/l, m/l) = 1
m/l | n, then d | n and n >= d, i.e. n must be a multiple of d
So ord(g^r) = d (any other n would be larger)

In particular, the orders of elements g^r in C_m are divisors d of m
For given d | m, take ord(g^r) = d = m/l, take r = ls, and since r mod m is what we care about, we only care about s mod m/l = d and want gcd(s, d) = 1, i.e. phi(d) choices of r

Lemma, number of elements of order d in C_m is phi(d)

Example
C_15 = <g> = {g, g^2, …, g^15 = e}
d | 15, d = 1, 3, 5, 15
The corresponding number of elements g^r with ord(g^r) = d are
phi(1) = 1, phi(3) = 2, phi(5) = 4, phi(15) = 8
Sums up to 15 as expected

Recipe is: given d | m, take l = m/d, take r = ls where s can be varied for any s mod d and gcd(s, d) = 1

Elements of order d = 3
L = 15/3 = 5
R = L*s where s mod 3 and gcd(s, 3) = 1, so s = 1, 2
R = 5, 10
So g^5 and g^10 have order 3, i.e. g^15 = g^30 = e

Elements of order d = 5, phi(5) = 4
L = 15/5 = 3
R = L*s where s mod 5 and gcd(s, 5) = 1, so s = 1, 2, 3, 4
R = 3, 6, 9, 12
So g^3, g^6, g^9, g^12 have order 5

Since |U_n| = phi(n), the possible orders of elements in U_n are divisors d such that d | phi(n)

If A is finite abelian group with |A| = N, and a in A such that ord(a) = N
Then, A is cyclic, A = <a>

Definition, if a in U_n has ord(a) = phi(n), then a is a primitive root mod n and U_n = <a> is cyclic

Applications of PR
Suppose n = 31 (prime)
Want to solve x^21 == 16 mod 31
Suppose a is a PR mod 31, since U_31 = <a> is cyclic, we know there exists at least 1 PR

Write
Every x is x = a^r for some r
And 16 = a^s for some s, since a^something equals everything mod 31, since cyclic
x^21 = a^21r == 16 == a^s mod 31
I.e.
a^{21r - s} == 1 mod 31
So ord(a) | 21r - s, and we know that ord(a) = 30 (since a generates C_31)
So 21r - s == 0 mod 30
Notice the shift from U_n mod n to C_m mod m where m = phi(n)
21r == s mod 30
Need to compute a = ? (the PR), and find s such that a^s == 16 mod 31
Solve for r

To find a, use PR criterion, i.e. check a^{30/q} for primes q | 30, i.e. a^6, a^10, a^15
a = 3 works as a PR
Write 16 = 3^s, and x = 3^r, i.e. x^21 = x^21r == 3^s mod 31
I.e. 21r == s mod 30


March 15
U_n = (Z/nZ)^x, when is U_n cyclic, if so, U_n = <a> where there are primitive roots a


Theorem
If p = prime, then U_p is cyclic.

Proof
In fact, we will show that for any d | p-1, number of elements a in U_p of order d is phi(d)

Recall that C_m cyclic group of order m, then the number of elements a in C_m of order d | m is phi(d)

If we show this to be true, since phi(p-1) >= 1, we will have at least one element a in U_p with order p-1, i.e. a generator for U_p, so cyclic

Now let's prove it.
Let Omega_d = {a in U_p | ord(a) = d}
Let omega(d) = |Omega_d| >= 0 (we want to show that this is equal to phi(d))
Know that U_p = Union_{d | p-1} Omega_d (since every element has some order, and that order must divide phi(p) = p-1), so we have
|U_p| = Sum_{d | p-1} omega(d) = p-1

Recall that Sum_{d | n} phi(d) = n. So
sum_{d | p-1} phi(d) = p - 1

Take the difference
0 = sum_{d | p-1} (phi(d) - omega(d))

WTS that phi(d) >= omega(d) for all d (i.e. all terms are >= 0, so must equal 0)

if ord(a) = d, then a is a root of the equation
x^d - 1 == 0 mod p

So Omega_d subset roots of (x^d - 1) == 0 mod p
Either
- Omega_d = empty, then omega(d) = 0 and phi(d) >= omega(d)
- Omega_d not empty, take a in Omega_d, then,
{a, a^2, ..., a^d-1, a^d = e} must be a set of d distinct elements mod p
But by lagrange theorem, number of roots to x^d - 1 == 0 mod p is at most d
=> {a, a^2, ..., a^d = 1} is the set of roots of x^d - 1 == 0 mod p (since all are distinct and the poly can only have d roots)
This set is the cyclic group <a> subset U_p
We know that Omega_d subset <a> = C_d subset U_p
Recall that C_d has exactly phi(d) elements
Therefore |Omega_d| = phi(d)

i.e. omega(d) <= phi(d), so omega(d) = phi(d) for all d


Theorem
If p = odd prime, then U_{p^e} is cyclic for all e >= 1

a mod p, a mod p^2, a mod p^3, ..., a mod p^e
gcd(a, p^e) = 1 IFF gcd(a, p) = 1
Basically, we have a mapping:
U_p^e -> U_p^{e-1} -> ... -> U_p^2 -> U_p
which just takes mods of [a]_p^e -> [a]_p^{e-1} -> ...

Notation:
ord_p(a) means ord(a) in U_p
ord_p^2(a) means ord(a) in U_p^2

Also note that each U_p^e is larger than U_p^{e-1}

1. Consider U_p^2.
Lemma
if a is p.r. mod p, i.e <[a]_p> = U_p
then either a or a + p is a p.r. mod p^2, i.e. [a]_p^2, or [a + p]_p^2

Proof of Lemma
Let a be a PR mod p
Let d = ord_p^2(a), so we have
a^d == 1 mod p^2
=> a^d == 1 mod p
=> ord_p(a) | d
=> p-1 | d

By Euler, we use that phi(p^2) = p(p-1)
a^phi(p^2) = a^{p(p-1)} == 1 mod p^2
=> ord_p^2(a) | p(p-1)
=> d | p(p-1)

Combining these 2 divisibility statements,
d = p(p-1) OR d = p-1
In case d = p(p-1), we have ord_p^2(a) = phi(p^2) so cyclic with a as a PR

In case d = p-1, we have a^{p-1} == 1 mod p^2
Consider a + p mod p^2
a + p == a mod p, i.e. a+p is a PR mod p
Repeat the euler and other step to get divisibility, we care only about
(a+p)^{p-1} == a^{p-1} + (p-1) p a^{p-2} mod p^2 (all other terms in expansion have p^2)

Since d = p-1, we have
== 1 - pa^{p-2} mod p^2
Since p /| a, we know that this is
=/= 1 mod p^2

So if ord_p^2(a) = p - 1, then ord_p^2(a + p) != p - 1, i.e. ord_p^2(a + p) = p(p-1)
So either a or a + p is a PR mod p^2

So U_p^2 is cyclic


March 17
2. Prove by induction on e >= 2, that U_p^e is cyclic
Assume U_p^e is cyclic, with a = PR mod p^e.
WTS U_p^{e+1} is cyclic, with a = PR mod p^{e+1}

Know that
ord_p^e(a) = phi(p^e) = p^{e-1}(p-1)

By Euler's
a^{p^{e-1} (p-1)} == 1 mod p^e
And
a^{p^{e-2} (p-1)} =/= 1 mod p^e
otherwise a not a PR mod p^e

By Euler's
a^{p^{e-2} (p-1)} == 1 mod p^{e-1}
So, we have
a^{p^{e-2} (p-1)} = 1 + kp^{e-1}
a^{p^{e-1} (p-1)} = (1 + kp^{e-1})^p
= 1 + p k p^{e-1} + pC2 (k p^{e-1})^2 + pC3 (k p^{e-1})^3 + ...
= 1 + k p^e + p(p-1)/2 k^2 p^{2e - 2} + O(p^{re - r})

Goal
Working p^{e+1}, know by Euler
a^{p^e (p-1)} == 1 mod p^{e+1}
To show that this is a primitive root, i.e. ord_p^{e+1}(a) = p^e (p-1)
Need to show that
a^{p^{e-1} (p-1)} =/= 1 mod p^{e+1}

Since e >= 2 and r > 2, we know that re - r >= e + 1, so O(p^{re - r}) == 0 mod p^{e+1}
Also note that p /| k, otherwise, it would be 1 mod p^e

== 1 + kp^e + 1/2 (p-1) k^2 p^{2e - 1} mod p^{e+1}
Since e >= 2, 2e - 1 >= e + 1, so there is a factor of p^{e+1} in our last term
== 1 + kp^e mod p^{e+1}
And since p /| k, we have
=/= 1 mod p^{e+1}

Let d = ord_p^{e+1}(a)
d | p^e(p-1) by Euler
So,
a^d == 1 mod p^{e+1}
a^d == 1 mod p^e
ord_p^e(a) | d
Since a is PR mod p^e,
phi(p^e) | d
p^{e-1}(p-1) | d

Therefore,
p^{e-1} (p-1) | d | p^e (p-1)
So it must be one or the other, and we just shown that its not p^{e-1} (p-1)
So d = p^e (p-1), i.e. a is still a PR mod p^{e+1}
So done.


When is U_n cyclic?
n = p1^e1...pr^er
CRT:
Z/nZ -~> Z/p1^e1Z x ... x Z/pr^erZ
(Z/nZ)^x -~> (Z/p1^e1Z)^x x ... x (Z/pr^erZ)^x
Equal to
U_n -~> U_p1^e1 x ... x U_pr^er

Have not yet looked at U_2, suppose n is odd for now, then we know that all of
U_p1^e1, ..., U_pr^er are all cyclic

Lemma
The product C_r x C_s is cyclic iff gcd(r, s) = 1

We can see that for the set above, it translates to
C_phi(p1^e1), ..., C_phi(pr^er)
C_p1^{e1 - 1}(p1 - 1), ..., C_pr^{er - 1}(pr - 1)
So, in general, since all the (pi - 1)'s are even, the gcd between all of them is usually not 1. I.e. most U_n are not cyclic

Proof of Lemma
<=
Write
C_r = <a> = {a, a^2, ..., a^r = e}
C_s = <b> = {b, b^2, ..., b^s = e}
1 = gcd(r,s) = ru + sv for some integers u, v

Consider element (a, b) in C_r x C_s
WTS (a, b) is a generator in C_r x C_s

Consider
(a, b)^sv = (a^sv, b^sv)
= (a^sv, e)
Note that sv = 1 - ru
= (a^{1 - ru}, e)
= (a, e)
So (a, e) can be written as a power of (a, b)

Similarly
(a, b)^ru = (e, b^ru) = (e, b)
So (e, b) can be written as a power of (a, b)

Say we want (a^x, b^y) for x, y
(a^x, b^y) = (a, b)^{svx + ruy}

So C_r x C_s = <(a, b)>

=> left as exercise


When is U_n cyclic for odd n?
If r >= 2, U_n cannot be cyclic, since phi(p1^e1) and phi(p2^e2) are both even numbers regardless of e1 and e2. Requires n = p^e to be cyclic. Some other powers with U_2 x U_p^e, ...


If gcd(r, s) = 1, then C_r x C_s = C_rs is cyclic
How do we get from C_rs to C_r x C_s?
Let say C_rs = <c>
Claim ord(c^s) = r
since we know c^rs = e, i.e. ord(c^s) | r
If ord(c^s) = d < r, then
(c^s)^d = e with sd < sr
i.e. ord(c) = sd < sr, which is impossible since C_rs is cyclic and generated by c
So ord(c^s) = r, and similarly ord(c^r) = s

So we have a map
C_rs -> C_r x C_s
c -> (c^s, c^r)
c^t -> (c^st, c^rt)

So if gcd(r,s) = 1, then C_r x C_s -~> C_rs

Example
30 = 2 * 3 * 5
C_30 -~> C_2 x C_15 -~> C_2 x C_3 x C_5
-~> C_3 x C_10
-~> C_5 x C_6

Can also build it up as far as possible
C_2 x C_2 x C_3 x C_5 x C_7
-~> C_2 x C_6 x C_5 x C_7
-~> C_2 x C_30 x C_7
-~> C_2 x C_210
Cannot combine further since gcd(2, 210) = 2 != 1

Apply this to U_n, suppose n odd
U_n -~> U_p1^e1 x ... x U_pr^er
-~> C_phi(p1^e1) x ... x C_phi(pr^er)

For each p^e, have
C_phi(p^e) = C_p^{e-1}(p-1) = C_p^{e-1} x C_{p-1}
The first term cannot be broken further but the second one can


Look at orders of elements in
C_r x C_s

C_12 ~-> C_4 x C_3
C_4 = <a> with orders 1, 2, 4 (the divisors of 4)
{a, a^2, a^3, a^4 = e}
Orders 4, 2, 4, 1
C_3 = <b> with orders 1, 3 (divisors of 3)
{b, b^2, b^3 = e}
3, 3, 1

Whats the order of (a^x, b^y) in C_12?
(a, b) has order 12
(a^2, b) has order 6
In general, ord(c, d) = lcm(ord(c), ord(d)) = l
c^l = e (since l is a multiple of ord(c))
d^l = e (since l is a multiple of ord(d))
and we can check that no smaller one works


March 19
If p odd, then U_p^e cyclic and
|U_p^e| = phi(p^e) = p^{e-1} (p-1)
U_p^e ~-> C_phi(p^e)

Theorem
If p = 2, U_2^e = cyclic IFF e = 1, 2
Note that |U_2^e| = 2^{e-1}
If e >= 3,
ord_{2^e}(5) = 2^{e-2}

U_2^e = { +- 5^i | 1 <= i <= 2^{e-2} }
i.e.
5^{2^{e-2}} == 1 mod 2^e
Basically just 1 power of 2 too soon

This is the structure of this entire group

Note
U_2^e -> U_4
by taking a mod 2^e -> a mod 4
5^i -> 1 mod 4 always
-5^i -> 3 mod 4 always

Lemma 1.
In A1 x ... x Ar, where Ai is a finite abelian group
a = (a1, ..., ar)
ord_A(a) = lcm(ord_A1(a1), ..., ord_Ar(ar))

Proof
Let k = ord_A(a), and l = lcm
a^l = (a1^l, ..., ar^l) = (1, ..., 1)
So k | l, but also know that
(1, ..., 1) = a^k = (a1^k, ..., ar^k)
=> a_i^k = 1 for all i
=> ord_A_i(a_i) | k for all i
=> l <= k

So l = k.

Recall
l = lcm(m,n) IFF lZ = mZ intersection nZ
lcm(m1, ..., mr) IFF lZ = m1Z intesect m2Z intersect ... intersect mrZ

Suppose di | mi
then lcm(d1, ..., dr) | lcm(m1, ..., mr)

di | mi IFF miZ subset diZ
lZ = intersection_i miZ subset intersection_i diZ = l'Z
So l' | l

Corollary
If A1 x ... x Ar = A is cyclic
=>
gcd(Ai, Aj) = 1 for all i != j

Why?
Cyclic means A = <a> for some a in A with ord_A(a) = |A|

Possible orders: for a = (a1, ..., ar)
di = ord_Ai (ai) | |A_i| = mi
i.e. each coordinate has its own order in A_i world

Therefore,
ord_A(a) = lcm(d1, ..., dr) | lcm(m1, ..., mr)

Note that lcm(m1, ..., mr) < m1...mr IFF gcd(mi, mj) > 1 for some different i, j
i.e. lcm(m1, ..., mr) = m1...mr = |A| IFF gcd(mi, mj) = 1 for all i, j
otherwise we would have ord_A(a) < |A| i.e. its not cyclic

Recall C_r x C_s cyclic IFF gcd(r, s) = 1 is a case of this
C_rs -~> C_r x C_s

Now consider the CRT group
Theorem
U_n is cyclic IFF n = 1, 2, 4, p^e, 2 p^e (where p is odd)
i.e. PR mod n exists IFF n = 1, 2, 4, p^e, 2p^e

Proof
U_n ~-> U_2^f x product_{p^e || n, p odd} U_p^e

U_2^f is not cyclic if f >= 3
The Product has terms which each have order p^{e-1} (p-1)
So basically, only the ones above work (the 2p^e one works coz 4 works)

PR's are useful to solve x^a == b (n) if n has PR
If not, use CRT and do congruences mod pi^ei using PR's again and go back afterwards

If the pr is 2, then use mod +- 5's

================= END =======================




If no primitive roots, we have some good things
By euler, a^phi(n) == 1 mod n, a in U_n
Definition: group A is a finite abelian group
a^|A| = 1 for all a in A
the exponent of A e(A) is the smallest integer >= 1 such that a^{e(A)} = 1 for all a in A

e.g. exponent e(U_p^e) = phi(p^e)
e(U_8) = 2

In general
- e(A) = lcm( ord_A(a) )
- e(A) | |A|

lambda(n) = e(U_n), the universal exponent mod n
For odd p, lambda(p^e) = phi(p^e), since cyclic
and lambda(8) = 2

Better than Euler in the smaller cases
a^lambda(n) == 1 mod n for all a in U_n

Example
lambda(7*11), we have U_77 ~-> U_7 x U_11
phi(77) = phi(7) phi(11) = 6 * 10 = 60
For (a, b) in U_77, we know that ord(a) | 6, and ord(b) | 10
ord((a, b)) = lcm(ord(a), ord(b)) | lcm(6, 10) = 30

Thus, a in U_77, we know that a^30 == 1 mod 77
By Euler, we know that a^60 == 1 mod 77

lambda(n) = phi(n) if the orders of the decompositions have no common factors

In general
lambda(n) has U_n -~> U_2^f x product_{p^e||n, p odd} U_p^e

U_p^e = C_{p^{e-1} (p-1) = C_{p^{e-1}} x C_{p-1}

U_2^f = 1 if f = 1
= C_2 if f = 2
= C_2 x C_{2^{e-2}} if f >= 3

Basically universal exponent needs us to take the LCM of all the orders of elements in these groups. Specifically, for the product of cyclic groups, it needs to take the lcm of the generators

So the universal exponent lambda(n)
= lcm( {2^{e-2}, or 2, or 1}, p^{e-1}, p-1}

Theorem
n = Carmicheal IFF a^{n-1} == 1 mod n for all a in U_n
n = Carmicheal # IFF n squarefree and p|n => p-1 | n-1
Proof using universal exponent


Monday March 22
For A = A1 x ... Ar
we have
ord_A(a) = lcm( ord_Ai(ai) )
We know that
e(A) = lcm( e(A_i) ) = l
since
(a1, ..., ar)^l = (a1^l, ..., ar^l)
e(A_i) | l for all i, so
(1, ..., 1)
and we know that e(A) | l, now consider
1 = (1, ..., 1) = (a1, ..., ar)^e(A)
= (a1^e(A), ..., ar^e(A))
=> 1 = a_i^e(A) for all i
=> ord_{A_i} | e(A) for all i
=> lcm e(A_i) | e(A)

If A = <a> is cyclic, then a has order |A|, so e(A) = |A|

Since
n = 2^f * prod_odd p^e
e(U_n) = lcm( e(U_2^f), phi(p^e) )
U_2^f cyclic iff f = 1 or 2, otherwise
U_2^f -~> C_2^{f-2} x C_2

e(U_2^f) = 1 if f = 1
= 2 if f = 2
= 2^{f-2} if f >= 3

Better than Euler
a^lambda(n) == 1 (n)
Usually lambda(n) < phi(n), so easier to compute

Carmicheal
n s.t. a^{n-1} == 1 (n) for all a in U_n
n is Carmicheal IFF n is square free and p|n => p-1 | n-1

Proof
<=
a^{n-1} == 1 (n) IFF a^{n-1} == 1 (p) for all p | n (uses square free)
using p-1 | n-1, we get
a^{(p-1)k} == 1 mod p
By FLT, we know that
1^k = 1 == 1 mod p
so its true.

=>
Suppose a^{n-1} == 1 mod n for all a in U_n (definition of Carmicheal)
Recall that a^lambda(n) == 1 mod n for all a in U_n, and is the smallest integer where this occurs
=> lambda(n) | n-1
If p | n, assume p != 2, since 1 | anything.
then, we have p-1 | phi(n), since for odd p, p^e || n, phi(p^e) = p^{e-1} (p-1)
Also know that lambda(n) = lcm(2^k, phi(p^e)) | phi(n)
So we have
p^{e-1} (p-1) | lambda(n) | n-1 (from the first point)
So definitely p-1 | n-1

If e > 1, then, p | n-1 as well as p | n, which is impossible since then p | 1

Let's think of if theres a factor of 2
If there are other p factors, the p-1 (which is even) | n-1 (which then must also be even), so n is odd and 2 /| n
If n = 2^r? assume r >= 2
then 2 | lambda(n) = 2^some power | n-1, which is odd, so its impossible


===================== START =====================

Cryptography
Diffie Hellman Key Exchange
Let p = (large) prime
Let r = p.r. mod p, so that U_p = <r>

Key K will be some element in U_p
p and r are made public for all to see

Alice chooses exponent k_A mod p-1, recall that we have r^{p-1} == 1 mod p
computes y_A = r^{k_A}
Bob chooses exponent k_B mod p-1, computes
y_B = r^{k_B}

Alice knows k_A, p, r, and y_{k_B}
computes y_B^{k_A} = r^{k_B}^{k_A} = r^{k_A k_B}
Similarly, Bob computes
y_A^{k_B} = r^{k_A k_B}

(note that all these operations are mod p)
Now they share a key K in U_p

Security from the difficulty of computing discrete logarithms
i.e. if you know p, r, r^k, what is k?
Computationally difficult since no one has an efficient algorithm

Basic ideas
Take PT message, unicode it
then block size them together
i.e. 4 digit integers now

Need a prime bigger than biggest block integer, i.e. p > 3737
This makes it so that block <-> block mod p, i.e. their own residues

Encode by taking B -> B^e mod p
Decode by taking f s.t. ef == 1 mod p-1, so we have
(B^e)^f = B^ef = B^{1 + k(p-1)} == B mod p


March 24
Can solve for decryption exp f by solving
ef + (p-1)k = 1
using extended euclid algo

RSA Public Key Encryption
Alice and Bob, public channel has nA, eA, nB, eB
nA = pA qA, which are 2 large primes
eA = encrypting exponent, will be taking P^{eA} mod nA
So want gcd(eA, phi(nA)) = 1

Bob takes PT message P, and takes cA = P^{eA} mod nA to be the cipher text
Alice knows nA = pA qA, i.e. knows phi(nA) = (pA - 1)(qA - 1)
knows fA s.t. eA fA == 1 mod phi(nA), again by the euclid algo

So Alice can compute
cA^fA = (P^eA)^fA = P^{1 + k phi(nA)} == P mod nA

To get fA from eA, and nA, requires factoring nA into its 2 primes pA, qA, which is difficult


March 26
Quadratic Residues
What numbers in U_n = (Z/nZ)^x are squares?
Q_n = {a in U_n | x^2 = a has a solution x in U_n}

Examples
n = 7, U_7 = {1, 2, 3, 4, 5, 6} = {1, 2, 3, -3, -2, 1}
Square em
{1, 4, 2, 2, 4, 1}
So Q_7 = {1, 2, 4}

If a, b in Q_n, then ab in Q_n
a = r^2, b = t^2, then ab = (st)^2
and st is in U_n since gcd(s, n) = gcd(t, n) = 1

If a in Q_n, then a^{-1} in Q_n (exists since a in Q_n subset U_n)
a = s^2 then a^{-1} = (s^{-1})^2
And s in U_n, so s^{-1} in U_n as well

Thus, Q_n subset U_n is a subgroup [Definition: G is a group and H is a subgroup if H is a non-empty subset closed under product and under inverse.]

U_n -~> U_{2f} x prod_{p | n, p odd} U_{p^e}
Square both sides
a = s^2 under U_n, and a = (a1, ..., ar) on the product side
along with s = (s1, ..., sr)
Thus, Q_n -~> Q_{2f} x prod_{p | n, p odd} Q_{p^e}

Essential point is to understand Q_{p^e} for odd p and Q_{2^f}

Lets look at
Squares in U_{p^e} = <g> where g is a PR mod p^e
Squares in U_p = <g> where g is a PR mod p

U_p = <g>
Clear that g^2 in Q_p, and in general g^{2r} in Q_p

So we have
<g^2> subset Q_p subset <g> = U_p

Actually <g^2> = Q_p
Note, impossible for g^{2r} = g^{2s+1}, otherwise it would mean
g^{2(r-s) - 1} == 1 mod p^e
ord(g) | 2(r-s) - 1, but this is odd
ord(g) = phi(p^e) = (p-1)p^{e-1} which is even

So we have
U_p^e = {g^even} union {g^odd}
= Q_p^e union {g^odd}

Since {g^even} -~> {g^odd} (by multiplying by g)
|Q_{p^e}| = 1/2 phi(p^e) = p^{e-1} (p-1)/2

Definition
Legendre Symbol
p is odd prime. The legendre symbol is (a / p) (as a fraction, but not a fraction)

(a / p) = {
- 1 if a in Q_p
- -1 if a not in Q_p
- 0 if p | a
}

Example
(1 / p) = 1 for any p, since 1 is always in Q_p
(a / 7) = {
- 1 if a in {1, 2, 4}
- -1 if a in {3, 5, 6}
}

Everything depends on the primitive root g, but we don't care what g is

Facts:
1. (g^r / p) = (-1)^r
2. (ab / p) = (a / p) (b / p)

1 stems from the fact that Q_n = {g^even} and the rest are not in Q_n
Proof of 2:
a = g^r, b = g^s
(a / p) (b / p) = (g^r / p) (g^s / p)
= (-1)^{r + s}
= (g^{r+s} / p)
= (ab / p)

So Legendre Symbol is multiplicative

Recall that
x^2 == -1 mod p has a solution IFF p == 1 mod 4

Basically we're looking for
(-1 / p), if its 1 then -1 is a square, otherwise its not

-1 = g^r
Also recall that x^2 == 1 mod p only has solutions x = 1, x = -1
Consider
(g^{(p-1)/2})^2 = g^{p-1} == 1 mod p
So g^{(p-1)/2} must be one of the solutions +-1, but the order of g is p-1, so g^{p-1} is the first power where it equals 1, so g^{(p-1)/2} == -1 mod p

(-1/p) = (g^{(p-1)/2} / p) = (-1)^{p-1 / 2}
= 1 if p-1 / 2 is even, i.e. p == 1 mod 4
= -1 if p-1 / 2 is odd, i.e. p == 3 mod 4


March 29
U_2 = {1} = Q_2
We'll consider 2^f later

Theorem
There are infinitely many primes p == 1 mod 4

Proof
Suppose not, make finite list of all primes 1 mod 4: p1, p2, ..., pr
Aiming for a q such that q = 3 mod 4 but also (-1 / q) = 1
Consider
m = (2p1p2...pr)^2 + 1
m is odd (first term is even due to the 2 and + 1 so odd
So exists q | m, where q is an odd prime

q cannot be in the list p1, ..., pr since otherwise, it would divide the first term, so q | 1.
So q == 3 mod 4.

Also have
(2q1q2...qr)^2 + 1 == 0 mod q (from q | m)
So (...)^2 == -1 (q)
So -1 is a square mod q. i.e. (-1 / q) = 1
i.e. p == 1 mod 4 and p == 3 mod 4 so we have a contradiction


Computing Legendre Symbol in Efficient manner

We know that -1 = g^{p-1 / 2}
Let (a / p) = (g^r / p) = (-1)^r
where a = g^r
Combining these
(a / p) = (g^{p-1 / 2})^r = (g^r)^{p-1 / 2} = a^{p-1 / 2}

Theorem: Euler's criterion
(a / p) == a^{p-1 / 2} mod p

Lets say we want to find all squares Q_p
One way is to take all even powers of a PR g, but that requires a PR g to begin with (hard coz discrete log problem)
Another way is to square every element of U_n and lookup
With this Euler's criterion, it becomes simpler to compute the power under the mod and be able to see if "a" is a square (i.e. (a/p) = 1)

Example
(5 / 23), is 5 in Q_23?
(5 / 23) == 5^{11} mod 23
5^2 == 2 mod 23
5^4 == 4 mod 23
5^8 == 16 mod 23
5^11 == 16*2*5 == 160 == -1 mod 23
So 5 not in Q_n

Deeper Results
Gauss's Lemma
Consider U_p = {1, 2, 3, ..., p-1}
= {-(p-1)/2, ..., -2, -1, 1, 2, ..., (p-1)/2}
Call the 2 halves N and P (for negative and positive)
N = -P

Take a in U_p
Consider aP = {a, 2a, 3a, ..., (p-1)/2 * a}
aP intersect N (which elements go into the N range
Define mu = | aP intersect N |

Lemma:
(a / p) = (-1)^mu

Proof
Positives P, consider x, y in P, with x != y
Take some a in U_p
ax != ay since the inverse of a exists
Can ax == -ay? No.
Would say that p | ax + ay = a(x + y)
Since a in U_p, p | (x + y)
We know that
3 <= x + y <= p - 1
So its impossible for p | x + y since x + y is too small

Thus the p-1 / 2 elements of aP land in distinct bins {+-1}, {+-2}, ..., {+- p-1 / 2}
So every bin gets exactly 1 element of aP

So aP = {eps_1 1, eps_2 2, ..., eps_(p-1 / 2) p-1 / 2}
Where each eps_i is either +-1

Take the product
a^{p-1 / 2} prod_{c in P} c = a^{p-1 / 2} * (p-1 / 2)!

From above we know that this is also equal to
= (-1)^mu (p-1 / 2)!

Cancel factorials
(a / p) = a^{p-1 / 2} = (-1)^mu


March 31
Euler’s criterion
(a/p) == a^{p-1 / 2} mod p

Gauss’ Lemma
p odd prime, write the U_p residues as N and P
Take a in U_p, consider | aP intersect N | = mu
(a / p) = (-1)^mu
I.e. a is square if even number of aP fall into N, and not square otherwise

In practice, since p can be very large, we would need to do p-1 / 2 multiplications and checks to compute this mu, but theoretically, this is quite useful

Consider a = 2, (2 / p)
Corollary (2 / p) = (-1)^{(p^2 - 1) / 8}
If p is odd, then one of p-1 or p+1 is 0 mod 4, and the other is 2 mod 4. So (p-1)(p+1) = p^2 - 1 is divisible by 2*4 = 8

Consider 2P = {2 * 1, 2 * 2, ..., 2 * (p-1)/2}
= {2, 4, 6, ..., p-1}
Reduce these into sets N and P
any elements > (p-1)/2 go into N, so exactly 1/2 of these elements go into N, but what if theres an odd number of elements?

If p == 1 mod 4, i.e. p-1 / 2 is even, we have an even number of elements so (p-1)/4 elements
So in this case, (2 / p) = (-1)^{(p-1) / 4}

If p == 3 mod 4, we have a bad middle split, where (p-3)/2 is in P, but p+1 / 2 is in N, so
|2P intersect P| = (p-3)/4 and
|2P intersect N| = (p-1)/2 - (p-3)/4 = (p+1)/4

Claim (2 / p) = (-1)^{ (p^2 - 1) / 8 }
If p == 1 mod 4, then p + 1 == 2 mod 4, i.e. (p+1)/2 is odd
and if we raise +-1 to the odd power, it doesnt change so we have:
(2/p) = (2/p)^{(p+1)/2} = (-1)^{(p-1)(p+1) / (4*2)} = (-1)^{(p^2 - 1)/8}
Same thing if p == 3 mod 4, p-1 == 2 mod 4, so (p-1)/2 is odd
(2/p) = (2/p)^{(p-1)/2} = (-1)^{(p+1)(p-1) / (4*2)} = (-1)^{(p^2 - 1)/8}

Equivalently
(2 / p) = 1 IFF p == +-1 mod 8

Now, given a giant prime, all we need to check is if p == +-1 mod 8 to see if 2 is a square


Quadratic Reciprocity
Theorem
p, q are distinct odd primes
(p / q) (q / p) = (-1)^{(p-1)/2 * (q-1)/2}

Why is this amazing?
(p / q) looks at whether p falls into the group Q_q subset U_q. p is just some random number with nothing to do with q or U_q

Even though primes are seemingly unrelated, there is some relation between if p in Q_q and if q in Q_p subset U_p

U_q and U_p are unrelated in size, but there is some connection between them

Note: if either p == 1 mod 4 or q == 1 mod 4, one of the exponents turns even so the entire thing is equal to 1
Therefore
(-1)^{(p-1)/2 (q-1)/2} = -1 IFF p, q == 3 mod 4

Also note that if at least one is 1 mod 4, we have:
(p/q) = (q/p), since the product must equal 1

Examples
(5 / 23), since 5 is 1 mod 4, we know that:
(5 / 23) = (23 / 5) = (3 / 5), by reducing
= (5 / 3) = (2 / 3) = -1, since 2 is not a square of any element in U_3

(137 / 911) = (911 / 137) = (89 / 137) = (137 / 89) = (48 / 89)
The quadratic repricocity only applies to odd primes p, q. But we can factor and use the fact that legendre symbols are multiplicative
= (16/89) (3 / 89) = (4^2 / 89) (89 / 3)
= 1 (2 / 3)
= 1 (-1) = -1

There might also be cases with (2/p), but then just use the rule:
(2 / p) = (-1)^{(p^2 - 1)/8}

This makes all legendre symbols easy to calculate

Proof of quadratic reciprocity
Conjectured by Euler 1783
Proved by Gauss 1795
Many different proofs of this theorem, Gauss found quite a few of these
Eisenstein's Proof in 1844

Idea: use Gauss's lemma (a/p) = (-1)^mu
odd primes p, q
P = {1, 2, ..., (p-1)/2}, N = -P
Q = {1, 2, ..., (q-1)/2}, -Q

mu = |qP intersect N|
(q / p) = (-1)^mu

Look more carefully at set qP intersect N
To get element in this set, we need some x in P with qx in N
i.e. qx == n mod p for some n in N
i.e. qx = n + py for some y in Z
Looking for a solutions with x in P, n in N and y in Z
Count the number of distinct x's in solutions

Amazing fact: y must be in Q.

April 5
Recall
Euler's criterion: (a/p) == a^{(p-1)/2} mod p
Gauss's lemma: (a/p) = (-1)^mu

Eisenstein's Proof of Quadratic reciprocity
Suppose some n in N = -P.
ax == n mod p for some x in P (we're looking at the space of aP intersect N)

Take the case a = q
qP intersect N
If its nonempty, we have
qx == n mod p, with x in P, and n in N

qx = n + py, for some integer y in Z
qx - py = n

1. If this has a solution for some x and n, y is unique
2. In fact, y in Q = {1, 2, ..., (q-1)/2}

Given x in P and n in N, solve for y
n in {-(p-1)/2, ..., -2, -1}
0 < q/p * x - n/p = y
<= q/p * (p-1)/2 + (p-1)/(2p)
= q/2 - q/2p + 1/2 - 1/2p
= (q+1)/2 - (q+1)/2p
= (q+1)/2 * (p-1)/p
= (q+1)/2 * (1 - 1/p)
< (q+1)/2

but since y is an integer
y <= (q-1)/2
so y in Q

mu is the number of integer solutions (x, y, n), with x in P, y in Q, n in N, to
qx - py = n

consider lambda(x, y) = qx - py
Want lambda(x, y) = n

Geometric interpretation
Consider a grid box in 2D coords, running from x in (1, ..., (p-1)/2) and y in (1, ..., (q-1)/2)
Want
qx - py = n
y = q/p x - n/p, which is just some line on the graph

Hint: don't think about the points where lambda lines cut the rectangle
Think qualitatively, just keep track of algebra (line slope might be different depending on q, p)

The set we care about (qP intersect N) is:
-(p-1)/2 <= lambda(x, y) < 0
Equivalently
-p/2 < lambda(x, y) < 0

As we go up in the graph, lambda(x, y) decreases coz -py
As we go right, lambda(x, y) increases coz qx

lambda(x, y) = 0 means that qx = py, which has no integer solutions since x < p and y < q

whatever the slope is, the line lambda(x, y) = -p/2 is higher than lambda(x, y) = 0

Interested in the lattice points that fall between these lines

Let's look in Q space
nu = |pQ intersect (-Q)|
(p/q) = (-1)^nu

-q/2 < py - qx = m < 0
0 < lambda(x, y) < q/2
for m in -Q
So there are some lattice points between lambda(x, y) 0 and q/2, and the number of them equals nu

There are (p-1)/2 * (q-1)/2 points in this box in total

Let's call the points > q/2 as B and < -p/2 as A

(p-1)/2 * (q-1)/2 = mu + nu + |A| + |B|
Fact:
|A| = |B| and therefore,
(-1)^{(p-1)/2 * (q-1)/2} = (-1)^mu (-1)^nu (-1)^{|A| + |B|}
= (-1)^mu (-1)^nu

This concludes to quadratic reciprocity, Now to show the fact
Proven by flipping the rectangle, by transforming
x' -> (p+1)/2 - x
y' -> (q+1)/2 + y
Flips on x and y axis, claim that A swaps with B, i.e. same size

Recall that
A is lambda(x, y) < -p/2
Let's say x, y in A,
lambda(x', y') = qx' - py'
= q( (p+1)/2 - x ) - p( (q+1)/2 - y )
= py - qx + q/2 - p/2
= -lambda(x, y) + q/2 - p/2
Plug in the line lambda(x, y) = -p/2
= q/2
So the line seperating A from mu + nu goes to line describing edge of B

Same thing in reverse, so we can conclude that |A| = |B|

April 7
p odd prime, squares Q_p subset U_p
Efficient way to compute (a/p) legendre symbols, i.e. if a given number is a square

Consider any n, want to understand squares Q_n subset U_n
By CRT, n = 2^f prod_{p | n} p^e
Z/nZ -~> Z/2^fZ x prod_{p | n} Z/p^e Z
U_n -~> U_2^f x prod_{p | n} U_p^e
Q_n -~> Q_2^f x prod_{p | n} Q_p^e

We understand Q_p, what about Q_p^e or Q_2^f?
Lemma: a mod p^e in Q_p^e IFF a mod p in Q_p
Proof
g = PR mod p^e (exists since U_p^e = <g> cyclic)
Recall that Q_p^e = {g^2r}, i.e. the even powers of g
U_p^e = {g^i | 1 <= i <= phi(p^e)}

Can map this to Q_p by taking a mod p^e and just modding it by p instead
Q_p^e -> Q_p
U_p = <g> = {g^i | 1 <= i <= phi(p)}

g^i has i even makes sense
In U_p^e, we consider i mod phi(p^e) = p^{e-1} (p-1)
so we mod by an even number
Same thing in U_p, with i mod phi(p) = p-1 which is still even

So basically, g generates both U_p and U_p^e, and is a square if its even, so the lemma holds


Now let's consider U_2^f and Q_2^f
If f = 1, then we have U_2 = {1}
If f = 2, then we have U_4 = {+-1}
If f = 3, then we have U_8 = {1, 3, 5, 7} = {+-1, +-3}

U_2^f is not cyclic for f >= 3

Proposition: If f >= 3, then U_2^f = { +- 5^i | 1 <= i <= 2^{f-2} }
which is strange since phi(2^f) = 2^{f-1} not 2^{f-2}
we see that ord(5) = 2^{f-2}, i.e. 5^2^{f-2} == 1 mod 2^f

5 is ALMOST a PR mod 2^f

Proof
By Euler, a^{2^{f-1}} == 1 mod 2^f
So ord(5) | 2^{f-1}
i.e. ord(5) = 2^k for some k

Lemma: 2^{n + 2} || 5^2^n - 1
Proof of Lemma: induction on n
n = 0, then 2^{0 + 2} = 4 || 5^2^0 - 1 = 4
Assume 2^{n+2} || 5^2^n - 1 for some n
Consider n + 1
5^{2^{n+1}} - 1 = (5^{2^n})^2 - 1 = (5^2^n + 1)(5^2^n - 1)
We know that 2^{n+2} exactly divides the second term, and the first term is even, but we want to show that
2 || 5^2^n + 1
Write it as
5^2^n - 1 + 2 = 2^{n+2} k + 2, where k is odd from our induction
= 2(2^{n+1} k + 1)
Since n >= 0, n+1 >= 1, so the inside brackets is odd, and we have
2 || 5^2^n + 1

Working in U_2^f, want to know when 2^f || 5^something - 1
By our lemma, we have
2^f || 5^{2^{f-2}} - 1
so ord(5) = 2^{f-2}

In U_2^f, where the order of the group is 2^{f-1}
Consider { 5^i | 1 <= i <= 2^{f-2} }
Only half as many elements as we need
Consider { -5^i | 1 <= i <= 2^{f-2} }
Gives us total of 2^{f-1}

So U_2^f = { +-5^i | 1 <= i <= 2^{f-2} }

Now we look at Q_2^f subset U_2^f
Look at any element in U_2^f, it has the form
+- 5^i
Squared, it becomes
5^{2i}
So Q_2^f = { 5^{2i} | 1 <= 2i <= 2^{f-2} }
So a total of 2^{f-3} squares

Now let's map U_2^f -> U_8 = {+- 5^i | i <= i <= 2^1} = {+-5, +- 25}
= {+- 1, +- 5}
Q_8 = { 1 }

Conclude that f >= 3, then a in Q_2^f IFF a == 1 mod 8
If f = 1, then Q_2 = U_2 = {1}
If f = 2, then Q_4 = {1}, since U_4 = {+- 1}

General answer, Q_n subset U_n
a in Q_n IFF (a / p) = 1 for all odd p | n, and a == 1 mod 8 if f >= 3, a == 1 mod 4 if f = 2, and a == 1 mod 2 for f = 1

Suppose a in Q_n. How many square roots are there?
We know a = s^2 for some s in U_n, want to know how many s's there are
Suppose we have
s_1^2 = a mod n
s_2^2 = a mod n
Since we're in U_n, everything has an inverse, so we have
(s_1 s_2^{-1})^2 = 1 mod n

x^2 == a mod n
Solutions differ by root of x^2 == 1 mod n
So the number of solutions to (s_1 s_2^{-1})^2 == 1 mod n is equal to the number of solutions to x^2 == 1 mod n

Solutions mod n correspond to solutions mod 2^f and solutions mod p^e

There are 2 solutions mod p^e if (a / p) = 1
Mainly since we are looking for a = g^{2r}, and the only solutions are
s = g^r and s = -g^r

For f >= 3, U_8 = {1, 3, 5, 7}, everything square is 1
So 4 solutions if f >= 3, and f solutions if f = 2 or f = 1

So the number of solutions x, to x^2 == a mod n is the product of the number of solutions to 2^f and to p^e for all odd p | n


Basic Question
d degree polynomial f(x) = a_n x^d + ... + a1 x + a0, with a_i in Z
solve for integer solutions to f(x) = 0
Look mod n

Example
5 x^17 + x^3 + 17x^2 + 2
Look mod 2
x^17 + x^3 + x^2 == 0 mod 2
x must be even

Basically if there is an integer solution, there will be a solution mod n for any n
Integer solution exists => solution mod n for all n
<= direction is false. Exists polynomials where there is a solution mod n for all n, but no integer solution

f(x) = (x^2 - 13)(x^2 - 17)(x^2 - 221) = 0
claim has no integer solutions but f(x) == 0 mod n has a solution for every n


