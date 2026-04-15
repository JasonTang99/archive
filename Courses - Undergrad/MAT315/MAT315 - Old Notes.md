---
course: "MAT315"
title: "MAT315 - Old Notes"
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



Homework a2
c|ab = p1^(a1+b1) p2^(a2+b2) ...
means ci <= ai+bi forall i
So pi^ci | pi^(ai+bi)

gcd(a,c) = p1^min(a1,c1)...pr^min(ar,cr)
gcd(b,c) = p1^min(b1,c1)...pr^min(ar,cr)
gcd(a,c)gcd(b,c) = p1^min(a1,c1)+min(b1,c1) ... pr^min(ar,cr)+min(br,cr)
divisible by c means ci <= min(a1, c1) + min(b1, c1)
4 cases: ai+bi (by our assumpion), ai+ci, bi+ci, ci+ci (all true since >= 0)

soln 2
gcd(a,c)gcd(b,c) = gcd(a gcd(a,c), c gcd(b,c)) = gcd(ab, ac, bc, c^2) so c divides all of them

Term test q:
a, b coprime (gcd(a,b)=1), then c=gcd(a,c)gcd(bc)
c=p1^c1 ..., so p1^c1 must only go to a or b, i.e. c1 = min(a1,c1) + min(b1, c1), where one of them is 0 for it to be coprime

Solve Congruences
ax === b(n)
i.e. n | ax - b
b = ax - nk
Solution exists iff gcd(a,n)|b, i.e. b in gcd(a,n)Z

d = gcd(a,n)
If d does not divide b, no solutions
If d|b, i.e. b = dc
Write
d = au + bv
b = cd = acu + ncv - k
x = cu is a solution, throw away the k

All solutions is
l = lcm(a,n)
b = ax + nk
= ax + lt + nk - lt
= a(x+l/a t) + n(k-l/n t)

Well defined [a]_n + [b]_n = [a+b]_n
[a']_n + [b']_n = a + nk + b + nl = a+b+n(k+l)
a' = a+nk, b'=b+nk
a'+b' === a+b(n), i.e. [a'+b']_n = [a+b]_n
Also transitive, ([a]_n [b]_n) [c]_n = [a]_n ([b]_n [c]_n)

If gcd(a,n) = 1, lcm(a,n) = an, x_0 + nt, x_0 is unique solution

ax === b(n)
4x === b(20)
gcd(4, 20) = 4
b=1 has no solution, want something congruent to 0mod4, say b = 20
Solve for x
take x = 3 as a solutiom
lcm(4,20) = 20
x = x_0 + 20/4 t
x = x_0 + 5t for all solutions
t = 0,1,2,3, t mod 4
x_0 + x(t+4s) = x_0 + 5t + 20s

Gemeral solution has d mod n solutions
x = x_0 + l/a t, t in Z, all solns in the integers
Want the distinct ones mod n.
l = an/d
x_0 + l/a + t = x_0 + an/ad t = x_0 + n/d t
The distinct solutions modulo n is when
x_0 + n/d t1 === x_0 + n/d t2
n | n/d (t1-t2) iff d | t1-t2

Chinese Remainder Theorem
Solving several congruences at once
T textbooks, want to divide into study groups.
3 student groups. 2 remaining tectbooks.
5 student groups. 3 remaining textbooks.
7 student groups. 5 remaining textbooks.
(1 textbook for student)

T === 2 mod 3
T === 3 mod 5
T === 5 mod 7

What are the possible values of T?

Problem 2:
3 kingdoms
Dynasty 1 turns over 2729 years, i.e. new queen
Dynasty 2 turns over 1129 years
Dynasty 3 turns over 509 years

Want to know what year it will be when we're in the 2nd year of dynasty 1, 3rd year of 2, 5th year of 3
x === 2 mod 2729
x === 3 mod 1129
x === 5 mod 509
first solution is 345521421

