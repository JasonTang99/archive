---
course: "CSC373"
title: "CSC373 - Final Review"
tags: [undergrad, exam-review]
---

Divide and Conquer
Don't fuck it up again idiot
Split into parts, assume solution for parts and combine
T(n) = aT(n/b) + f(n)
f(n) = O(n^{log_b a-\epsilon}), then T(n) = \Theta(n^log_b a)
f(n) = Theta(n^log_b a), then T(n) = Theta(n^{log_b a} lg n)
f(n) = Omega(n^{log_b a + epsilon}) and af(n/b) <= cf(n), then T(n)=Theta(f(n))

R2 Closest Pair, combine with margin delta as min distance of both halves. Sort strip by y, for each point only check 11 next points. No points can lie in the same delta/2 box, points more than 2 boxes apart are more than delta away so we don't care.
Karatsuba: Split integers into half, replace 4 mults with 3.
Quicksort Median selection:
m is size of groups, median is bigger than n/2m medians, and in each size m groups, it is bigger than m//2 of those. So in total, our median of medians is bigger than (n/2m)(1 + (m-1)/2) = (n/2m) (m+1)/2 = n(m+1)/4m
T(n) = T(n/m) + T(n - n(m+1)/4m)
In the case of m = 5
T(n) = T(n/5) + T(n - n(6)/20) = T(n/5) + T(n - 3n/10)
For it to be linear, we want T(n/m) to be some linear T(cn/m), and for T(n - n(m+1)/4m) to be cn - cn(m+1)/4m such that -cn(m+1)/4m outweighs cn/m, i.e. -(m+1) > 4
And m = 5 is the first value for which it works

Randomized Algorithms
Small amount of time in expectation
Linearity of Expectation: E[X+Y] = E[X] + E[Y]
Union Bound: Pr[A union B] <= Pr[A] + Pr[B]

Exact Max k SAT
Weight on k-literal clauses, satisfy maximum weight
Set literal true and false with 1/2 prob. Pr[C_i not sat] = 1/2^k, Pr[C_i sat] = 1 - 1/2^k. Expected weight = sum_i w_i Pr[C_i sat] = (2^k - 1) / 2^k sum_i w_i >=(2^k - 1) / 2^k OPT
Derandomization: E[W(T)] = Pr[x1=T] E[W(T) | x_1=T] + Pr[x1=F] E[W(T) | x_1=F]
Method of Conditional Expectations
At least one of the 2 conditional expectations is at least E[W(T)], pick that one
To compute, set the conditioned values, if C_i = True, set prob to 1, if C_i = False set prob to 0, if there are l literals left in C_i, prob is (2^l - 1) / 2^l.

Max SAT, any number of literals in C_i and weights w_i
ILP Formulation:
x_i in {0, 1} (setting literals)
z_j in {0, 1} (if clause j is satisfied)
Maximize sum_j w_j z_j
Subject to
sum_{x_i in C_j} x_i + sum_{not x_i in C_j} (1-x_i) >= z_j for j in {1, ..., m}
Relax the x_i, z_j to [0, 1] such that LP
Randomly round with prob x_i to 1, and 1-x_i to 0
Pr[C_j sat] if C_j has k literals = 1 - prod_{x_i in C_j}(1 - x_i) prod_{not x_i in C_j} x_i >= (by AM-GM inequality) 1 - (sum_{x_i in C_j}(1-x_i) + sum_{not x_i in C_j} x_i / k)^k >= (by LP constraint) 1 - ( (k - z_j) / k)^k
Claim 1 - (1- z/k)^k >= (1 - (1-1/k)^k)z for all z in [0,1] (proof by convexity)
Pr[C_j sat] >= 1 - ( 1 - z_j/k)^k >= (1 - (1-1/k)^k) z_j >= (1 - 1/e) z_j
So we have a 1-1/e approximation

2-SAT
Eliminate all unit clauses, set those literals. Create graph of 2n literals as vertices, for every clause (x or y) add edges not x -> y and not y to x. Satisfiable if no path from x to not x in either direction.

