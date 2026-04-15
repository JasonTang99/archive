---
course: "MAT224"
title: "MAT224 - Notes"
tags: [undergrad, notes]
---

Sean Uppal
Let U be a non empty subset of vector space V, a linear combination in U is an expression of the form
c1u1 + ... + cnun
Trivial if all coeffients are 0
Each vector in P_n(R) is a linear combo of vectors 1, x, x^2, .., x^n
Subspaces are closed under addition and scalar multiplication, so also closed under linear combination
If U is non empty subset of V. If U is empty set, then span U is all linear combinations of vectors in U, we define span (emptyset) = {0}
P_n(R) = span(1,x,...,x^n)
What is span(0) = {0}
If U is a subset of vector space V, is it always true that the spanU is a subspace of V? yes, since its closed under scalar multiplication and addition as it is a linear combination? Yes
If U is emptyset, spanU = {0} by definition, and {0} is a subspace, so we're good
If U isnt emptyset, we need to show cx + y in spanU whenever x,y in spanU, c in R.
x, y, cx and cx+y are linear combinations of x and y so they are all in spanU, therefore spanU is a subspace.

U and W are subsets of a vector space V
U subset spanU
U=spanU iff U is subspace
spanU = span(spanU)
U subset W => spanU subset spanW

pf 1
If U nonempty, for all x in U, 1x = x in spanU so contained
Else empty, emptyset is a subset of all sets so we done

pf 2
=> assume U=spanU, show U is subspace, we know spans are subspaces so we done
<= assume U is subspace, show U = spanU. U is subspace so closed under linear combination, and spanU is the linear combination so any vector in spanU is in U. So spanU subset U, and we know U subset spanU so U=spanU

pf 3
use pf2 since spanU is a subspace

pf 4
if U is emptyset, then spanU = {0} which is in spanW, since spanW is a subspace
else all linear combinations of U can be written as linear cominations of W

Consider the subset U={1, x-2x^2, 2x^2 + 3x^3, 1+4x^2, 5x^3} of P_3(R)
Show {1,x,x^2,x^3} subset spanU subset P_3(R)
1 = 1*1
x = x-2x^2 + 2x^2 + 3x^3 - 3/5 5x^3
x^2 = 1/2(2x^2 + 3x^3) - 3/10 5x^3
x^3 - 1/5 5x^3
So spanU = P_3(R) since we can make all linear combinations of 3rd degree polynomials using our values in part A

Let U be a subset of vector space V. We say U spans V if spanU = V

Intersections, Sums and Direct Sums of Subspaces
U intersect W = {x| x in U and x in W}
Subspace test: cx + y

Thm. If U and W are subspaces of vector space V, then intersection is always a subspace of V
Is the intersection not emptyset? Yes, since 0 vector is in every subspace, so an intersection of any 2 subspaces must contain the 0.
Does cx+y in Intersection for all x,y in intersection and c in R?
Let x,y in Intersection, let c in R. Since x in U and y in U and c in R, then we know that cx+y in U, same logic for W, then we done. Because U and W are subspaces.

Union of 2 subspaces U and W: = {x| x in U or x in W}, this is not necessarily a subspace of V (usually isnt)
The span of Unions is of course a subspace.
Let U and W be subspaces in V. The sum of U and W (U+W) is the subspace(U union W), so all linear combinations of elements in U and elements in W, i.e. {u+w | u in U and w in W}

If U intersect W = {0}, then the sum of U and W is a direct sum, written U pluscircle W.
If a sum isn't direct, we can write it in multiple different ways. Representations are not unique, in direct sums, any vector has a unique representation.

Assume u1+w1 and u2+w2 are 2 representations of x in U direct sum W. We need to show u1=u2, w1=w2 for uniqueness.
We have
u1+w1 = u2+w2
u1-u2 = w2-w1
Since U and W is closed under combination, we know that u1-u2 in U and w2-w1 in W.
Since they are equal
u1-u2 = w2-w1 = 0 vector
so u1=u2 and w2=w1 so done.

Linearly Dependent: x1, x2, ... , xn in vector space V are linearly dependent if there are scalars c1, c2, ... , cn such that c1x1 + c2x2 + ... + cnxn = 0
In other words, linearly dependent iff zero vector can be represented as a non-trivial linear combination of x vectors