Methods of solution
s1 === 1 mod n1 and 0 for all other n
s2 === 1 mod n2 and 0 for all other n
So we need to construct
x === a1(n1)
x === a2(n2)
...
x === ak(nk)

x = a1s1 + a2s2 + ... + aksk

To construct switches
n = n1n2...nk
c_i = n / n_i (everything but the ith term)
Therefore c1 mod n2 is 0, c1 is relatively prime to n1
c_i === 0(n_j) where j != i
gcd(c_i, n_i) = 1

Step 2: d_i c_i === 1(n_i)
ax === 1(n)
has a soln iff gcd(a,n) = 1
1 = au + nv (find u,v with Euclid)
Find d_i, we know they exist due to reasoning above
s_i = c_i d_i
Therefore, our off part still works since it is still 0 mod n_j

n_1 = 3, c_1 = 35
n_2 = 5, c_2 = 21
n_3 = 7, c_3 = 15

So we have our proper off switches.
c1 === 2 mod n_1 (want 1 mod n_1)
c2 === 1 mod n_2 (So we already have what we want)
c3 === 1 mod n_3 (same as c2)

s1 = ?
s2 = 21
s3 = 15

want 2d1 === 1(3)
so 1 = 2u + 3v
2,-1 is a solution, we take the u value to solve d1 = 2, such that c1d1 === 1 mod 3
so s1 = 2 (35) = 70

Solution: the linear combination
x = 2(70) + 3(21) + 5(15)
This is a unique solution mod n (3 * 5 * 7 = 105)

Back to dynasty
solution is posted, its just big ass numbers

gcd(a,b), a=b(n)
Solve ax === b(n)
Chinese remainder thm gives that
x === a1(n1)
...
x === ak(nk)
where the n's are distinct

General solution
f(x) = a_dx^d + a_{d-1}x^{d-1} ... + a1x + a0

Solve f(x) = 0(n)

write a = p1^e1...pk^ek
a === b(n), n | a-b iff a === b(p_i^e_i) for all i, p_i^e_i | a-b for all i

f(x) === 0(n) iff f(x) === 0(p_i^e_i) for all i
say x_i is soln for f(x_i) === 0(p_i^e_i)
By the chinese remainder theorem
x === a_i(p_i^e_i), x unique mod n

Example
f(x) = x^2 - 1 mod 20
20 is 2^2 * 5
x^2 - 1 === 0(5)
x^2 - 1 === 0(4)
[0]_5, [1]_5, [2]_5, [3]_5, [4]_5
[0]_4, [1]_4, [2]_4, [3]_4
Plug these in and
only [1]_5 and [4]_5, equivalently [+- 1]_5
only [1]_4 and [3]_4, equivalently [+- 1]_4

Want to use CRT to get all solutions
x === +-1 mod 5
x === +-1 mod 4
So x === 1 mod 20 (for 1,1), x === -1 mod 20 (for -1,-1), x === 11 mod 20 (for 1, -1), x === 9 mod 20 (for -1, 1)

Works well since we set up the switches in CRT for the fixed primes, then when we need to permutate the possible solutions (-1,1), its pretty fast

Remark: Z/nZ and Z/pZ whereas the book says Zn Zp

Now lets do x^2 - 1 === 0 (40)
x^2 - 1 === 0(5)
x^2 - 1 === 0(8)
[0][1][2][3][4][-3][-2][-1]
5 gives [+-1]_5
8 gives [+-1]_8 [+-3]_8

So 8 solutions total

Study congruences mod p^e where p prime
Consider simpler mod p where p prime
(Z/pZ, +, -) |Z/pZ| = p

Note [a]_p + [b]_p = [a+b]_p
[a]_p^-1, can't do [a^-1]_p

[z]^-1_5
ax === 1(p) has a unique soln mod p iff gcd(a,p) = 1 iff p not divide a

[a]_p != 0  then [a]^-1_p exists

Z/pZ = field

