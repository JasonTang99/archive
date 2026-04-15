---
course: "MAT315"
title: "MAT315 - Notes Part 2"
tags: [undergrad, notes]
---

Steve Kudla
Number Theory: Study of the integers.

Primes: the boys
b|a if a = b*c where c in Z, i.e. b divides a

for all n
n = 1 * n
n = (-1) * (-n)
ignore negatives for primes

Primes thin out as the numbers get larger, Prime Number Theorem: the n-th prime in size is about nlogn digits
Prime pattern is irregular, no formula just yet.
But there are infinite number of primes (euclids)
Only 1 even prime, so any prime + 1 is not a prime (except 2).
Twin primes, proof of inifinite number is famous, open problem
Are there infinitely many primes that are 1 more than a square (n^2 + 1)

Thm: for all n not equal to 0 and 1 has a unique factorization of prime numbers.
Key problem: given n, find prime factorization. and is it a prime

Applications:
Cryptography - encryption/encoding and decryption/decoding
RSA - choose 2 large primes p and q, multiply them into n = pq. Use n to encode said message, to decode requires p and q. Want large so that it is very hard to find prime factorizations of it, i.e. p and q. n is public key, p and q are the private key.

Well ordered principle is an axiom, C in N, C not empty, then C has least element
Induction: suppose P(n) for n in 1,2,3,...
Given 1. P(1) = True and 2. P(n) -> P(n+1)
Want to show C={n | P(n) false} in N is empty
Assume for contra, C is non empty, and C has a least element n0
n0 has to be bigger than 1, since our P(1) is true

P(n0-1) is not in C since n0 is the last one so now P(n0) is true, therefore our assumption is correct

Everything divides zero since everything times 0 is 0
comdiv (a,b) = {d | d|a and d|b where d >= 1}

0 in div(n) iff n = 0
div(0) = Z
if d in div(n), d <= |n| (since |n| = d|e| >= d)

comdiv(6, 16) = 1,2
div(6) = 1,2,3,6
div(16) = 1,2,4,8,16
Just the intesection

GCD(a,b) = max(comdiv(a,b)) < min(|a|, |b|)

Division Algorithm
a, b in Z, b>0, we want to know if b divides a. Then there are unique q and r, s.t.
a = qb + r
and 0 <= r < b

Pf. Let s={ a - bn | n in Z}
c = s intersect (Z >= 0)
claim is c not empty
Take n << 0
if a >= 0, we done cause take n = 0
if a < 0, we make n very large in either direction depending on sign of b
conclude by well ordered, c has least element r >= 0, then we get a - bq = r, i.e. a = bq + r
Claim r < b
assume r >= b
a-qb = r >= b
subtract b on all sides
a - qb - b = r - b >= b
Then this (r-b) is smaller than the lowest number, so that contradicts r being the smallest element, so r < b and we done.


gcd(a,b)
suppose b > 0, a is given
a = qb+r where 0<=r<b
1. comdiv(a,b) = comdiv(b,r)
2. gcd(a,b) = gcd(b,r)

Proof of 1
If d in comdiv(a,b) then d in comdiv(b,r)
d|a and d|b then d|b and d|r
so just need to show d|r
a - qb = r
de - q(df) = r
d(e-qf) = r
therefore d|r and comdiv(a,b) subset comdiv(b,r)

If d in comdiv(b,r) then d in comdiv(a,b)
d|b and d|r then d|a and d|b
so just need to show d|a
a = q(df) - dg
a = d(qf - g)
d|a
therefore comdiv(b,r) subset comdiv(a,b)
so proof of 1 is done

gcd(0,b) = b

Euclid's algorithm
gcd(153, 84)
since 153 = 84 + 69
= gcd(84, 69)
since 84 = 69 + 15
= gcd(69, 15)
since 69 = 4*15 + 9
= gcd(15, 9)
since 15 = 9 + 6
= gcd(9,6)
since 9 = 6 + 3
= gcd(6,3)
since 6 = 2*3 + 0
= gcd(3,0)
= 3

Multiples
d*Z = {nd | n in Z}
aZ + bZ = {am + bn | m,n in Z}
aZ + bZ = gcd(a,b)Z

Lemma: if b > 0 and a = qb + r, 0<=r<b, then aZ + bZ = bZ + rZ
proof: aZ + bZ subset bZ + rZ
bZ is already in there, so just aZ to worry about
am = (qb+r)m = mqb + mr
am + bn = mqb + mr + bn = b(mq + n) + r(m) so done
proof of other subset
r = a - qb
rn = an - qbn
which is the same multiple of a and b so we done