Random Walk and 2-SAT
Init randomly, while there is an unsatisfied clause (x or y), flip a random one to satisfy.
Claim: if there is a satisfying assignment, expected time to find is O(n^2)
Consider hamming distance (different literal assignments) between T_i and T_*, reaches d_i = 0 in O(n^2). d_{i+1} = d_i - 1 or +1, claim Pr[d_{i+1} = d_i - 1] >= 1/2
Since we consider an unsatisfied clause, T_* sats at least 1 of x, y. T_i sats none, 1/2 chance pick one where T_i and T_* differs. Need unsatisfied clause cause if T_i close to T_*, a random choice will likely increase distance, unsat narrows it down to 2 literals and at least 1 of them is different.
Let T_k,l be the expected number of iterations to hit distance l starting at k.

T_{i+1, i} <= 1/2 * 1 + 1/2 (1 + T_{i+2, 1}) = 1/2 + 1/2(1 + T_{i+2, i+1} + T{i + 1, i}
So T_{i+1, i} <= 2 + T_{i+2, i+1} <= 4 + T_{i+3, i+2} <= ... <= O(n) + T_{n, n-1} <= O(n)
T_{n,0} <= T_{n,n-1} + ... + T{1, 0} = O(n^2)
This is a drunken local search, Schoning extends this to k-SAT but its no longer polynomial, still improves upon the naive 2^n. Choose random assignment, repeat 3n times: if sat, stop, else pick unsatisfied clause, and flip random variable in clause. finds assignment with probability (k / (2 (k-1)))^n

Sublinear Algorithms
Searching in sorted list: Doubly linked sorted list with n elements
Searches if x exists in O(sqrt(n)) time
Select sqrt(n) random indicies, access each, find nearest one to x, keep going until found, reached an end of list, or reached other neighbor of x. Chernoff Bound says expected distance to x from the closest dart to the left is O(sqrt(n))

Average Degree in Graph
2+e-approx in expected time O(e^{-O(1)} sqrt(n)), so sublinear in terms of n
Degree sequences: Erdos-Gallai theorem - d_1 >= ... >= d_n is a degree sequence iff sum is even and sum_i^k d_i <= k(k-1) + sum_{k+1}^n d_i


Greedy Algorithm

Proof of the Optimality of Greedy with Earliest Finishing time
Assume contradiction that greedy is inoptimal
Let i_r+1 and j_r+1 be 2 compatible selections with the previous selections, where i_r+1 finished before j_r+1. Consider replacing the j_r+1 with i_r+1, this is still a solution that is also optimal, so the greedy solution is still optimal and our assumption is correct.

Interval Partitioning: n people to do jobs, we want to group jobs into the fewest number of partitions where all jobs in a partition are compatible

Proof of optimality
Absolute minimum # of classrooms is the max of conflicts within the sections.

Minimizing Lateness
Lateness lj = max{0, fj - dj}
Minimize the maximum lateness L = max_j lj
Total lateness minimization is NP-Complete
The optimal ordering is the earliest deadline first

Observation 1:
There is an optimal schedule with no idle time. A solution with schedule gaps has a faster schedule that is also optimal.
Obsetvation 2:
Define an inversion. (i,j) such that di < dj but j is scheduled before i
By definition the earliest deadline first has no inversions
Observation 3:
If no idle time has an invresion, it has a pair of inverted jobs scheduled consecutively.
Claim. Swapping these jobs doesn't increase lateness but reduces number of inversions by one.
Let l, l' be lateness before/after
So lk = l'k for all k != i,j
li can only go down since its earlier
lj' = fj' - dj = fi-dj <= fi - di = li
L' = max{li', lj', max lk'} = max{li,lj, max lk} = L

Assume contra, assume 1 inversion
Invert the times, Lateness is not increased. Where we still have an optimal solution but with 1 last inversion

Lossless Compression
Naive encoding: represent each label using k=logn bits
if document has length m, this uses mlogn bits
For english we need 26 character: 5 bits
If a,e,i,o,u occur more than x,q,z can we represent the more frequent characters with shorter bits?
We need prefix free encoding, map each label x to a bit-string c(x) such that for all distinct labels c(x) is not a prefix of c(y)
So we can read left to right, find the first point where the encoding works