To solve
ax === b(p)
x === a'(b(p)) where [a']_p = [a]^-1_p
[a]_p[x]_p = [b]_p
[x]_p = [a]^-1_p [b]_p

Thm:
f(x) = adx^d + ... + a1x + a0, s.t. aj != 0(p) for some j
Then the number of solutions for f(x) === 0(p) is <= d
Corollary:
Suppose f(x) = adx^d + .... + a0 has more that d solutions mod p
then all a_j === 0(p)

Proof induction on d
Base case:
d = 0, f(x) = a0
f(x) = a_0 === 0(p)
a_0 has to be non 0(p), so there are no solutions to this (<= 0)

Inductive step:
f(x) = adx^d + ... + a0 === 0(p)
If the # of solutions is 0, we are done, since d is at least 1, so # solns <= d is satisfied
Else, suppose a is a solution, f(a) === 0(p) for some a in {ad, a{d-1}, ..., a0}

f(x) - f(a) = adx^d + ... + a1x + a0 - (ada^d + ... + a_1 a + a0)
= ad(x^d-a^d) + ... + a1(x-a) + 0
We know that x^j - a^j = (x-a)(x^{j-1} + ax^{j-2} + ... + a^{j-2}x + a^{j-1})
= (x-a)g(x) by factoring our all the x-a from each term

f(x) - f(a) = (x-a)(ad g_d(x) + a_{d-1} g_{d-1}(x) + ... + a_1 g_1(x)) = (x-a)g(x)
we know f(a) is 0(p) so therefore (x-a)g(x) mod p implies f(x) mod p
And then g(x) has degree {d-1}. By induction, we know that this has at most d-1 roots. And (x-a) could be another root, so there are at most d roots.

But first, we need to check the induction hypothesis that there is some coefficient in g(x) is not 0(p)
f(x) = f(a) + (x-a)g(x) so all coeff of f are 0(p)
p|f(a), and if all coeff of g are 0(p). What?

g(x) === 0(p) has at most d-1 solutions
Suppose b is a solution
i.e. f(b) === 0(p)
f(b) - f(a) === (b-a) g(b) mod p (actually equal)
f(b) === (b-a) g(b) mod p (since f(a) is 0 mod p)
so p | (b-a) g(b) then p|b-a or p|g(b) -> b === a(p) or g(b) === 0(p)
So f(x) === 0(p) has at most d solutions

suppose f(x) = adx^d + ... + a0 has more than d solutions to f(x) === 0(p)
This implies all a_j are === 0(p)

(Z/pZ , +, *) is a ring (field) as we can find [a]_p^-1 where a !== p

Fermat's Little Theorem
If p not divide a, then a^{p-1} === 1(p)
e.g. 5^23 === ?(11), we know 5^10 === 1(11), so 5^23 = 5^20 * 5^3 === ?(11)
5^3 === 5(11)
Allows you to calculate large powers mod primes

Proof
Consider the non zero residue classes mod p
[1]_p, [2]_p, ..., [p-1]_p
1, 2, ..., p-1 mod p
a, 2a, ..., (p-1)a mod p
We claim that this also represents all distinct non zero residue classes (p-1 distinct and therefore all of the non zero residue classes)

Consider
ax === ay(p)
a(x-y) === 0(p), i.e. p|a(x-y) => p|a or p|x-y, and since p not divide a by assumption, p|x-y, i.e. x === y(p)
So if we have ax === ay(p), then we know that they are the same residual class x === y(p)

Thus, a, 2a, ..., (p-1)a is a complete set of representatives for nonzero congruence classes mod p.

We take the product
[1]_p...[p-1]_p = [a]_p[2a]_p...[(p-1)a]_p
[(p-1)!]_p = [a^{p-1} (p-1)!]_p
So
(p-1)! === a^{p-1} (p-1)! mod p
We just need to make sure p not divide (p-1)!, which implies
a^{p-1} === 1(p)

Corollary
for all a, a^P === a(p)
x^17 + 6x^14 + 2x^5 _ 1 === 0(5)
we know a^5 === a(5)
x + x^2 + 2x + 1