Now lets prove aZ + bZ = gcd(a,b)Z
(a,b) = (a1,b1)
(b,r) = (a2,b2)
then it loops through euclids
(a1,b1) -> (a2,b2) -> (a3,b3) -> ... -> (at, 0) -> at = gcd(a,b)
apply lemma
a1Z + b1Z = a2Z + b2Z = a3Z + b3Z ... = atZ + 0 = atZ = gcd(a,b)Z
q.e.d.

That was a hell of a ride

Collarary of this theorem: Given a,b the gcd(a,b) = am + bn for some m,n. Since gcd(a,b)Z = aZ + bZ, pick 1 for gcd(a,b) = am + bn
Let's find m and n in our gcd(153, 84) = 3
The euclid calculation is run backwards to get m and n
Start at 9 = 6 + 3
3 = 9 - 6
Want to eliminate the smaller one
3 = 9 - (15 - 9) = 2(9) - 15
3 = (69-4*15) - 15 = 69 - 5(15)
3 = 69 - 5(84 - 69) = 6(69) - 5(84)
3 = 6(153 - 84) - 5(84) = 6(153) - 11(84)

Least common multiple
lcm(a,b) = l
(aZ intersect bZ) = lZ
lcm(a,b) = ab / gcd(a,b), i.e. when we multiply there is an extra d that we need to remove.
Proof:
d = gcd(a,b)
a = de, b = df for e,f in Z
ab / d = dedf/d = def
it is a multiple of a (de) and of b (df)
But we also claim that it is the least multiple
we know that (from gcd) d = au + bv for integers u and v
Let c be an integer that is a multiple of a and b
c / def = cd / ddef = cd / ab = c(au + bv) / ab = cau / ab + cbv / ab = cu/b + cv/a in Z since previous line
c = def * m, showing that anything divisible by a and b is divisible by def
let l be the lcm, l = def * m. this says that if m >= 1, then l > def, but then l is supposed to be the least even though def is a common multiple, therefore contradicts and we are done.

Diophontine Equations
ax + by = c
a,b,c in Z
what is x, y in Z
Consider 3 = 6x + 34y
we explore over all possibilities 6Z + 34Z = gcd(6,34)Z = 2Z
and 3 is not in that set, so no solution

Thm. Given linear diophontine equation: ax + by = c. let d = gcd(a,b)
If d does not divide c: no solutions
if d does divide c: infinite solutions
Suppose (x,y) is one solution. This is known since c = ax0 + by0
Let l = lcm(a,b)
c = ax0 + by0 = ax0 + lm + by0 - lm = a(x_0 + lm/a) + b(y0 + lm/b)
So we have infinitely many solutions if we have 1, getting them by adding lm/a and subtracting lm/b from the original solutions
Claim. these are ALL of the solutions
Suppose (x, y) is a solution. let (x0, y0) be a solution
c = ax_0 + by_0
c = ax + by
Subtract
0 = a(x-x0) + b(y-y0)
a(x-x0) = b(y0-y)
This integer is a multiple of a and of b, so its in aZ intersect bZ = lZ
a(x-x0) = b(y0-y) = lm for some m
So then
x - x0 = lm/a
y - y0 = -lm/b
so then all solutions are contained in our original set

Def: a,b are coprimes if gcd(a,b) = 1 iff 1 = au + bv
In this situation lcm(a,b) = ab
1 = a(u + bm) + b(v - am)

Suppose a,b are coprimes
1. if a|c and b|c then ab|c
2. if a|bc then a|c
Proof
c = ae, c=bf
1 = au + bv
c = acu + bcv = abfu + baev = ab(fu + ev)
Proof 2
c = acu + acv
= a(cu + cv)

p = prime iff div(p) = {1, p}, p > 1
1. gcd(a, p) = p if p|a, 1 otherwise
2. p | ab, then p|a or (xor) p|b

proof if p|ab
gcd(a,p) = 1 or p if p|a
if gcd(a,p) = 1, then coprimes
which implies p|ab => p|b
q.e.d.

Cor. p|a1,a2,a3,...,ar then p|a_i

Fundamental theoreom of arithemetic.
Every n > 1 has a unique factorization as a product of primes
n = p1^e1 p2^e2 p3^e3 ...  where p is prime nd e >= 1
unique means where powers of primes are unique

