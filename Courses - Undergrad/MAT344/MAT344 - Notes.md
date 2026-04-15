---
course: "MAT344"
title: "MAT344 - Notes"
tags: [undergrad, notes]
---


## Lecture 1

Strings: Finite sequence
e.g. characters, shapes, whatever
Definition: Let X be a set and let n in N, X-string of length n is a function s: {1, 2, 3, ..., n} -> X. Denoted with s = x_1x_2x_3...x_n, where x_i = s(i) in X
Notation [n] = {1, 2, 3, ..., n}
i.e. s: [n] -> X
Order is important: abc != acb
s=x1x2x3...xn, x-string, x_i are called characters of s

A binary string is {0,1}-string. How many binary strings of length n are there? 2^n
Number of length n x-strings is |x|^n
Proof: For arbitrary string s, we have |x| choices for x_1, same for all other x_[n], total choices is |x|^n

Permutations, no repetition
Yes: abc, acb, bda No: aaa, baa
Definition: permutation of length n of a set X is an X-string of length n, s=x_[n], s.t. x_i != x_j for i != j
The number of permutations on X of length n is P(m, n) = m!/(m-n)!
Proof: for permutation s=x_[n], we have m, m-1, m-2, ... m-(n-1)


## Lecture 2

Combinations (subsets), order does not matter
General trick is to count too much, then divide
Permutation, then divide by r!, since order dont matter, i.e.
nCr = n!/r!(n-r)!

Combinatorial Proofs
Count in 2 different ways
(n k) = (n-1 k) + (n-1 k-1)
Proof:
(n-1)!/(n-1-k)!k! + (n-1)!/(n-k)!(k-1)!
= (n-1)!(n-k)/(n-k)!k! + (n-1)!k/(n-k)!k!
= n!/(n-k)!k!

Combinatorial proof:
(n k) = # of ways of putting k dots in n boxes
Some of these ways have a dot in the first one and some don't
Case 1: no dot, have to put k dots in n-1 boxes, i.e. (n k-1)
Case 2: yes dot, have to put k-1 dots in n-1 boxes, i.e. (n-1 k-1)
That counts everything so (n k) = (n k-1) + (n-1 k-1)

(n k) = (n n-k)
Combinatorial proof:
Picking boxes to put k dots is the same as picking n-k boxes not to put dots

(n 0)^2 + (n 1)^2 + ... + (n n)^2 = (2n n)
Same as choosing n dots in a 2xn rectanglular box
First row has x dots, then second row has n-x dots
(n k) (n n-k) = (n k) ^ 2
And repeat for all k in [n]
and we get the answer



## Lecture 3

The ubiquitous nature of binomial coefficients
Ex. How many ways to distribute 7 apples to 3 different people?
Draw 2 lines, before first is first person, between the 2 is second, etc
So problem is same as placing 2 bars out of all possible positions (9 positions)
Answer is 9 choose 2 = 9*8/2*1 = 36

Reformulated, The number of solutions to this equation x1 + x2 + x3 = 7, where xi in Z is 36
General case, in how many ways can we distribute k apples to n people
k + n - 1 choose n - 1 (total boxes [bars + apples] choose num apples or bars)

# of Solutions to sum_i=1^n x_i = k is k+n-1 choose n-1

What if everyone has at least 1 apple, just want to choose bars in the gaps inbetween the apples, so k-1 choose n-1
i.e. its the same as sum_i=1^n x_i = k where x_i >= 1 is k-1 choose n-1

What if one person in a group of 3 can have none but others do not
Trick is to add another apple per non havers, then count as if everyone has at least 1 apple
So k-1 + num_nones choose n-1

Number of solutions to
x1 + x2 + x3 + x4 <= 356, xi >= 0 and in Z
Same as num solutions to equations
x1 + x2 + x3 + x4 + x5 = 356
x5 is the slack in the range [0, 356]
Solution is 356 + 5 - 1 choose 5-1 = 360C4, i.e. k+n-1 choose n-1

Suppose want to buy 8 apples with 4 different types of apples, how many ways to do it?
Same as bars and dots, 3 bars and 8 apples, minimum choices of 0 so again k+n-1 choose n-1

Big generalization, ways to choose k objects from n types with repetition allows is k+n-1 choose n-1

Lattice Paths
A sequence of int pairs (m_i, n_i) with length t, such that for 1, 2, ..., t-1, either m_i+1 = m_i + 1 and n_i+1 = n_i or vice versa.
So either going up or to the right (gives a finite number of feasible paths)
What is the # of lattice paths from (0, 0) to (m, n)
Can denote it with HHVVHHHHHVVV string, such that H means right and V means up
Number of V's is m and number of H's is n
So solution is # of {H, V}-strings of length m+n with m Hs and n Vs
i.e. m+n choose m or m+n choose n

Want number of lattice paths from (0,0) to (n,n) that do not go above the diagonal line (but can touch it)
G = set of lattice paths that dont go above (our answer)
B = set of lattice paths that do go above (any path with a point above the diagonal)
P = all paths
|P| = |B| + |G|, so |G| = |P| - |B| = 2n choose n - |B|
Let s in B, s = HVVH..., at some point the number of Vs is > than the number of Hs
Let i be the smallest index where Number of Vs in s_1, ..., s_i > number of Hs in s1, ..., si
Let j be # of Hs in s1, ..., si
Number of Vs is clearly j+1 (otherwise theres an earlier point that violates)
So i = 2j + 1
Construct s~ which is s_1, s2 ..., si, then s_i+1 bar, s_i+2 bar, ..., s_2n bar
i.e. where the path is reversed past index i
# of Hs in S~ = # Hs in Si + # Hs in Si+1 bar past
= j + (n - (j+1))
Similarly
# of Vs in S~ = j+1 + (n - j)