Wilson's Theorem
n = positive integer
n = prime iff (n-1)! === -1(n)

Assume n is prime, claim n=p, (p-1)! === -1(p)
f(x) = (1-x)(2-x)...(p-1-x) + 1 - x^(p-1) which has degree d = p-1
p=2 case is trivial, so in our case, p is odd and p-1 is even
Top term of (1-x)(2-x)...(p-1-x) = (-x)^p-1 = x^(p-1) which is canceled out
So the actual degree of f(x) is p-2

Claim f(a) === 0(p) for all a not divides p, for a = 1,2,...,p-1
(1-a)(2-a)...(p-1-a) somewhere in there is 0, + 1 - a^{p-1} by Fermat, so the entire thing is 0 mod p
Constant term f(0) = (p-1)! + 1, p|(p-1)! + 1
i.e. (p-1)! === -1(p)

Other direction
Suppose (n-1)! === -1(n)
If n not prime, we have factor 1 < m < n
n | (n-1)! + 1
m | (n-1)! + 1
so m | 1, so m is one. which is a contradiction and we know n is prime

Wilson's Theorem is foolproof but bad
Given n, test by computing (n-1)! mod n, check if -1
Computing will take forever for large n

Better method: Given n, check a != 0, 1 and compute a^n mod n, we get === a(n) or !== a(n).
In the latter, we know that n is not prime due to Fermat corollary
In the former, we have that n passes test base a
So sometimes yes, always no

In test, a = base.
e.g. a = 2, if passes test, we dont know if prime, but if it fails, we know that n is even and it is not a prime
We say n is a pseudo prime base 2 if it passes the test and is not a prime (9 is pseudo prime base 2)

e.g.
n = 341 which is 11 * 31
Test 2^340 === ?(341)
We can factorize
2^340 === 1(11), in this case 2^10^34 === 2^34 === 1(11)
2^340 === 1(31), 2^5 = 32 === 1(31), 2^10^34 === 32^34 === 1(31)

So 341 is a pseudo prime base 2
This system isn't bad since a^n can be done quickly by squaring and binary

Try 3^340 === 1(341), which we find is false

a is prime, since we can decompose any number into a product of primes

Carmicheal number is a number != prime that passes the test for every base a.
n = 561 = 3*11*17, so not a prime
Test a^560 === 1(561), same as
a^561 === a(3) === a(11) === a(17)
a^3 === a(3), so a^561 = (a^3)^187 === 0(3)

Primality test:
Compute a^{n-1} mod n and if 1 then we dont know else we know its not a prime
There are infinitely many pseudo primes base 2. e.g. 561
Next try base a, want something coprime to the original base so we don't waste our time.
But there exist Carmicheal Numbers, which are pseudo primes base a for any possible a
Since a^{n-1} mod n, we can just choose a such that 2 <= a < n, since any number larger than n is in the same residue class as one smaller than n

561 is the smallest carmicheal number, we can prove it since we know 561 = 3*11*17
a^560 === 1 mod 561 which equates to solving
a^560 === 1(3)
a^560 === 1(11)
a^560 === 1(17)
Want to use CRT to solve this system. We use fermat little theorem to reduce the powers

Theorem: There are infinitely many carmicheal numbers
Base 2: if n is a pseudo prime base 2, then N = 2^n - 1 is also a pseudo prime base 2.
Also know n = ab where a,b > 1. 2^n === 2(n)
Lets first show 2^n - 1 is not prime. Algebra: (x^j-y^j) = (x-y)(x^{j-1} ... y^{j-1}) so we can factorize
Take x=2^a, y = 1, j = b
(2^a)b - 1 = (2^n - 1)(2^a(b-1) + 2^a(b-2) + ... + 1)
So N is not prime.
So we have that N = AB, need to show 2^N === 2(N) for pseudo prime
i.e. 2^n - 2 = nk, and N = 2^n - 1 = nk + 1, so N-1 = nk.
Primality test with a^{n-1} since 2 is coprime with N which is odd.
So we check
2^{N-1} === 1(N)
2^nk - 1 = (2^n - 1) (2^n(k-1) + 2^n(k-2) + ... + 1)
Which is our original factor N, and since 2^n - 1 === 0 mod N, we get our entire equation is 0 mod N