Want to minimize sum^n_i=1 wi li where w is the frequency and l is the len of the encoding
We can represent the prefix free encoding as a tree

Huffman Coding
Build a priority queue by adding (x, wx) for each symbol x
While |queue| >= 2
- Take 2 smallest frequencies and combine them into a parent node with frequencies wx + wy
For each left and right branch assign 0 and 1, and then we get encoding for each symbol based on the frequencies
O(n) time if labels are given to you in increasing frequencies, O(nlogn) otherwise

Lemma: if wx<wy, then lx > ly in any optimal tree. Proof: otherwise swapping x and y will strictly reduce overall length
Lemma: There is an optimal tree where 2 least frequent symbols are siblings. Proof: prove they first have same longest length. Then if they are not siblings, chop the tree and rearrange the tree to make them siblings (exercise). If there is another one with longer length than 2nd lowest, then we can swap them and then the total length must decrease and the original tree is not optimal.

Huffman Proof:
Let x and y be the 2 lowest freq
Huffman combines them into xy
Let H' and T' be trees obtained from H and T by treating xy as one symbol with freq wx+wy
Len(H') <= Len(T')
Len(H) = Len(H') + (wx+wy)
Len(T) = Len(T') + (wx+wy)

Dynamic Programming
Break problems into simpler subproblems, solve each distinct one once and store the results for use if it comes up again.
Different from divide and conquer since we only solve each subproblem in D&C once

Top-Down starts by calling the solution state we want, then recurse downwards (does not neccessarily call all possible substates)
Bottom-Up starts with base case and goes up until solution state (sometimes easier to code)

Weighted Interval Scheduling
Find a set S of mutually compatible jobs with highest total Sum_(j in S) wj (last week we had all wj = 1 where greedy was optimal)
We sort all jobs by finish time: f1 <= f2 <= ... <= fn
p[j] contains the largest index i < j where job i is compatible with job j
- 1. job n is in OPT
  - Can't use incompatible jobs p[n] + 1, ... , n-1
  - must select optimal subset of jobs from 1, ... , p[n]
- 2. job n not in OPT
  - Must select optimal subset of jobs from 1, ... , n-1
OPT(j) = 0 if j = 0 else max(OPT(j-1), wj + OPT(p[j]))

This takes nlogn time, since nlogn time to sort, and Compute-OPT is called at most once per j, so O(n)

Knapsack problem
We can redefine OPT(i,w) be the max value we can pack into capacity w with items 1,...,i
The original problem is OPT(n, w)
OPT(i,w) = {
- 0                                       if i=0
- OPT(i-1, w)                             if wi > w
- max(OPT(i-1, w), vi + OPT(i-1, w-wi))   otherwise
}
Takes O(nW) time and O(nW) space
Is this polynomial? No its a pseudo polynomial, since W is not bounded
It is polynomial if W is bounded by the len of input

For when we know v's are small
OPT(i,v) = min capacity to pack a total value of at least v using items 1,...,i
Compute max(v in {1, ..., V} : OPT(i,v) <= W}
Consider item i:
If we choose i, we need cap wi + OPT(i-1, v-vi)
else we need capacity OPT(i-1, v)
Now we can get the solution in time O(nV) as well

Single Source Shortest Paths
Directed graph G=(V,E) with edge length l_vw for each edge (v,w) and a source vertex s
No shortest path if there is a cycle with net negative gain, can be infinitely negative cost
Consider a simple shortest path s -> t path P
consider u as the vertex that immediately precedes t in this path
p is the shortest, s->u is also the shortest path, and we must use 1 more edge to get to t
OPT(t, i) - shortest path from s to t using at most i edges
OPT(t, i) = {
- 0                                               if i=0 or t=s
- inf                                             if i=0 and t!=s
- min( OPT(t, i-1), min_u (OPT(u, i-1) + l_ut) )  otherwise
}
We know i can at most be n=|V| in a simple path, t is also at most n so we have O(n^2) calls of O(n) time each (min) so its O(n^3)

All Pairs Shortest Paths
Find shortest paths from all vertices s to all other vertices t
Simple is to O(n^4) by apply the above algo to each of the n
OPT(u, v, k) = len shortest simple path form u to v in which intermediate noes from 1,...,k

Chain Matrix
M1 M2 M3 ... Mn, where dimension Mi is d_i-1 and d_i
Time it takes to multiply 2 matricies depends on dimension, pxq times qxr takes pqr operations
Why DP? Optimal Substructure
Final product AB, where A prefix and B suffix
OPT(i,j) = min ops required to compute Mi ... Mj
Break it at i <= k < j
OPT(i,j) = {
- 0                                             if i=j
- min(OPT(i, k) + OPT(k+1, j) + d_i-1 d_k d_j)  else
}
OPT has 2 parameters so up to O(n^2) calculations, and a O(n) time per call O(n^3)

Edit Distance
OPT consider last symbols xm and yn
3 options
- Delete xm, OPT(x1, ..., xm-1) with yn
- Same for yn
- Or replace xm with yn
We have to delete if the other string is empty
O(nm) time and space

TSP
Directed graph G, distance d_ij is the distance from every node i to every node j
Minimum distance which needs to be traveled to every node and back to start

Distance is d_1,2 + d_2,3 ...
Consider vn the last node before visiting 1, call it c.
Want to find the optimal order of visiting node in {2, ..., n} not including {c}
Define OPT[S,c] = mim total distance starting at 1, visiting nodes in S exactly once, and ending at c in S. (doesn't count the cost of c to 1)
Main goal is to calculate min_c OPT[S, c] for S = {2,...,n}
OPT[S,c] = min_m in S\c (OPT[S\c, m] + d_m,c)
(n-1)! approx sqrt(n) (n/e)^n by Sterling Approximation
Space complexity of O(n2^n), Time O(n^2 2^n)


Network Flow
Constraints on flow:
forall e edges, 0 <= f(e) <= c(e)
forall v vertices except s and t, sum of flow into the vertex = sum of flow out of the vertex
Define value of flow f as v(f) = f_out(s) = f_in(t)

Residual Graph:
G_f has same vertices as G
For each edge e = (u,v) in G, G_f has at most 2 edges
Forward edge has capacity c(e) - f(e), this is how much we can send more flow on e
Backward edge has capacity f(e), which is the amount of flow we can reduce

Augmenting Paths
Let P be an s-t path in the residual graph, if we can find such a path, it means our current flow is non maximal
Let bottleneck(P,f) be the smallest capacity across all edges in P
So we send x units of flow along P, forward edges we increase the flow, negative means decrease flow

We also need to make sure that the in and out flow is conserved
Each node has 2 incidental edges, in both cases net flow zero

BFS O(V+E)
DFS O(V+E)
TOPOSORT: DFS then add each finishing node to front of list
Kruskal's: O(E log V) (Simpler, just pick any edge)
Prim's with Fibonacci Heaps: O(E + V log V) (better if |V| is much smaller than |E|)
Bellman Ford: no negative cycles, (v-1) possible single paths from s to all nodes, relaxes distance estimations until convergence O(VE)
Dijkstra's: Positive edges, relaxes lowest distance ones first O(V^2 + E) = O(V^2), with bin heap is O((V+E) log V) = O(E log V), with fib heap O(V log V + E)
Floyd Warshall: All pairs, no neg cycles, uses DP VxV of min distances O(n^3)
Ford Fulkerson RUNTIME: O((m+n)C)
Edmonds Karp RUNTIME: O(nm^2) uses BFS to find aug
Another one: find maximum bottleneck capacity augmenting path, RUNTIME: O(m^2 logC)

We know this terminates since the flow increases by at least one each iteration, and since there exists a max flow, we will achieve it.
Correctness can be shown using Cuts.

Cuts and Cut Capacity
(A,B) is a s-t cut if it is a partition of vertices where s in A and t in B, and A union B = V, and A intersect B = emptyset
The cut capacity cap(A,B) is the sum of capacities of edges leaving A into B

Theorem: For any flow f and any s-t cut (A, B), v(f) = f_out(A) - f_in(A)
Proof: use the flow conservation, since s in A and t in B, all the flow is conserved. So the net movement of flow from A to B is the flow value (since that is what is ouputted by s)

Theorem: For any flow f and any cet, v(f) <= cap(A,B)
Proof: v(f) = f_out(A) - f_in(A) <= f_out(A) = sum f(e) <= sum c(e) = cap(A,B)
Max flow is at most the min capacity of any cut

Let f* be the flow returned by ford fulkerson
Look at G_f* but define a cut in G
A* = nodes reachable from s in residual graph G (this doesn't include t since otherwise ford fulkerson would not have halted), call these vertices A, and the rest B
The edges leaving have no more room, the edges entering have zero flow, otherwise there is another augmenting path
So v(f*) = cap(A*, B*)

Edmonds-Karp Algorithm
Lemma 1: Length of shortest path never decreases
Lemma 2: After m augmentations, the length of shortest path must stricly increase

Level Graph
l(v) = length of the shortest s->v path
level graph L_G = (V,E) is a subgraph of G where we only retain edges (u,v) in E where l(v) = l(u) + 1

Integrality Theorem
In ford fulkerson the flow is always integers, even though only the capacities are enforced to be integers.

Bipartite, add source to one side, sink to another, edge cap 1 on all edges
Circulation: add sources to each supply and sinks to each demand, augment edges with lower bound to demand in first node, supply in second node, and decrease upper capacity by lower.

Linear Programming
Linear function f can be represented as a matrix a^T
Linear constraints are a hyperplane in R^n
a is the normal vector of the line represented by a^Tx = c (constraint)
a^T x <= c represents a half-space, the area in which the constraint is satisfied

This is always a convex polygon, so the maximum must be at a vertex
Choose a direction, moving one way must be at least non decreasing
reach a point that is tight for at least one constraint, repeat until vertex
Could potentially have 2^n vertices to check

Standard: Maximize, <=

Does LP always have an optimal solution
No, it can fail in 2 cases.
1. Infeasible, no polytope
2. Unbounded, infinite polytope

Simplex Algo
v is any vertex in polytope, while there is a neighbor of v with larger value, go to that one
Worst case, goes through all vertices and is 2^n
We will work with the slack form of LP. Convient for implementing simplex ops
Slack form
Maximize c^T x  ->  z = c^t x
s.t. Ax <= b    ->  s = b - Ax
x >= 0          ->  s,x >= 0

Pick any entering variable from the objective function
We can try to increase z by adding to the one with largest coefficient.
If any entering variable has no constraints, then LP is unbounded and z = infty

Strong Duality Theorem:

Shortest Path via LP
Maximize d_t, subject to
d_v <= d_u + w(u,v) for each edge in E
d_s = 0

Multicommodity Flow
Graph with edge capacities and k commodities (si, ti, di) where si is the source of commodity i, ti is the sink and di is the demand
Where we restrict edges to capacity, and the flow of each commodity in is equal to the flow out. Something about demand and all flows are nonnegative
The only known polynomial time algorithm is LP

If we restric LP to integer values, we will later prove that it is NP complete


P = NP WHEN NOT = POLYNOMIAL
P solve in P
NP verify YES in P
co-NP verify NO in P
A <=_p B means A is hard (3SAT) so therefore B is hard too

NP COMPLETE
3SAT - Cook Levin Theorem
Independent Set - 3SAT, each clause triangle and connect literals with all negations
Subset Sum - 3SAT, for each variable have 0..1..0..the clauses it satisfies, only need each clause satified once so add dummies of 1 to max satification number.
3 Coloring - 3SAT, Triangle TFB, connect literal to negation to B in triangle, for each clause use gadget
ILP - Simplify to IP Feasibility - 3SAT, constrain each clause to x1 + x2 + x3 >= 1, represent negations as (1-xi)
Vertex Cover - Independent Set negation, S vertex cover iff V/S is independent set
Set Cover - Vertex Cover, U = E, S contains set S_v for all edges incident to v
SAT - 3SAT, 1 literal, add fakes z or not z to all, 2 literals, (x1 or x2) = (x1 or x2 or z) and (x1 or x2 or not z), 4+ literals, (x1 or x2 or z1) and (x3 or not z1 or z2) ... and (x_k-1 or x_k or not z_k-3)




APPROXIMATIONS

FPTAS: Poly(n, 1/ep)
PTAS: Poly(n)
Arbitrarily close to 1 approximations, very good

Makespan
m machines, n jobs, job j requires time t_j
S[i] = set of jobs assigned to machine i in a solution
Load on machine = L_i = sum_j in S_i t_j
Minimize max L_i

Reduce 2 machine case to Partition problem which is reducable to SUBSETSUM
Partition problem: S contains n integers, can we partition S into 2 sets of equal sum?

In Makespan, we can consider ordering the n jobs in some nice sorted order, where we assign each job j to a machine with the smallest load. O(n log m) time

2-approx: Suppose load=L_i, before job j assigned to i, it had smallest load, so L_i - t_j* <= L_k for all k, so L_i - t_j* <= 1/m sum_j t_j (avg of total work, by pigeonhole someone has to do it), so L_i <= t_j* + 1/m sum_j t_j <= L* + L* = 2L*

3/2-approx: Longest Processing Time first, if bottleneck is 1 job then optimal, If more than m jobs, L* >= 2t_{m+1} (2 have to go on same machine). Consider bottle neck machine i and last job on it j*, if j* is only job then optimal. If at least 2 jobs j* must be t_j* <= t_{m+1} so L_i = L_i - t_j + t_j <= L* + L*/2 = 3/2 L*

Tighter approximation is 4/3-approximation

Unweighted Vertex Cover
Greedy: S = empty, E' = E
While E' not empty
let uv be an arbitrary edge in E'
M = M union {(u,v)}, a matching
S = S union {u,v} (we take both, when the vertex cover is actually one of them)
Delete all edges in E incident to either u or v
2-approx: if |S| is any vertex cover, and M is a Matching, then |S| > |M|. So |S*| >= |M| = 1/2 |S|, i.e. |S| <= 2|S*|

Weighted Vertex Cover
ILP Formulation, for each vertex v, create binary variable x_v = {0,1} indicating whether v is chosen in the vertex cover
Compute min weight vertex cover is equivalent to
min sum_v w_v * x_v
Where
x_u + x_v >= 1 for all uv in E
x_v in {0,1} for all v in V

LP relaxation
Solve LP, round with 0.5. Rounded <= 2 LP <= 2 ILP

k Center Problem
Set of n sites s1, .., sn and an integer k
Return set C of k centers s.t. the maximum distance of any site from its nearest center is minimized
Min r(C) = max_{i in {1,...,n}} d(s_i, C) where d(s_i,C) = min_{c in C} d(s_i, c)
Sites are points in some metric space with distance d such that
d(x,x) = 0
d(x,y) = d(y,x)
d(x,z) <= d(x,y) + d(x,z) for all x,y,z

Place on top of site, then place next one at the site furthest away from its center
run this k+1 steps instead of k steps and obtain C_{k+1}, where all k+1 centers are sites

If C* is the optimal set of k centers, then r(C_k) <= 2 r(C*)
draw a ball of radius r(C*) from each center in C*
At least 2 sites in C_{k+1} belong in the same ball
so d(s_i, c*), d(s_j, c*) <= r(C*)

r(C_k) <= d(s_i, s_j) <= d(s_i, c*) + d(s_j, c*) <= 2r(C*)

Hardness: Show if there exists p-approx to k-center for some p < 2, then we can solve a NP complete algo in polytime



Question 2: TSP Approximation
Given set of cities C={c1,c2,..,cn}, function distance between cities
Find tour of the cities that minimizes distance travelled
Given graph G, if we can approximate the general TSP with no restriction on the distance, then P=NP, since we have an algorithm for hamiltonian cycle
Assume distance is 1 if edge in E, otherwise a very large number
Assume triangle inequality
Assume we find a minimum spanning tree in this graph. This has a cost equal to twice that of the minimum spanning tree
We can skip over edges to the next point in which we have not visited, by the triangle inequality, we know that the new path costs less than the original.

|Z| = 2T (cost of MST), |Z'| < |Z| and
|T| <= |Z'| < OPT
OPT <= |Z'| <= 2|T| < 2 OPT

Independent SET, nothing in a maximal set I shares an edge to any other element in I
Assume that the maximum degree of any node in G is d
Greedily choose vertex v with the smallest degree.
Remove v, and neighborhood of v from V, add v to I
OPT <= n
I >= n / (d+1), since need to run this algorithm for d+1 steps before running out of verticies,
so I >= M/(d+1)
so d+1 approximation

Sort sets by high values is m-approx
Sort sets by values / num items is m-approx
Sort sets by values / sqrt(num items) is sqrt(m)-approx

W = solution returned by greedy
OPT_i represents the sets in the future in OPT that are blocked by set i
OPT subset of union of all OPT_i for i in W
We just need to show for all i in W:
sqrt(m) * v_i >= sum_{j in OPT_i} v_j
Value of greedy choice is within 1/sqrt m of the OPT solution it blocks
for j in OPT_i, v_j <= v_i * sqrt(|s_j| / |s_i|)
Sum over all j in OPT_i
sum_{j in OPT_i} v_j <= v_i / sqrt(|s_i|) * sum_{j in OPT_i} sqrt(|s_j|)
Cauchy Schwarz: sum_i x_i y_i <= sqrt(sum_i x_i^2) sqrt(sum_i y_i^2)
sum_{j in OPT_i} 1 * sqrt(|s_j|) <= sqrt(|OPT_i|) sqrt(sum_{j in OPT_i} |S_j|) <= sqrt(|S_i|) sqrt(m)
Since every element in S_i can block at most 1 set in OPT, so OPT_i <= S_i
Every S_j in OPT_i is disjoint as it belongs to OPT, so sum is at most m


Local Search
Provably returns an optimal solution, an example of this is network flow.
Starting with zero flow is a local search init. We could also get stuck in local maxima, then we would want to find a bound on how bad the local maxima could be

Max Cut, find a partition that maximizes the number of edges going across the cut
NP-hard problem
Local search algo is to check if moving any vertex u to the other side increases the opjective value
At the end, every vertex has at least as many edges going across the cut as within the cut, so at least half the edges are going across the cut. So worst case 2-approx

Exact Max-k-SAT
Each clause has weight, want a truth assignment that maximizes weights
N_d(T) = set of all truth assignments that can be reached by changing at most d variables in T
Local search with d=1 gives a 2/3 - approximation to Exact Max-2-SAT

Proof: let T be local opt, let
S_0 = set of clauses not satisfied in T
S_1 = set of clauses in which exactly 1 literal is true under T
S_2 = set of clauses in which bot literals are true under T
Goal: W(S_1) + W(S_2) >= 2/3 * (W(S_0) + W(S_1) + W(S_2))
Same as
W(S_0) <= 1/3 (W(S_0) + W(S_1) + W(S_2))

A_j = set of clauses in S_0 involving j
B_j = set of clauses in S_1 involving j s.t. the literal of j is true under T
C_j = set of clauses in S_2 involving j

2W(S_0) = sum_j W(A_j)
W(S_1) = sum_j W(B_j)
W(A_j) <= W(B_j) for any j (otherwise flipping bit increases total weight)
2W(S_0) <= W(S_1)
3W(S_0) <= W(S_0) + W(S_1) <= W(S_0) + W(S_1) + W(S_2)

Exact max-k-sat
If we could guarantee W(S_0) <= W(S_2), then we could add S0 and S2 to each side
4 W(S0) <= W(S0) + W(S1) + W(S2), which is 3/4 approx
If we do just one more assignment (tao' = complement of tao) in the neighborhood of it
Same works for higher values of k, gives 2^k - 1 / 2^k approx for exact max k SAT