So S~ is a path from (0,0) to (n-1, n+1), so we can take B to this set of paths denoted as P(n-1, n+1)
Conversely, if s in P(n-1, n+1)
Any way to get to (n-1, n+1) from (0,0) requires going above the diagonal, so some point in s is above the diagonal. Let i be the smallest number such that s1_si has more Vs than Hs
Then si+1_s2n flip again, so s~ is in P, so it still has a point above the diagonal
So bijection (one to one) from B -> P(n-1, n+1), i.e. |B| = |P(n-1, n+1)| = (2n choose n+1)
|G| = 2n choose n - 2n choose n+1 = 1/n+1 (2n choose n) = C_n, a catalan number



## Lecture 4

Binomial Theorem
(x+y)^n = sum_i=0^n nCi x^{n-i} y^i, where x, y in R
Proof
(x+y)^n = (x+y)(x+y)... n times
Each term in expansion choosing either x or y in each of the factors (the original n)
If x is chosen n-i times, then y is chosen i times. This contributes to the term x^{n-i}y^{i}. How many ways to choose for each i in [0, n]? There are nCi ways. Therefore, the binomial theorem follows.

Corollary is that 2^n = sum_i=0^n nCi, by binomial theorem of (1+1)^n = sum_i=0^n nCi
Combinatorial Proof
Choosing a subset of [n] = 1, 2, 3, ..., n is equivalent to choosing a {0,1}-string of length n. Let P([n]) be the set of all subsets of [n]. There is a bijection f:P([n]) -> {0,1}^n.
f(A) = s = x1x2... where xi = 1 if i in A else 0
Inverse if g: {0,1}^n -> P([n])
g(s) = {i: x_i = 1}
Therefore, |P([n])| = |{0,1}^n| = 2^n
Number of subsets of size k is (n choose k), so 2^n = sum_i=0^n nCi

Multinomial Coefficients
What if there are 3 color dots to fit into n boxes
Say we have 16 boxes, 8 brown dots, 5 greens, 3 reds
Total combinations is 16!/8!5!3!
|x| = 16, partition the set into subsets of the correct size

Multinomial Theorem
Let n in N, and k_[r] in Z > 0 such that n = sum k_[r]
The number of ways to split a set X of size n into an ordered list of r disjoint subsets (the colorings) A_[r] where size of A_i = k_i is n!/sum k_[r]! = (n choose k_[r])
aka the multinomial coefficient