Miller's Test:
n = odd, and suppose a^{n-1} === 1(n), i.e. its a pseudo prime base a.
(a^(n-1 / 2))^2 === 1(n)

Recall us solving:
x^2 - 1 === 0(p), where p is prime
p | x^2-1 = (x-1)(x+1)
So either x congruent to 1 mod p, or x congruent to -1 mod p. Since p is odd these aren't the same class.
So only solutions is x === +-1 (p)

So if n is a prime, then a^((n-1) / 2) === +-1 (n)

a^(n-1) === 1(n): if no, then not prime, if yes, we then compute our a^((n-1)/2).
3 Cases:
if not congruent to +-1 (n), not a prime
elif congruent to -1(n), passes miller's base a
else congruent to 1(n), if the ((n-1)/2) is even, we can take another square root and repeat the test on a^((n-1)/4)

Miller's Test
n - 1 = 2^s * t
n passes Millers test base a if either a^t === 1(n) which is what happens if we keep taking square roots and it passes, or for some r, 0<=r<=s-1 such that a^(2^r*t) === -1(n)

Mathematica Commands
Mod[a,n] gives residue a mod n
Table[func, {k, 0, 20}] gives the outputs of func(k) from k = 0 to 20

561 = n
560 = 2^4 * 35, i.e. s=4, t=35
Use a = 2 in Miller's
Want to compute 2^(2^r * 35)
r runs between 0 and 4
Table[Mod[2^(2^(4-r) * 35), 561], {r, 0, 4}]
We need to reverse the r since it outputs it backwards, when we want it to output the earlier ones first
{1, 1, 67, 166, 263}
So our inputs were {2^560, 2^280, 2^140, 2^70, 2^35}
1 cause our assumption that a^{n-1} === 1(n)
For it to pass we need all of them to be +-1, if a -1 occurs we're done, else we need to keep calculating

Since it finds the carmicheal number, the miller's test is a stronger test than the other one
Fact: (too advanced to prove) if n not prime, then n passes Miller's test base a for <= 1/4 of the bases a, 2 <= a <= n-1
So no analog for carmicheal numbers

n = big
Choose 100 biggest a (pick primes cause its equivalent and more efficient)
The probability of it not being prime is (1/4)^100 = low
For all practical purposes if it passes 100 Miller's, we have a prime

Result: If n < 2047 and passes Miller's base 2 then n is prime.
If n < 1373653 and passes Millers base 2 and 3, then n is prime.
So on and so forth

Need to compute a^k mod n for large k
Our computation is in order:
a mod n
a^2 mod n
(a^2)^2 mod n
Since we can just take the previous output and use it in the new mod, our input is always at most n^2

n = 541 (prime)
k = 476
Compute 5^476 mod 541
5 mod 541 = 5
5^2 mod 541 = 25
25^2 mod 541 = 625 mod 541 = 84
84^2 mod 541 = 7056 mod 541 = 23
... = 529
... = 144
... = 178
... = 306
... = 43

Write 476 in binary = 2^8 + 2^7 + 2^6 + 2^4 + 2^3 + 2^2 = 11101110 (unsigned)
5^476 = 5^2^8 * 5^2^7 ... * 5^2^2
=== 43 * 306 * 178 * 529 * 23 * 84
Multiply by all powers of 2 in the binary representation

f(x) === 0(p)
f(x) === 0(p^2)
e.g. 2x === 3(5^2)

f(x) === 0(p^e)
p^e | f(x) => p^r | f(x) for 1<= r <= e

for general
f(x) === y(p^e) => p^e - y | f(x)
i.e. f(x) | p - y