proof 1 has prime factorization
complete induction on n = 2,3,...
p(n) = n has a prime factorization
p(2) = 2. so true
suppose p(m) is true for 1 < m < n
If n is prime, we are done. n = n
otherwise, div(n) = {1, ... , n} with at least one element d in between 1 and n
we can write n = d * n/d, where d < n and n/d < n so by complete induction each of those have a prime factorization, and that multiplying those together provides a prime factorization for n

proof 2 unique
n = p1p2...pr, where p > 1, and can be repeated (e.g. 4 = 2*2)
p(r): If a product of r primes p1...pr = q1...qs then r=s on pi qj are the same
p(1) says if we have prime p = q1..qs => p|qj for some j => q = qj and 1=q1...qj...qs, this is nonsense if s > 1, so true
p(r) Suppose p1...pr = q1...qs, want to show r=s and the set of primes is the same
pr|q1...qs, so pr=qj for some j, remove pr and qj
p1...p(r-1) = q1...q(j-1)q(j+1)...qs
then by p(r-1), we are done, s-1 = r-1 and s=r

gcd(a,b) where a,b > 1 and a = p1^e1 ... pr^er, b = p1^f1 ... pr^fs, where ei, fj >= 0
div(a) = the set of ei that is less than or equal to the original ei, same thing for div(b)
The gcd(a,b) is the primes to the power of min(ei, fj)
The lcm(a,b) is the primes to the power of max(ei, fj)

Unique Factorization
Do by induction
Consequence: gcd(a, p^2) = 1, then gcd(a^2, p^2) = 1

Euclid Thm
There exist infinitely many primes
Suppose there exists a list of all primes, the product of this list +1 is divisible by none of these, so either its a new prime, or there exists another prime divisor.
Corollary p_n <= 2^2^(n-1)

Proof: complete induction on n
n = 1, p_1 <= 2^2^1-1, 2<= 2^1, so true
Suppose complete induction hypothesis
Consider q_n+1 | p1p2...p_n+1
qn+1 not in set of primes
p_n+1 <= q_n+1 <= p1p2...pn + 1 <= 2^2^0 2^2^1 ... 2^2^n-1 + 1 <= 2^x
x = 2^0 + 2^1 + ... 2^n-1 = (2^n-1)/(2-1) by geometric progression = 2^n - 1
so
= 2^(2^n - 1) + 1 = 1/2 2^2^n + 1 <= 2^2^n (since half of 2^2^n >= 1, in all n>=0)

Def, x>=1 real number
pi(x) = # of primes p<=x
Staircase graph incrementing by 1 at every prime (open bracket at lower, closed bracket at higher)
10^log(x) = x, so log(x) measures the number of digits in x
[x] means floor
thm pi(x) = [lg lg(x)] + 1

We know that p_n <= 2^2^(n-1)
Suppose x lies between 2^2^(n-1) and 2^2^n
Now if we apply a lg(lg()) to the number line, we have that
lg(lg(x)) is between lg(lg(2^2^(n-1))) = lg(2^(n-1)) = n-1 and lg(lg(2^2^n)) = n
We note pi(2^2^(n-1)) >= n, since we know at least the n-th prime is less than it
pi(x) >= pi(2^2^(n-1)) >= n
Take lg(lg(x)) + 1, we know its between n and n+1, so the integer part of it is n.
So we have [lg(lg(x))] + 1 = n <= pi(x)

Prime Number Theorem
f(x), g(x). f(x) ~ g(x) as x-> inf iff lim_(x->inf) f(x) / g(x) = 1
pi(x) ~ x/lg(x) (log base e)

Consider list of N numbers 1,2,3,4,...,N
Choose one at random, how likely is it to get even 1/2
Since number of even numbers: [x/2] ~ x/2

What is the probability of getting a prime?
n(N) ~ N / ln(N)
Answer is ~ 1/ln(N)

is sqrt(m) a Rational Number?
if m is perfect square then yes
Suppose sqrt(m) = a/b, gcd(a,b)=1
m=a^2/b^2
p|mb^2 then p|a^2 then p|a, but we cant have this since gcd(a,b)=1

PNT: pi(x) # of primes <= x
pi(x) ~ x/lnx

Consider 1000 digits, choose 1 at random, whats the probability its a prime?
[log_10 x] + 1 = # of digits
[log_10 1000] + 1 ] = 3+1 = 4
[log_10 x] = 999
log_10 x = 1000
ln x / ln 10 = 1000
ln x = 1000 * 2.30259...
ln x = 2302.59...
Probability of x being prime is 1/2302.59...