Statements:
- A list containing a single vector is linearly dependent iff x is the zero vector (since a non empty vector times a non zero scalar is never a zero vector)
- A list of 3+ vectors is linearly dependent iff one of the vectors in the list is a linear combination of the others (since we can then negate the linear combination scalars and add this vector to get a non trivial combination for the zero vector)
- Any list of vectors that includes zero vector is linearly dependent (since we can have a non zero scalar at the zero vector and zero scalars otherwise to get a non trivial combination for a zero vector)
- Any vector that contains the same vector twice is linearly dependent (since we can just set 1 and -1 and 0's everywhere else for a non trivial combination of the zero vector)
- If a list of vectors x1, x2, ... , xr in vector space V are linearly dependent, then the list x1, x2, ... , xr, x is linearly dependent (do the non trivial combination for the original set and set scalar for x to be 0)

Linear Independence: The only time a linear combination of vectors is zero vector is through the trival solution

Example of 4 vectors that are linearly dependent, but any 3 of them together are independent: [1, x, x^2, 1+x+x^2]

Thm. Linear Combination representations of a linearly independent are unique for each vector in its span.
Consider:
a1x1 + ... + anxn = b1x1 + ... + bnxn
(a1-b1)x1 + ... + (an-bn)xn = 0
Since linear independence, (a1-b1) = ... = (an-bn) = 0, i.e. a1=b1, ..., an=bn and we have shown that it is unique.

In some cases we can add more vectors to get a longer independent set.
In some cases we can remove vectors from a set and still maintain the same span.

Show if c1x1+...+crxr+cx = 0
Then c1=c2=...=cr = c = 0
So if it isnt 0
x = -1/c(c1x1+...+crxr) in span{x1,...,xr}

Suppose x1, x2, ..., xr linearly dependent and spans V. If c1x1 + c2x2 + ... + crxr = 0 is a nontrivial combo and j in {1,2,...,r} is any index s.t. c_j not 0, then x1, x2, ... , xj hat, ... , xr spans V
Since cj != 0, xj = -1/cj (c1x1 + ... + c_j-1 x_j-1 + c_j+1 x_j+1 + ... crxr)
So we can write xj as a linear combination of the others and we still span the same vector space

Basis: set of vectors {x1, ... , xn} linearly independent and spans V. Minimal spanning set

p(x), q(x), r(x) in P_2 (R), and
p(x) + q(x) = q(x) + r(x)
So p(x) = r(x), so not linearly independent and not a basis

1+2x-x^2 and 1+x+x^2
Does it span {a+bx+cx^2 | -3a + 2b + c = 0}, i.e. c = 3a-2b
Show
c1(1+2x-x^2) + c2(1+x+x^2) = a+bx+(3a-2b)x^2
So we need
c1 + c2 = a
2c1 + c2 = b
-c1 + c2 = 3a-2b
Which we can simplify into a 2 rank linear system with 2 unknowns given a,b so we can always solve it

Proof of Fundamental Theorem

For each r = 1, ... , n, we claim list y1, ..., yr, xr+1, ..., xn is a basis for V. Show by induction
Base case r = 1 follows from a and c of the Replacement lemma
let y1 = linear combo of x, where y1 != 0 means there exists cj!=0 by replacement lemma (a)
Let cj = c1 via a renumbering of x
x1 = 1/c1 (y1 - c2x2 ... - cnxn)
By replacement lemma (c), we know that y1, x2, ..., xn is a basis of V

Induction step: assume y1, ..., yr, xr+1, ..., xn is basis, show y1, ..., yr, yr+1, xr+2, ..., xn is basis
Due to replacement lemma (d), do the same shit

The case r = n tells us the list y's is a basis of V

Consequence, every basis of vector space V has exactly the same number of vectors. Given basis x's of size n and basis y's of size m, we have from fundamental theorem that n<=m and m<=n, so n=m. We call this the dimension of the vector space.


Proof that if T(V,W) in L(V,W) then T(0) = 0
T(0) = T(0x) = 0T(x) = 0

Let T: V -> W
Let A subset V
Image of set A under T is T(A) = {Tx | x in A}
Preimage of set B under T is T^-1(B) = {x in V | Tx in B}

Show that if A subspace V, its image T(A) is a subspace of W
Show that if B subspace W, its preimage T^-1(B) is a subspace of V

Transformed Basis vectors span the image of T
Im(T) = {Tx | x in V} = {T(c1v1 + ... + cnvn) | v's in V and c's in R} = {c1T(v1) + c2T(v2) + ... + cnT(vn) | .......}
So image of T is spanned by the transformed basis vectors


z in {x} + kerT
z = x + u in kerT
T(z) = T(x) + T(u) = T(x) = y, so its in T^-1({y})

T(z) = y
T(z) = y + 0
z = T^-1(y + 0)
z = T^-1(y) + kerT

Tx=Ty -> x=y, Unique preimage then injective (one to one)
For all y, exists x s.t. Tx = y, then surjective
bijective is both

if dim ker T = 0, we know injective but dont know surjective. Because Tx = Ty -> T(x-y) = 0 -> 0 = x-y -> x = y
if dim ker T != 0, we know not injective (since we can add any x in ker T to y and get the same result) but no idea about surjective.
if dim Im T = dim W, we dont know injective but we do know surjective. Im T is a subspace of W, so it spans it entirely.
if dim V = dim W and dim ker T = 0, we can conclude surjectivity since

Change of Basis
T: V->W where a is basis for V and b is basis for W
[T]_a^b = ([Tx_1]_b, [Tx_2]_b, ..., [Tx_n]_b)
consider new basis a' and b'
Consider Identity matrix I: V->V from basis a to basis a
So each transform vector i should be 1 at i and 0 everywhere else, i.e. the elementary basis vectors
The columns of [I]_a^b are the linear combinations of vectors in b that represent a_i
i.e. [v_1]_b, [v_2]_b ...

[I]_a^b [I]_b^a [x]_b = [I]_a^b [[v_1]_a, [v_2]_a, ...] = [[[v_1]_a]_b, [[[v_2]_a]_b... = [v_1, v_2, ...]
More simply:
[I]_a^b [x]_b = [x]_a

[I]_a^b is the change of basis matrix from a to b
[x]_b = [I]_a^b[x]_a

for a = 1+x, 1-x and b = 1+2x, 1+3x
[ 2  4 ]
[-1 -3 ]

a = 1+2x, 3+4x
find b s.t.
[1+2x]_b = [3 5] and [3+4x]_b = [2 3]

think of b as b1, b2
we know [I]_a^b = [[3, 2], [5, 3]]
find inverse [I]_b^a to get our b basis
intuitively we know a1 = 3b1 + 5b2, a2 = 2b1 + 3b2

Thm for a basis in V
if b basis in V, [I]_b^a is invertible and inverse is [I]_a^b
If S in M_nxn (R) invertible, there is basis B for V such that S = [I]_b^a
Let S = (a_ij)
Define w_1 = a11 v1 + a21 v2 + ... + an1vn (the columns)
So these w_i are the new basis elements (need to show spanning and independent)
Intuition is that since v's are independent w's are, then it spans and we know that [I]_b^a

Let T: V->V, A = [[2, 1], [1, 4]] relative to basis a = v1, v2 for V
Find Matrix of T relative to b = 3v_1 + v_2, 5v_1 + 2v_2

So we have B = [[2,1],[1,4]] * [[3,5],[1,2]] = [[7,12],[7, 13]]

Want some relation between [T]_b^b and [T]_a^a
consider [x]_b = [I]_a^b [x]_a where we need do this twice

Mulitlinear Function if for all b, c in R
f(a1, ..., baj + ca'j, ..., an) = bf(a1, ..., aj, ..., an) + cf(a1, ...., a'j, ..., an)

Alterating if
f(a1, ..., aj, ..., ak, ..., an) = -f(a1, ..., ak, ..., aj, ...,an)

Minor ij of an nxn matrix is n-1xn-1 matrix without the ith row and jth column, denoted A_ij

For multilinear alternating f, cocksucker needs to shut up, dumbass blonde

det(A_11)f(I) = (a_22 * a_33 - a_23 * a_32) f(e1, e2, e3)
f(e1, a2, a3) = f(e1, a_21 e1 + a_22 e2 + a_23 e3, a3) = a_21 f(e1, e1, a3) + a_22 f(e1, e2, a3) + a_23 f(e1,e3, a3)

This is fucked i dont know whats happening

Do multilinearity on a3
= a_22 f(e1, e2, a_31 e1+ a_32 e2+ a_33 e3) + a_23 f(e1, e3, a_31 e1 + a_32 e2 + a_33 e3)
= a_22 a_33 f(e1, e2, e3) + a_23 a_32 f(e1, e3, e2)
= a_22 a_33 f(I) - a_23 a_32 f(I)
= det(A_11) f(I)

ok it makes sense now

Conclude f(A) = f(a1, a2, a3) = (a_11 det A_11 - a_12 det A_12 + a_13 det A_13) f(I)
Multilinearity on a1
f(A) = a_11 f(e1, a2, a3) + a_12 f(e2, a2, a3) + a_13 f(e3, a2, a3)


Determinant of 3x3 matrix is the unique alternating multilinear function f on the rows of A with f(I)=1

Eigenshit
x in V is eigenvector of T if x!= 0 and Tx = \lambda x for some scalar known as the eigenvalue
Given lambda, the eigen space of T corresponding to lambda (E_lambda) is the span of all eigenvectors of T with eigenvalue lambda

T: R3 -> R3 be the projection onto the xy-plane
All eigenvectors and eigenvalues
(1, [1 1 0])
(0, [0 0 1])
(1, [1 0 0])
(1, [0 1 0])
Every nonzero vector on xy plane is an eigenvector w/ eigenvalue 1
So E_1 = span{(1,0,0), (0,1,0)}
Every nonzero vector on z axis is an eigenvector w/ eigenvalue 0
So E_0 = span{(0,0,1)}

Lambda is an eigenvalue of T
iff Tx = lambda x for some non zero x
iff (T-lambda I)x = 0 has non trivial solution
iff ker(T-lambda I)x != 0
iff T - lambda I is not invertible

Fields and shit
Axioms:
Additive ASsociativity (a+b)+c = a+(b+c)
Additive Commutativity a+b = b+a
Additive Identity exists 0 s.t. a+0 = a
Additive Inverse exists -a s.t. a + -a = 0
Multiplicative Associativity a(bc) = (ab)c
Multiplicative Commutativity ab = ba
Distributivity a(b+c) = ab + bc
Multiplicative Identity, exists 1 s.t. 1a = a
Multiplicative Inverse, exists a^-1 s.t. aa^-1 = 1

R and Q have no roots for p(x) = x^2 + 1
C works
F_2 has no roots for p(x) = x(x-1) + 1
F_P has no roots for p(x) = x(x-1)...(x-p) + 1

Cyclic Subspace generated by x is
C(x) = span{x, Tx, Tx^2, ...}
Basically if we take anything x in V, does Tx stay in V

Not all eigenspaces are cyclic subspaces, require 1-dim eigenspaces

Alpha = v_1, ..., v_5 for 5 dim V
[T]_alpha^alpha = J_2 direct sum J_3

Index is 3
Characteristic polynomial is blah
Algebraic multiplicity is number of times the root appears
Geometric is the dimension of the eigenspace

(A direct B)^2 = A^2 direct B^2
So both sent to zero at index 3
If W is a cyclic subspace Dim W is at most 3
What cyclic subspaces exists such that V = C_1 direct sum ... direct sum C_r
C_1 = Tv2, v2 (columns 1, 2)
C_2 = T^2 v5, T v5, v5 (columns, 3, 4, 5)

Invariant Subspaces
iff subspace W in V such that T(W) in W

For projection onto xy-plane:
Invariant is xy-plane, and z-axis (trivial one is R3, and 0)
Non Invariant is span[1, 1, 1] and span[-1, -1, -1]

For derivative from P_2(Complex)
Invariant is any constants, and span(1, x)
Non Invariant is span(x), span(x^2)

Every eigenspace is invariant subspace
No, not every invariant subspace is eigenspace
If W is a cyclic subspace of V, then W is an invariant subspace (True, since W=span(x, Tx, T^2x...), for every y in W, is Ty in W.)

T_a^a = [[2 0 0]^T, [1 3 0]^T, [-1 1 3]^T]
For a = v1, v2, v3
W=span{v_1} is invariant since v_1's are taken to 2 times itself, so still in span
{0} subset W1 subset W2 subset W3 = V
W1 = span{v1}, W2 = span{v1, v2}, W3 = span{v1, v2, v3} = V
Give example S such that W2 is invariant but Y = W3 is not

T is nilpotent where T^k = 0 and T^{k-1} != 0
Does there exist x such that dim C(x) = k
C(x) = span{x, Tx, ..., T^{k-1} x}, is it linearly independent?
Use a linear combination and apply T to both sides repeatedly
Applying T^{k-1} to both sides gives us:
c_0 x = 0
then x has to be zero, keep going with smaller amounts of T^{k-2}, T^{k-3} ...

V = C(X) direct sum W' = C(X1) (+) C(X2) (+) ...

Does there exist y such that Ty = x

Suppose nilpotent T has a decomposition into cyclic subspaces of dims 2,2 and 3. Nilpotent Jordan matrix that is similar to [T] for any basis in V:
J = J2 (+) J2 (+) J3?
Can also permute

Decomposition Theorem: T from V to V nilpotent
There exists basis alpha in V such that [T]_alpha is a nilpotent Jordan Matrix
i.e. All nilpotent matrices are similar to a nilpotent Jordan Matrix.

Jordan Form for A is the Jordan Matrix similar to A
Let A be
J = J1 + J2 + J2 + J2 + J3 + J3
J has index 3
A has index 3
Rank A^P for p = 0, 1, 2, 3, 4
A^0 = 13
A^1 = 7
A^2 = 2
A^3 = 0
A^4 = 0

J^k = J_a1^k (+) J_a2^k (+) ...
Rank A^0 - Rank A^1 means null space
6, 5, 2, 0
This counts the number of blocks with size greater than index in J
The size of the largest block is the one right before 0

T(p(x)) = p(x)'' + p(x)'''
Index 3
Geometrix multiplicity of eigen value 0 is 2 (1, x)
This tells us that there are 2 blocks of size at least 1

Index 3 means Largest Jordan is J4
Since we need a 5x5 matrix, J1 (+) J4
J = J3 (+) J2
Find basis alpha such that [T]_alpha^alpha is Jordan Form
01000
00000
00010
00001
00000

alpha = {T^2p, Tp, p, Tq, q}
Look for w = T^2 p
w in ImT^2 and ker T
w = 1 is a possible choice
p = 1/24 x^4 + C
Tp = 1/2 x^2 + x
T^2 p = 1

Find s = Tq, where s in imT and kerT
s = x works so solve x = Tq
q = 1/6 x^3 - x^2 / 2

Lambda Generalized Eigenvectors is
K_lambda = ker(T - lambda I)^m
Raised to the power of the multiplicity m
Non zero vectors in K_lambda are the generalized eigenvectors

ker T subset ker T^2 subset ...

Let alpha = v1, ..., v5
T_alpha^alpha = J_2(2) + J_2(3) + J_1(3)
J =
21000
02000
00310
00030
00003

Eigenvalues of T:
(2-lambda)^2 (3-lambda)^3
So eigenvalues 2, 3
Algebraic (2, 3) and geometric (2, 3)
E_2 = span{v1, v2}
E_3 = span{v3, v4, v5}

Geometric is actually (1, 2), count the number of blocks
E_2 = span{v1}
E_3 = span{v3, v5}
Which are the first columns of the blocks?

Generalized Eigenspaces:
K_2 = ker(T - 2I)^2 = (blocks of J3 doesnt go to zero so) span{v1, v2}
K_3 = ker(T - 3I)^3 = (block of J2 doesnt go to zero so) span{v3, v4, v5}

Are these generalized eigenspaces invariant
Is T diagonalizable? No geometric != algebraic
V cannot be decomposed into direct sums of eigenspaces
V can be decomposed into direct sums of generalized eigenspaces

Show only eigenvalue of T|_K lambda is lambda
focus on the blocks, the only eigenvalue is the lambda what??
Tx = mu x => lambda = mu

(T - lambdaI) | K lambda is nilpotent cause the diagonals are zero so eventually (after m powers) everything maps to zero
Tx - lambda x = mu x - lambda x
Apply this m times
(mu - lambda)^m x
So yes nilpotent

Show K_lambda is invariant:

7 Short Answers: 5 test shit after midterm 2
8 TF

Let T(p(x)) = p''(x) + p(x)
Is T-I nilpotent, yes since (T-I)(p(x)) = p''(x) + p(x) - p(x) = p''(x)
index 2
So eigenvalue of 0, and T has eigenvalue 1
Geometric Multiplicity of T is 2
E_0(N) is span{1, x}
Jordan form of N is J2 + J2
Jordan form of T is J2 + J2 + I
1100
0100
0011
0001


Find basis alpha such that [T]_alpha^alpha is in Jordan form
We know jordan form of T
Alpha = {Np, p, Nq, q}
Want Np, Nq in kerN and ImN
Take Np = 1, Nq = x
p = 1/2 x^2, q = 1/6 x^3