Step 1 solve f(x) === 0(p)
Step 2 solve f(x) === 0(p^2)
Solutions to 2 are also solutions in 1

Z/p^2 Z -> Z/pZ
[a]_p^2 -> [a]_p
a + pk -> [a]_p when k < p

Suppose [a]_p^2 -> [a]_p and [b]_p^2 -> [b]_p where [a]_p = [b]_p
so b = a+kp
And [a]_p^2 = [b]_p^2 <=> p^2 | b-a = a + kp - a = kp <=> p|k

So take all solutions mod p and multiply a p until we find all solutions mod p^2, and then we work it upwards.

Solve 2x = 3(5)
x1 === 4(5)
Now for 2x === 3(25)
x_2 = 4 + 5k_1 mod 25 where 0<= k_1 < 5 so the solution is unique mod 25
Consider the easier case 2x - 3 === 0(5)
2x_1 - 3 = 5
2x_2 - 3 = 2(4 + 5k_1) - 3 = 2*4 -3 + 2*5k_1 which is 2x_1 - 3 + 10k_1 = 5 + 5*2k_1
want 5 + 5*2k_1 === 0(25), equivalent to 1 + 2k_1 === 0(5), so k_1 = 2, and x_2 = 14, since 2x_2 - 3 = 25
Need to keep track of the results (5 instead of 0) for use in future powers.
No for 2x === 3(125), i.e. 2x-3 === 0(125)
x_3 = 14 + 25k_2 where 0 <= k_2 < 5
2x_3 - 3 = 2*14 - 3 + 50k_2 = 2x_2 - 3 + 50k_2 = 25 + 50k_2 === 0(125), i.e. 1 + 2k_2 === 0(5), k_2 = 2, so x_3 = 14+50 = 64
And so on

General Case
Solve f(x) === 0(p) with unique roots a_1, ..., a_d mod p
Any root b of f(x) === 0(p^2) is also a root of f(x) === 0(p), i.e. b = a_i + pk_i for some i
We use the bootstrap recipe for each of the a_1, ..., a_d
Suppose a is a root mod p
let b_1 = a + pk_1 where 0<=k_1<p
f(b_1) = f(a+pk_1) where f is a polynomial,
so f(a+pk_1) = d_0 + d_1(a + pk_1) + d_2(a+pk_1)^2 + ...
we collect the p, = d_0 + d_1a + d_2a^2 + ... + d_3a^3 + ... + d_da^d + ...
where we can extract f(a) + all the other garbage, all of which have a factor of p.

f(x) === 0(p^e)
Binomial thm: (x+b)^n = \sum_{k=0}^n nCk * x^{n-r} b^r
x_{i+1} = x_i + pk_i mod p^{i+1}
f(x_{i+1}) = f(x_i + pk_i)
(x+h)^n = x^n + hx^{n-1} ...
for k > 2, we have h^2
(p^ik_i)^r = p^{ir}k_i^r === 0(p^{i+1}) so same as i2 >= i+1 if i>=1

f(x+h) = (a_dx^d + ... + a_1x + a_0) + h(a_d d x^{d-1} + ... + a_1) + h^2(...)
So we have x terms, h terms and then garbage that is a multiple of h^2
We notice that the h terms inside is the derivative
f(x+h) = f(x) + hf'(x) + h^2(....)

Step 1: find roots mod p
Step 2: for each root x1 mod p, let x2 = x1 + pk1 (p^2) where 0<=k_1 <p. Want to solve 0(p^2) === f(x2) = f(x1+pk1) = f(x1) + pk1 f'(x1) + (pk1)^2 (...)
We can ignore the garbage since its divisible by p^2, i.e. (pk1)^2 (...) === 0(p^2)
0 === f(x2) === f(x1) + pf'(x)k1 (p^2)
By our previous step: p|f(x1), so all terms have a multiple of p in our solution
f(x1) / p + f'(x)k1 === 0(p)
Solve for k1.