Proof
n! is the total number of permutations of X (size n). Each permutation s=x_[n] gives a list A_[r] where A_1 = {x1, ..., x_k_1}, A_2 = {x_k_1+1, ...
Each such list comes frmo k_[r]! permutations. Therefore, n! = k_[r]! * # of list of subsets.

Multinomial Theorem:
(x1 + x2 + ... + xr)^n = sum_{all possible k1 + ... + kr = n} (n choose k_[r]) x1^k1 ... xr^kr

Combinatorial Proof:
(n choose k+1) = sum_i=k+1^n (i-1 choose k) = (k choose k) + (k+1 choose k) + ... + (n choose k)
n choose k+1 is number of subsets of [n] of size k+1, i.e. k+1 dots in n boxes
Look at the largest of the k+1 dots, could be anywhere from k+1 to n
The number of subsets of [n] of size k+1 such that the largest element is i in [k+1, n] is (i-1 choose k) = Whose largest element is i



## Lecture 5

Induction
Recursive definition: nCk = n-1 C k-1 + n-1 C k
Base cases: nC0 = 1, nCn = 1, and the recursive definition above

Pascal's Triangle
Makes up binomial coefficients, is a recursive definition of the binomial coefficient

eg. Number of lattic paths from (0,0) to (n,n) which stays under the diagonal is C_n = 1/(n+1) 2n choose n, called the catalan numbers
Call these paths Dyck paths
Solve problem by finding a recurrence relation for C_n
For dyck path s, let k in {1, 2, ..., n} (so can be the last one that has to touch) be the smallest number such that s goes through (k,k)
C_n = sum_k=1^n |{lattice paths from (0,0) to (k,k) that don't touch diagonal before (k,k) and stay below it}| * |{dyck paths from (k,k) to (n,n)}|
first one is dyck path cause first one needs to be horizontal, and last one needs to be vertical, so its basically dyck path from (0,1) to (k, k-1), which is the same as (0,0) to (k-1, k-1), i.e. C_k-1, second one is equal to C_n-k

i.e.
C_n = sum_k=1^n C_k-1 C_n-k
Where C_0 is defined to be 0
C_n+1 = sum_k=0^n C_k C_n-k

How many ways can we tile a box of size 2xn with 2x1 dominoes?
Let Dn be this number
2 cases
1. Leftmost block is horizontal (so 2 blocks needed)
2. Leftmost block is vertical
Dn = D_n-1 + D_n-2
D1 = 1, D2 = 2 by definition
Recursive definition for Dn

How many ways to triangulate a regular polygon with n sides
C1 = 3 sides = 1
C2 = 4 sides = 2
C3 = 5 sides = 5
C4 = 6 sides = 14
Exactly the catalan numbers
Let Gn be number of ways to triangulate a regular n+2 polygon
The edge between vertice 1 and n+2 is part of a triangle with some other vertex k for some k in {2, 3, ..., n+1}
Basically like a regular polygon on each side, 1 with k sides, the other with n+3-k sides
So Gn = sum_k=2^n+1 G_k-2 G_n+1-k
= sum_k=0^n-1 G_k G_n-1-k
Gn+1 = sum_k=0^n G_k G_n-k
Where G_0 = 1, and G_1 = 1


Induction
WTS sum_i=0^n x^i = (x^{n+1} - 1) / (x-1)

Let Sn be the statement that the above formula holds for a particular n in N
S1: 1 + x = (x^2 - 1) / (x-1) = x+1 so holds
Assume Sn holds, will show Sn+1 holds
sum_i=0^{n+1} x^i = x^{n+1} + sum_i=0^n x^i = x^{k+1} + x^{k+1} - 1 / x - 1
= x^k+2 - 1 / x - 1
So S1 is true and Sn -> Sn+1

Principle of Mathematical Induction
For S_[infty], if base case is true, and inductive step shows Sn => Sn+1
Then Sn for all n in N



## Lecture 6

Strong Induction
Change inductive step from assume S_k, to S1, ..., S_k are true to show that S_k+1 is true



## Lecture 8

In any finite graph, there exists >2 distinct vertices with the same degree
deg_c(x) <= |V| - 1
deg_G: V -> [|V| - 1]
since |V| > |V| - 1
by the pigeonhole principle, degree is not injective so at least 2 must share a weight

Graph Isomorhpisms
G = (V,E) H = (W, F)
f: V->W is bijection and xy in E iff f(x)f(y) in F

is an equivalence relation. i.e.
- G iso G
- G iso H, then H iso G
- G iso H and H iso I, then G iso I

Path is sequence of distinct vertices with no repeats and there exists an edge between each
Walk is a connected path with repeats

Subgraph of G = (V,E) is H = (W, F) where W subseteq V, and F subseteq E

Define P_n = ([n], {{1,2}, {2,3}, {3,4}, ..., {n-1,n}})
C_n = same shit but with cycle

Connected graph if for any x, y in V, there exists a path from x to y



## Lecture 9

Acyclic if no cycles, AKA a forest
A tree is a connected forest
A leaf of a tree is a vertex of degree 1

Eulerian graph: a walk that goes through each edge once and ends up at the start (can repeat vertex)
i.e. if theres a sequence x_0, ..., x_t s.t.
x_t = x_0 and
x_i x_i+1 in E
for all e in E, exists unique i in [t]-1 s.t. e = x_ix_i+1
Call the sequence a eulerian circuit

Graph is Eulerian iff connected and every vertex has even degree
=> is coz every vertex must have one edge going in and one going out, and connected since otherwise no path to disconnected edges

<= is harder
Assume connected and even degrees
Construct circuit recursively
A partial eulerian circuit is a walk x_[t] s.t. x_t = x_0 and all edges are distinct. Partial coz some edges might not be included.
(1) start with trivial (x_0) for any x_0 in V
(2) suppose (x_[t]) is PEC. If all edges are traversed, then algo stops.
(3) Else, choose argmin_i x_i in PEC s.t. x_i has an untraversed edge.
(4) Start new walk as long as possible (u_[s]) starting at u_0 = x_i as long as possible, without retraversing edges. Then, u_s = u_0.
(5) replace x_i with the new path, this is larger. Repeat (2)


## Lecture 10

Hamiltonian Graphs: visit each vertice exactly once
i.e. if there exists cycle x_[n] s.t. V = x_[n], where each edge appears only once

if G = (V,E) s.t. deg_G(x) >= |V|/2, for x in V, then G is hamiltonian
Let x_[t] be a maximal path, all vertices adjacent to x_i must be in the path, otherwise path could be extended
Since deg(x_i) >= n/2, => t-1 >= n/2 => t > n/2
Denote X as All edges incident to x1 and all incident to xt
There exists a mapping f: X -> [t-1], f(x1, xi+1) = i, f(xixt) = i
|X| > n/2 + n/2 = n > t-1
By pigeonhole there exists i s.t. x1, xi+1 in E and xixt in E. So we can reverse it
(x_1, x_2, ..., xi, xt, x_t-1, ..., x_i+1) is a cycle
So we have cycle of length t, wts t = n
If t < n, there exists y in V s.t. y not in x_[t] but |{z in V: z not in x_[t]}| = n - t < n - n/2 = n/2
but deg(y) >= n/2, so there is some x_j in t s.t. y x_j in E. Therefore, we can extend the point into the path into a maximal path of length t+1, which contradicts maximum. Therefore t=n, and so all vertices must have been covered

Graph coloring
Color vertices such that no 2 vertices have the same color, with least number of colors.
Proper coloring of G is a set C with function
phi: V->C
s.t. phi(x) neq phi(y) if xy in E

The smallest t in N for which G has a proper coloring with |C| = t is called the chromatic number of G, denoted Chi(G).

Theorem: A graph is 2-colorable iff it has no odd cycle.
=> Assume 2-colorable. Define A as vertices of first color, and B as vertices of 2nd color.
If x_[n] is a cycle starting x1 in A, then odd indicies must be in A and even ones in B, if n is even, then it works, if n is odd, then x_n must be in A and adjacent to x1 which is also A, contradiction.

<= Assume no odd cycle. Call it G. WLOG G is connected. Coloring between seperated components is independent with each other
For x,y in V define d(x,y) = # edges in a smallest path from x to y. Let v_0 in V and define A = {v in V: d(v_0, v) is even} and B is V / A
Claim that
phi: V -> {0, 1}
phi(v) = 0 if v in A else 1
is a proper coloring. Suppose not. Vertices in A that are adjacent w/ the same color. Then d(v_0, x), d(v_0, y) are even. Let the shortest paths be defined as v_0, x_[n], and v_0, y_[m]
We know that d(v_0, x) = n and d(v_0, y) are m
If xi != yj for all i, j. Then we can take a cycle of length 1 + n + m (odd) by taking
(v_0, x_1, ..., x_n, y_m, ..., y_1)
Contradicts no odd cycle. So exists x_i = y_j, and take i, j as large as possible
(x_i, x_i+1, ..., x_n, y_m, y_m-1, ..., y_j-1)
(n-(i-1)) + (m-j) = n + m - (i + j) + 1


## Lecture 11


If G = (V, E) is a graph, for any W subseteq V, the subgraph induced by W is the subgraph H = (W, F), where F is all edges with both endpoints in W.

Spanning subgraph is a subgraph H = (W, F) where W = V, i.e. just deleted edges
Complete graph of n vertices is called K_n
Independent if no edges at all

Chi(K_n) = n
2-colorable graphs are also called bipartite graphs, i.e. V = A disjoint union B, and subgraphs induced by A and B are independent (i.e. edges all have 1 end in A and the other in B)

Complete bipartite graph K_{m,n} = (V,E), V = V1 union V2, where |V1| = m and |V2| = n, and xy in E iff x in V1, y in V2

Clique in G is a K subset V such that subgraph induced by K is complete.
Clique number of G, omega(G) = max clique size in G
omega(G) <= Chi(G), since we need at least omega(G) colors to color the clique

Proposition
For t >= 3, exists G_t s.t. omega(G_t) = 2 and Chi(G_t) = t

Proof
Construct G_t inductively. Start with G_3 = C_5. Suppose G_t = (V_t, E_t) has Chi(G_t) = t, and omega(G_t) = 2.
V_t = {x_1, ..., x_n_t}. n_t = |V_t|
V_{t+1} = {x_1, ..., x_n_t, y_1, ...., y_n_t, z}
|V_{t+1}| = 2|V_t| + 1

E_{t+1} = E_t union {xiyj : xixj in E, for 1 <= i, j <= nt} union {zyi: 1<=i<=n_t}



## Lecture 12

Greedy Graph Colorings
Not optimal

Let G be finite graph
Order vertices V = {x_[n]}
use natural numbers for colors
1. Color x1 with 1
2. if x_[k] have been colored, then color x_k+1 with smallest color that works, i.e. different from all edge colors
3. Repeat 2


Definition
Let G be a finite graph on n vertices. It is an interval graph if there are closed intervals I_i = [a_i, b_i] for all vertices s.t. for all i != j, x_i x_j in E iff I_i intersect I_j not empty


Theorem
If G is interval graph, then chi(G) = omega(G)

Proof
Let V = {x_[n]}, I_i = [a_i, b_i], x_i x_j in E iff I_i intersect I_j neq empty

Reorder into increasing a_i's and apply greedy coloring
When we color x_i, it must be the color equal to the number of intersections it has with intervals before it
So x_i with all previously colored vertices form a clique, since all of them share a_i

Planar Graphs
Graphs with no crossing edges
Can redraw them to use curved lines or whatever in order to uncross the edges
Not always possible to untangle

A face of a planar drawing of a graph is a region bounded by edges and vertices not containing any vertices or edges in its interior (the outside of the graph also counts as a face)

Euler's Formula
If a graph G is connected planar graph. Every planar drawing of G satisfies
|V| - |E| + |F| = 2
(Not opposide direction)

Proof by induction on the number of edges
BC. |E| = 0, implies |V| = 1 and |F| = 1. So satisfies.
IS. Suppose holds for all graphs with < |E| edges. Pick any edge. Define G' = (V', E'). If G' is connected, then by induction we know it satisfies and G has 1 more face and 1 more edge, so still satisfies.
Otherwise, 2 graphs, sum has 1 less face, and 1 less edge

Theorem
Let G be a planar graph with |V| >= 3, so
|E| <= 3|V| - 6
If no cycle of size 3, then |E| <= 2|V| - 4

Proof
Let P = {(e, f): e in E and f in F w/ e as a boundary}
Each e is at most bordering 2 faces (might be one). So |P| <= 2|E|.
Each f has at least 3 edges on its boundary, so
|P| >= 3|F|, implies
|F| <= 2/3 |E|
So by euler's
|E| = |V| + |F| - 2 <= |V| + 2/3 |E| - 2, implies
1/3 |E| <= |V| - 2 implies |E| <= 3|V| - 6

If there is no 3 cycle, then each face has at least 4 edges, and so |P| >= 4|F|, blah blah
|E| <= 2|V| - 4

Can show that K_5 is not planar
|V| = 5, but |E| = 5C2 = 10 > 3|V| - 6 = 9
K_n for all n >= 5 are also not planar since contains K_5 as a subgraph

Why is bipartite K_3,3 not planar
|V| = 6 and |E| = 9, contains no odd cycle, so if it is planar, |E| <= 2|V| - 4
2(6) - 4 = 8 < 9 = |E|
So not planar

Kuratowski's theorem
A graph is planar iff it does not contain a subgraph homeomorphic to K_5 or K_3,3

Homeomorphic
if the elementary subdivision of G at e in E is the graph G' where V' = V union {z} for some new z. And with E' = (E \ {xy}) union {xz, zy}

Homeomorphic if 2 graphs can be obtained from the same graph though elementary subdivision.
(Also every graph homo to itself)

4 color theorem.
Every planar graph G has X(G) <= 4



## Lecture 13

Let X be a set and A, B subset X
|X \ (A union B)| = |X| - |A| - |B| + |A intersect B|
|X \ union_i A_i| = |X| - sum_i |A_i| + sum_{i neq j} |A_i intersect A_j| - sum_{i neq j neq k} |A_i intersect A_j intersect A_k} ...

Principle of Inclusion Exclusion
Let X be finite set, let A_[n] subset X, then |X \ A_[n]| = sum_{S subset [m]} (-1)^|S| |intersect_{i in S} A_i |

Reformulation
Let X be a set. And P_[n] be properties of elements of X (so A_i = {x in X: x satisfies property P_i}
For S subset [m], let N(S) be the number of elements of X which satisfy Pi for i in S. So number of elements that satisfy none of the properties is above

Derangements
n! possible permutations
12345
42513
So 2 is a fixed point
Derangement is a permutation with no fixed points
# of derangements is sum_k=0^n (-1)^k nCk (n-k)!

Proof
Let A_i = {sigma in x : sigma(i) = i} (permutations that fix point i)
# of derangements total is |X \ (union_i A_i)|
= sum_{S subset [n]} (-1)^|S| | intersection_i in S A_i |
Split on sizes of S
= sum_{k=0}^n sum_{S subset [n], |S| = k} (-1)^k |intersect_i A_i|
if |S| = k, then
|intersect A_i| = |{sigma in X: sigma(i) = i, for all i in S}|
= |{sigma: [n]\S -> [n]\S | sigma is a bijection}|
= |[n] \ S| ! = (n-k)!

= sum_{k=0}^n nCk (-1)^k (n-k)!



## Lecture 14


inclusion exclusion principle
Let X be a finite set, and A_[n] subset X. Then
|X \ (union_i A_i)| = sum_{S subset [n]} (-1)^|S| |intersect_i A_i|

Proof by induction on n
m = 1, then X = A_1 disjoint union (X \ A_1), and we have
|X| = |A_1| + |X \ A_1|
|X\A_1| = sum_{S subset [1]} (-1)^|S| |intersect_i A_i|

IS. Suppose holds for 1, ..., k
Let
X' = A_{k+1}, A_i' = A_i intersect X' subset X'
X'' = X \ A_{k+1}, A_i'' = A_i intersect X'' subset X''

For any S in [k], intersect_i A_i = (intersect_i A_i') disjoint union (intersect_i A_i'')
|intersect_i A_i| = size of other 2

Euler phi Function
For n in N, n >= 2,
phi(n) = |{x in [n]: gcd(x, n) = 1}|
i.e. x and n share no common factors, i.e. relatively prime

Theorem
For n in N, n >= 2, let p_[m] be distinct prime divisors of n. Then,
phi(n) = n prod_{i=1}^m (p_i - 1) / p_i

Proposition
Let n >= 2, let p_[k] be some distinct prime divisors. Then number of elements of [n] which are divisible p_i for all i is n / p1p2p3...pk in N

Proof
Elements in [n] divisible by every p_i have the form p1p2...pk r for some r in N, such that this is <= n. So number of r's that can suffice this is
|r in N: r <= n/p1p2..pk|, i.e. is equal to n/p1p2...pk

Proof of Theorem
GCD(x,n) neq 1 iff p_i | x for some i, so
phi(n) = |{x in [n]: p_i not divides x for all i in [m]}|
Let X = [n] and A_i = {x in [n]: p_i | x}, for i in [m]

phi(n) = |X \ (union_i A_i)|
= sum_{S subset [m]} (-1)^|S| |intersect_i A_i|
By the proposition
= sum_{S subset [m]} (-1)^|S| n/prod_{i in S} p_i
By (*)
= n/p1p2...pn sum_{S subset [m]} (-1)^|S| prod_{i not in S} p_i
= n/p1p2...pn (p1 - 1)(p2 - 1)...(pm - 1)


Generating Functions
The generating function of a sequence a_[n] is the power series
F(x) = sum_{n=0}^infty a_n x^n
Power series can be multiplied
Note. We don't require F(x) converges. Merely a formal power series.

Ex. Generating function of a_n = 1 for all n in Z>=0 is:
F(x) = sum_{n=0}^infty x^n = 1/(1-x)
AKA the infinite geometric series

Ex. GF of a_i = 1 if i <= n else 0
F(x) = sum_{i=0}^n x^n = (1 - x^{n+1}) / (1-x)
AKA the finite geometric series

Generating functions only coz it lets us take products of sequences as follows:
A(x) = sum a_n x^n
B(x) = sum b_n x^n
A(x)B(x) = sum c_n x^n
where c_n = a_0 b_n + a_1 b_{n-1} + ... + a_n b_0 = sum_{k=0}^n a_k b_{n-k}

If A(x) and B(x) are actual functions, then this is a proposition, otherwise, it is a definition

Distributing Apples
How many ways to distribute n apples to 5 distinct people?
Each person must have at least 1 apple. Dots and Bars solution
4 bars between all the apples, bars next to each other. n - 1 choose 4 possibilities

Alternate Solution using GF
Simplification: How many ways to distribute n apples to 1 person, s.t. person has at least 1 apple?
a_n = 0 if n = 0, 1 if n > 0.
GF is defined
F(x) = x + x^2 + x^3 + ... = x sum x^n = x / (1 - x)

For 5 people its
(x + x^2 + ...)^5 = sum c_n x^n
= (a_0 + a_1 x + a_2 x^2 + ...)^5
where c_n = sum_{i1 + ... + i5 = n} a_i1 a_i2 ... a_i5
= sum_{i1 + ... + i5 = n} # of ways to distribute i1 apples to the first person, i2 .... under the condition that each person gets at least 1
= # of ways to distrbute n apples to 5 people with at least 1 apple each

sum c_n x^n = (x / 1-x)^5 = x^5 / (1-x)^5
= x^5/4! d^4/dx^4 (1 / 1-x)
= x^5/4! d^4/dx^4 sum x^n
= x^5/4! sum n(n-1)(n-2)(n-3) x^{n-4}
= sum n(n-1)(n-2)(n-3)/4! x^{n+1}
= sum nC4 x^{n+1}
= sum_{n=1}^infty (n-1 C 4) x^n
c_n = (n-1 C 4)

Example
How many ways to make a basket of 20 fruits consisting of apples, pears, oranges and grapefruit s.t. it has at >= 1 apple, <= 3 pears, multiple of 4 oranges.

Generalize to n fruits
Find GFs for each fruit and take the product
Apples: # of baskets with only apples. a_0 = 0, a_i = 1 for all i > 0GF = x + x^2 + x^3 ... = x/1-x
Pears: 1 + x + x^2 + x^3
Oranges: 1 + x^4 + x^8 + ... = 1 / 1-x^4
Grapefruit: 1 + x + x^2 + ... = 1 / 1-x

GF for number of ways to make a basket with n fruits is product of all prior functions
(x / 1-x) (1 + x + x^2 + x^3) (1 / 1 - x^4)(1 / 1 - x)
= x(1 + x + x^2 + x^3) / (1 - x)^2 (1 - x^4)
= x(1-x^4 / 1-x) / (1-x)^2 (1-x^4)
= x/(1 - x)^3
= x/2 d^2/dx^2 1/1-x
= x/2 sum n(n-1) x^{n-3}
= sum nC2 x^{n-1}
= sum_1 (n+1 C 2) x^n
20 + 1 Choose 2 is the answer.

Example
Find number of integer solutions to x1 + x2 + x3 = n
where n >= 0 in Z.
x1 >= 0 is even
x2 >= 0
2 >= x3 >= 0

GF Solution
# of solutions when x2 = x3 = 0 is
1 + x^2 + x^4 + x^6 + ... = 1 / 1-x^2
# of solutions when x1 = x3 = 0 is
1 + x + x^2 + x^3 + ... = 1 / 1-x
# of solutoins when x1 = x2 = 0 is
1 + x + x^2

GF is
(1 + x + x^2) / (1-x^2)(1-x)
= (1 + x + x^2) / (1-x)^2 (1+x)
Partial Fractions
A/(1+x) + B/(1-x) + C/(1-x)^2
Want
A(1-x)^2 + B(1-x)(1+x) + C(1+x)(


Generating Functions solve combinatoric problems with algebra and calc

What is the power series of 1 / (1-x)^k for k in N?
We know 1/ 1-x is the generating function for the number of ways to distribute n apples to 1 person.
So (1 / 1-x)^k is the generating function for the number of ways to distribute n apples to k people (with no constraints).
So the power series of 1 / (1-x)^k has coefficients (n + k - 1 choose k - 1)

Newton's Binomial Theorem
Original Binomial Theorem
(1 + x)^n = sum_{k=0}^n nCk x^k
What is n not in N?
Can view as infinite sum
(1 + x)^n = sum_{k=0}^infty nCk x^k
Since aCb = 0 if a < b by definition

nCk = P(n, k)/k!
What is P(p, k) for p in R?
P : R x Z>=0 -> R is defined recursively
P(p, 0) = 1 for all p in R
P(p, k) = p P(p-1, k-1) for p in R, k in N.

(omg its the gamma function i think)
pCk = P(p, k) / k! for p in R and k in Z>=0

Ex. 1/2 choose 3 = 1/2 (-1/2) (-3/2) / 3! = 1/16

Back to Newton's
For all p in R, p != 0.
(1+x)^P = sum pCn x^n


Application
Number of lattice paths from 0,0 to n,n is 2nCn
Theorem: Generating function for number of lattice paths from 0,0 to n,n for n >= 0 is
1/sqrt(1 - 4x)

Proof
WTS
(1-4x)^{-1/2} = sum 2nCn x^n
By Newton's, we know that
(1-4x)^{-1/2} = sum -1/2 C n (-4x)^n
= sum (-1)^n 2^{2n} (-1/2 C n) x^n
So we WTS
(-1/2 C n) = (-1)^n / 2^{2n} (2n C n)

Lemma: P(p, n+1) = P(p, n) (p-n)
Induction on n
n = 0, P(p, 1) = p P(p-1, 0) = p = P(p, 0)
Suppose holds for n, wts holds for n+1
P(p, n+2) = p P(p-1, n+1)
By induction
= p P(p-1, n) (p-1-n)
= P(p, n+1) (p - (n+1))

Lemma: (-1/2 C n) = (-1)^n / 2^{2n} (2n C n)
Induction on n
n=0 (-1/2 C 0) = 1 = (-1)^0 / 2^0 (0 C 0)
Suppose holds for n,
(-1/2 C n+1) = P(-1/2, n+1) / (n+1)!
= P(-1/2, n) (-1/2 - n) / (n+1)! by lemma
= -(2n + 1)/2(n+1) * P(-1/2, n)/n!
= -(2n + 1)/2(n+1) * (-1/2 C n) by induction
= -(2n + 1)/2(n+1) * (-1)^n / 2^{2n} (2n C n)
= (-1)^{n+1} / 2^{2n + 1} (2n + 2)! / (2n+2) (n+1)! (n+1)! / (n+1)
= (-1)^{n+1} / 2^{2(n+1)} (2 (n+1) Choose n + 1)

Partitions of an integer
Ways to write an integer as the sum of any number of natural numbers
Denoted p_n
p_0 = 1 by convention
p_4 = 5
p_5 = 7
What is the GF? Consider
(sum_{m=0}^infty x^m_1) (sum x^{2m_2}) (sum x^3m_3) ... = sum c_n x^n
c_n = sum_{m1, m2, m3, ..., where m1 + 2m2 + 3m3 +... = n} 1
Sum must be finite since n is finite
Which is the number of partitions of n. (m1 1's, m2 2's, m3 3's ...)

The earlier large ass sum is equal to (1/1-x)(1/1-x^2)...
So the GF of p_n is prod 1 / 1-x^k

odd parts are partitions made up of odd integers,
distinct parts are partitions made up of distint integers

Theorem: # of partitions with odd parts = # of partitions with distinct parts.



## Lecture 16

GF for p_n is
F(x) = prod_{k=1}^infty 1/1-x^k
GF for a_n is
A(x) = prod_{k=1}^infty 1/1-x^{2k-1}
GF for b_n is
B(x) = prod_{k=1}^infty (1+x^k)
This is because the expansion is:
= sum_{n = 0}^infty c_n x^n
where
c_n = sum_{S subset N, sum_{k in S} k = n} 1
= |{S subset N: sum_{k in S} k = n}| = b_n

B(x) = prod (1 + x^k) * (1 - x^k) / (1 - x^k)
= prod (1 - x^{2k}) / (1 - x^k)
= 1 / prod ( 1 - x^{2k-1})
= A(x)
So a_n = b_n for all n.

Exponential Generating Functions
The ExGF of a_n
E(x) = sum_{n=0}^infty a_n/n! x^n

Ex. a_n = 1
E(x) = sum x^n / n! = e^x

Ex. E(x) = exp{2x}
Then exp{2x} = sum 1/n! (2x)^n = sum 2^n / n! x^n
So the sequence is 2^n, which is the total number of binary strings of length n

Multiplication of EGF
A(x) and B(x) are EGFs
A(x)B(x) = (sum_i a_i / i! x^i) (sum_j b_j / j! x^j)
= sum_{i, j} a_i b_j / i!j! x^{i+j}
= sum_{n} x^n sum_{i + j = n} aibj/i!j!
= sum_n 1/n! (sum_k^n n! / k!(n-k)! a_k b_n-k) x^n
= sum_n 1/n! (sum_k^n nCk a_k b_n-k) x^n
So the bracket term is the c_n

What is the # of ternary strings of length n where the # of zeros is even.
Find EGF for each digit 0, 1, 2
0: 1 + x^2/2! + x^4/4! + ...
= 1/2 (1 + x^2/2! + x^4/4! + ...) + same thing again
= 1/2 (1 + x/1! + x^2/2! + x^3/3! + ...) + 1/2 (1 - x/1! + x^2/2! - x^3/3! + ...)
= e^x / 2 + e^-x / 2 = (e^x + e^-x) / 2
For 1 and 2, its always true so
1: e^x
2: e^x

So EGF in total is
(e^{3x} + e^x) / 2
= 1/2 (sum_n 3^n/n! x^n + sum_n 1/n! x^n)
= sum 1/n! (3^n + 1 / 2) x^n
There are 3^n + 1 / 2 total strings that satisfy this.

Example
How many ternary strings have at least 1 0 and 1 1
EGFs are
0: x + x^2/2! + x^3/3! + ... = e^x - 1
1: x + x^2/2! + x^3/3! + ... = e^x - 1
2: e^x (i guess its not 0 coz no constraints)

EGF = e^3x - 2e^2x + e^x
= sum 1/n! (3^n - 2 * 2^n + 1) x^n

Recurrences Equations
Linear Recurrence is of the form
c_0 a_{n+k} + c1 a{n+k-1} + ... + ck an = g(n)
and c0 != 0 and ck != 0 (otherwise it can be simplified
and g is a function. Called homogenous if g = 0

E.g. F_{n+2} - F_{n+1} - F_n = 0 (fibonacci)

Want a systematic way to solve these
Let V be a vector space of functions f: Z -> C. The advancement operator is the linear map
A : V -> V. Where for f in V, (Af)(n) = f(n+1). i.e. (A^k f)(n) = f(n+k)

Example
Let f(n) = an from fibonacci, we can say that (A^2 - A - 1)f = 0.

Find a_n s.t. a_0 = 3 and a_n+1 = 2an
By letting f(n) = an, equivalent to
Af = 2f
(A - 2)f = 0 and f(0) = 3
Try f(x) = c 2^n. Then
(Af)(n) = f(n+1) = c 2^{n+1} = 2 c2^n = 2f(n)
f(0) = c 2^0 = c = 3, so c = 3
So Af = 2f. I.e. an = f(n) = 3 * 2^n

Solving linear recurrence
c_0 a_{n+k} + c1 a{n+k-1} + ... + ck an = g(n)
is equivalent to solving
(c_0 A^k + c_1 A^{k-1} + ... + c_k) f = g
where f(n) = a_n, i.e.
p(A) f = g
where p(A) is a polynomial
This is called advancement operator equation

Example. Find all solutions to
(A^2 + A - 6) f = 0
p(A) = A^2 + A - 6 = (A + 3)(A - 2)
(1) If (A - 2) f = 0, then p(A) f = 0
(2) If (A + 3) f = 0, then p(A) f = 0

so we want to union the solutions to each
(1) Solutions are f(n) = c_1 2^n for any c_1 in C
(2) Similar. f(n) = c_2 (-3)^n for any c_2 in C

Since p(A) is a linear operator. the sum f(n) = c1 2^n + c2 (-3)^n is also a solution to p(A) f = 0.
So a 2-parameter family of solutions, and these are all the solutions (will be proved later)

WTS in general, the solutions to the homogenous eq.
p(A) f = 0
is a k-parameter family, where k = deg(p).

Example. Let tn be the number of ternary strings of length n which never contain the sequence "20".
t0 = 1
t1 = 3
t2 = 3^2 - 1

Step 1. Find recurrence relation
Step 2. Solve

1. Partition tn+2 according to last digit. If it is 1 or 2, rest can be any good string of length n+1. So 2 t_{n+1} choices.

If it is 0, then the remaining n+1 characters can be any good string that doesn't end in 2. So t_{n+1} - t_n choices.

Therefore,
t_{n+2} = 3t_{n+1} - tn
t_{n+2} - 3t_{n+1} + tn = 0
(A^2 - 3A + 1) f = 0
Roots are
(3 +- sqrt(5)) / 2

In general, solutions to (A - r) f = 0 are f(n) = c r^n
c1 (3 - sqrt(5))/2 ^ n
c2 (3 + sqrt(5))/2 ^ n

Sum is the general
f(0) = 1 = c1 + c2, so c2 = (1-c1)
f(1) = 3 = blah blah blah
Algebra



## Lecture 17

Theorem. Set of solutions to homogeneous advancement equation is a k-dimensional subspace of V = {f: Z -> C}, i.e. is a k-parameter family.
If r_[k] in C \ {0} are distinct, then general solution to
(A - r1)(A - r2) ... (A - rk) f = 0
is
f(n) = b1 r1^n + b2 r2^n + ... + bk rk^n

What if theres a repeated root
Consider (A - 2)^2 f = 0
f(n) = c1 2^n is a solution since (A - 2) f = 0
f(n) = c2 n 2^n is also a solution

General solution to (A - r)^k f = 0 is
f(n) = c1 r^n + c2 n r^n + c3 n^2 r^n + ... + ck n^{k-1} r^n

Example
a0 = 1, a1 = 2, a2 = 4, a3 = 4
(A^4 + 2A^3 - 12A^2 + 14A - 5) f = 0
(A - 1) (A^3 + 3A^2 - 9A + 5) f = 0
(A - 1)^3 (A + 5) f = 0

f(n) = c1 (-5)^n + c2 1^n + c3 n 1^n + c4 n^2 1^n
= c1 (-5)^n + c2 + c3 n + c4 n^2

f(0) = c1 + c2 = 1
f(1) = -5c1 + c2 + c3 + c4 = 2
f(2) = 25c1 + c2 + 2c3 + 4c4 = 4
f(3) = -125c1 + c2 + 3c3 + 9c4 = 4

Solve w/ linear algebra

Non-homogenous Equations
(A + 2)(A - 6) f = 3^n
General solution is
f1(n) = c1(-2)^n + c2 6^n
If we can find just a single solution to the first equation f0 (called a particular solution), then
(A + 2)(A - 6) (f0 + f1) = (A + 2)(A - 6) f_0 + (A + 2)(A - 6) f1
= 3^n + 0 = 3^n
Just need to find f0

try f_0(n) = d3^n
(A-6) f_0(n) = d 3^{n+1} - 6 d 3^n = - d 3^{n+1}
(A+2)(A-6) f_0(n) = -d 3^{n+2} + 2(-d 3^{n+1})
= -15 d 3^n = 3^n
iff d = -1/15
f_0(n) = -1/15 3^n is a particular solution

Example
(A+2)(A-6) f = 6^n
f(0) = 1, f(1) = 5

f(n) = f_0(n) + c1 (-2)^n + c2 6^n
where f_0(n) is a particular solution
f_0(n) = d 6^n
(A - 6) f_0(n) = 0 So not a particular solution
Trick is to add a factor of n
f_0(n) = dn6^n
(A - 6) f_0(n) = d 6^{n+1}
(A+2)(A-6) f_0(n) = d6^{n+2} + 2d6^{n+1} = 48 d 6^n
iff d = 1/48


## Lecture 18

Lines and regions in the plane
No parallel lines, no 3 intersections at the same point
Let rn be the number of regions in the plane bounded by n lines
r1 = 2, r2 = 4, r3 = 7, r4 = 11

r_{n+1} = rn + n + 1
(A - 1) f(n) = n + 1 (non homo advancement equation)
General solution is
f(n) = c1^n + f_0(n)
Try f_0(n) = d1n + d2n^2
(A - 1) f_0(n) = d1(n+1) + d2(n+1)^2 - d1n - d2n^2
= d1 + 2d2n + d2
= 2d2 n + (d1 + d2) = n+1
iff 2d2 = 1 and d1 + d2 = 1


General solution to (A - 2)^2 f = 3^n + 2n
f(n) = c1 2^n + c2 n 2^n + f_0(n)
f_0(n) = d1 3^n + d2 n + d3
(A - 2) f_0(n) = d1 3^{n+1} + d2(n+1) + d3 - 2d1 3^n - 2d2n - 2d3


Formalizing the approach


Using GFs to solve recurrence Equations
rn + rn-1 - 6rn-2 = 0
r0 = 1, r1 = 3

f(x) = sum rn x^n
x f(x) = sum rn x^{n+1} = sum_{n=1}^infty r_{n-1} x^n
-6x^2 f(x) = sum -6 rn x^{n+1} = sum_{n=2} -6 r_{n-2} x^n

f(x) + x f(x) - 6 x^2 f(x) = r0 + r1x + r0x + sum_{n=2} (rn + r_{n-1} - 6r_{n-2}) x^n
By definition of recurrence,
= 1 + 4x + 0

So
f(x) = (1 + 4x) / (1 + x - 6x^2)
By partial fractions
= -1 / 5(1 + 3x) + 6 / 5(1-2x)
Can be written as power series


r_n - r_{n-1} - 2r_{n-2} = 2^n
r_0 = 2, r_1 = 1.
Let R(x) = sum rn x^n

sum_2^inf r_n x^n = sum_0^inf r_n x^n - 2 - x = R(x) - 2 - x
sum_2^inf r_{n-1} x^n = sum_1^inf r_n x^{n+1} = sum_0^inf rn x^{n+1} - 2x = xR(x) - 2x
sum_2^inf r_{n-2} x^n = sum_0^inf r_n x^{n+2} = x^2 R(x)

R(x) - 2 - x - xR(x) + 2x - 2x^2R(x) = 1/1-2x - 1 - 2x
(1 - x - 2x^2) R(x) - 2 + x = 1/1-2x - 1 - 2x
Solve for R(x), partial fractions, expand as series, then equate rn and the term inside

Nonlinear Recurrence
What is the number c_n or Rooted Unlabeled Binary Ordered Trees with n leaves?
c1 = 1, c2 = 1, c3 = 2, c4 = 5

F(x) = sum_{n=1}^inf c_n x^n = x + x^2 + 2x^3 + 5x^4 + ...

c_n = sum_{k+l = n} c_k c_l = sum_{k=1}^{n-1} c_k c_{n-k} for all n >= 2

F(x)^2 = sum_{