Warning !!
Consider f(x) ~ g(x) does not imply f(x) - g(x) -> 0 as x -> inf
Take f(x) = x^2 + 1, g(x) = x^2 as a counter example

So what is the difference:
pi(x) - x/lnx -> inf as x->inf
So x/lnx badly underestimates pi(x)

ln x = int_1^x dt/t
Li(x) = int_2^x dt/ln(t)
the book said li(x) on page 27, should be Li(x)
li(x) = int_0^x dt/ln(t), where ln(0) = -inf and ln(1) = 0, so we avoid these bad spots
We can see that Li(x) ~ x/ln x
We can apply l'hopital rule
Similarly, pi(x) ~ Li(x)
But this better:
pi(x) = Li(x) + O(xe^-a sqrt(ln x)), proved in 1899
We believe that:
pi(x) = Li(x) + O(sqrt(x) ln x)
but this depends on the riemann hypothesis, the zeta function
We guess that:
li(x) >= pi(x)
In fact, li(x) < pi(x) infinitely often. The first time that li(x) < pi(x) is x > 10^316
Known as Skewes number

Search for explicit prime number formula

Magic polynomial: Want f(x) = x^n + a1x^n-1 ... + a_n, as are integers such that f(m) = the m-th prime
Thm: there is no such polynomial

Algebraic Formulas
2^m + 1, is it a prime always? sometimes?
If 2^m + 1, then m is a power of 2, m=2^n
suppose m=q 2^n, q is odd. so f(1)=1, f(-1)=0
(t+1)|t^q+1

consider poly f(t), if f(a)=0 then (t-a)|f(t)
f(t)=q(t)(t-a)+r(t)
0=f(a)=q(a)(t-a)+r(t)
and since q(a)(t-a) = 0, we know r(t) = 0, the remainder

let t=x^2^n
(x^2^n + 1) | x^2^nq + 1
x^2^nq + 1 = q(x) (x^2^n + 1)
let x = 2
2^m + 1 = q(x) (2^2^n + 1)
So its a factorization and not a prime. So for it to be a prime, we can't have q(x) be one

n = x^2 - 1 = (x+1)(x-1) is never a prime due to its factorization

2^2^n + 1 = nth fermat number
n = 5, it stops working since its 4294967297, which is obviously not a prime

Next attempt:
If a^m - 1 = prime
Them a=2, then m is prime
Suppose m = bc
Consider f(x) = x^b - 1
f(1) = 0
(x-1) | x^b-1
x^c - 1 | x^b - 1
a^c - 1 | a^m - 1, m=bc
If 1 < c < m, then as a>1, we know that a^c - 1 is a proper factor, so m must be prime

Let m = bc = m*1
x - 1 | x^m - 1
a - 1 | a^m - 1
Since m is > 1
We know a-1 = 1, otherwise its a proper factor. so a=2

M_p = 2^p - 1
Mersenne Numbers
Stops being consistent prime at p = 11

Thm. There are infinitely many primes of the form p = 4k + 3 (why not 4k+1?)
Suppose not, list of all primes p1,p2,...,pn where p=4k+3 (p1=3)
m = 4p1p2...pn - 1
As with all numbers, m has a prime factorization m = q1...qs
q = 4k + 3 or 4k+1 since no even numbers are prime (mostly)
Claim: cannot all be 4k+1
q = (4k1+1)(4k2+1)...(4ks+1) = 4l + 1
This is impossible since m = 4l + 3 from our original equation
Has to be at least 1 q = 4k+3
q = 4i for some q in the list
1 = p1p2...pn - m
Since q | p1p2...pn and q | m, we know q|1 which is non sense
Q.e.d.

Thm. Suppose gcd(a,b) = 1 a,b >= 1, then there are infintely many primes of the form ak + b, i.e. 4k+3, 4k+1
This is unproven so far

mod 4
n = 4q + r, where 0<= r < 4
n congruent to (triple equal) r mod 4
a = r mod 4
[a]_4 = r mod 4, where []_4 is the congruence class of a mod 4
[a]_4 [b]_4 = [ab]_4
[a]_4 + [b]_4 = [a+b]_4

m=q1...qs
[m]_4 = [3]_4 = [q1]_4 [q2]_4 ... [qs]_4
if all those are [1]_4, then we have [1*1*...*1]_4 = [3]_4, so we must have a qi = [3]_4

n >= 1, a congruent to b mod n, i.e. a congruent b(n), iff n | a-b

Twin primes
primes of the form p, p+2
conjecture, there are infinitely many twin primes