3 possible outcomes:
1. f'(x_i) !== 0(p), so there is a unique solution k_i(p)
2. f'(x_i) === 0(p), so we need f'(x_i)/p === 0(p)
2a. f'(x_i)/p === 0(p), p solutions k_i(p_i)
2b. f'(x_i)/p !== 0(p), no solutions k_i(p_i)

Say we find an x2 === 0(p^2), then go upwards to x3 = x2 + p^2 k2 === 0(p^3)
f(x_3) === f(x_2) + p^2 f'(x_2) mod p^3
0 === f(x_2) / p^2 + f'(x_2)k2 (p^3)
And so on

Example
f(x) = x^3 - 3x + 2 mod 5^e
Find roots mod 5, [0]_5, [1]_5, [2]_5, [3]_5, [4]_5, of these [1]_5, [3]_5 work
Let's calculate derivative: f'(x) = 3x^2 - 3
Take x1 = 3, x2 = 3 + 5k_1
0 === f(x2) === f(x1) + 5k_1 f'(x1) mod 25
f'(3) = 24, this isnt 0(25) so we have unique solution
20 + 5k_1 24 === 0(25)
4 + 24k_1 === 0(5)
4 - k_1 === 0(5)
k_1 = 4 and x2 = 3 + 5k_1 = 23
Keep going lol

5 roots mod 25
x2 = 1, 6, 11, 16, 21
Need f(x2) mod 125
Need f'(x2) mod 5
f(x2) mod 125 = 0, 75, 50, 50, 75
f'(x2) mod 5 = 0, 0, 0, 0, 0

We see the pattern that 5^e - 2 is always a solution
Show f(5^e - 2) === 0 (5^e)
f(5^e - 2) = (5^e - 2)^3 - 3(5^e - 2) + 2 = 5^3e - 3*2*5^2e ... keep going it'll work

We also see that the 1 is always a root of case 2a that gives us 4 more, all of which die in 2b

We can see our solution is always
x = 3 + 5k1 + 25k2 + 125k3 + ...
Want to find a limit for this
Z_5 means 5-adic number (a ring), this x falls in there
Solve f(x) = 0 for x in Z_5
Solution f(x) = 0 for x in Z => sol in Z_p for all p, also implies solution in R
In 5-adic, limit as i -> infty of 5^i = 0


Group is set G with a binary operation
GxG->G
(a,b) -> axb
Associative, identidy c s.t. cx = x and inverse s.t. x'x = e

Unique e if e' is an identity element
e = exe' = e'

Inverses are also unique

Say G is abelion if axb = bxa for any a, b (commutative)
|G| = order of G (could be infinite)

Subgroup H subset G (0) where H is not empty
1. a,b in H => a+B in H
2. a in H => a^-1 in H

Then e (identidy) is in H
H not empty iff a in H exists iff a^-1a = e in H
Thus H is also a group by definition

<g> = {..., g^-1, e, g, ...} = H
This is a cyclic subgroup generated by g.
Cyclic if there is an element g in G such that <g> = G

Note if g^n = g^m for n!=m, g^n x g^m = g^-n x g^n = e

Commutative Ring, some like matrix mult are not, are when xy = yx.
Has an identidy for multiplication
Define R^x = {x in R | there exists x' in R s.t. xx' = 1_R}

U_n = (Z/nZ)^x = units
This is a group under multiplication
|U_n| = \phi (n) where its the Euler Phi Function

(1_R, 1_S) is the identity for RxS

phi(2) = 1
phi(4) = phi(2*2) = 2
n = p1^e1...pr^er
phi(n) = phi(p1^e1) ... phi(pr^er)
if e's are 1, phi(p) = p-1
find phi(p^e)

Thm.
n = p1^e1 ... pr^er,
then phi(n) = prod_i pi^{ei-1} (pi - 1)
phi(n) = n prod_i pi^-1 (pi-1) = n prod_i (1-1/pi)


