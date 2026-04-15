---
course: "CSC373"
title: "CSC373 - Notes"
tags: [undergrad, notes]
---

CSC373

Divide and Conquer
Follow the master theorem in the CLRS which involves the amount of time to solve the reduced subproblems, and the cost of the recombination step

Example: Counting Inversions
Given an array a, length n, find num pairs (i,j) where i < j and a[i] > a[j]
Naive method is n^2 time, want to use Divide and Conquer to lower it, minimum is n since we have to look at all elements at least once, no special properties about a
Given that A and B, the subproblems, are sorted, we can count the number of inversions in linear time, since if ai < bj, then ai is not inverted with any element to the left of bj, otherwise, bj is inverted with every element left of A
So basically we search and merge sort at the same time

Correctness proof by induction, length 1 A is simple since no inversions. Then we just need the inductive step which is usually built into it


Example: Closest Pair in R2
Given n points of the form (xi,yi) on the plane, find the closest pair
Naive n^2 time, try using divide and conquer to make it tighter
In 1D its simple, no need to loop through everything, the closest point to any point is one of its immediate neighbors, n time, nlogn if you need to sort them
We assume non degeneracy: no points have the same x or y coordinate

Sorting in 2D helps somewhat, but we need a bit more than just that
Lets use divide and conquer and keep them as equal as possible to keep a balanced tree
Solving the distances on both sides gives us a minimum distance on left half and another one from right half, we need to consider the distance between the points in the middle
We only consider points within the minimum of the 2 distances away from the center line, cause otherwise that distance is greater than the minimum
Now within the narrow band, we consider the 1D situation, sort these points by their y coords, we need to check each point with the next 11 points (unlike the 1 from our 1D).
Claim: if 2 points are at least 12 positions apart, then they are at least delta distance from each other
Proof: No 2 points lie in the same delta/2 square box, since any 2 points within the box would have distance smaller than delta, so 4 boxes per row. Any 2 points more than 2 boxes apart are distance > delta. So there are is a 3 rows x 4 boxes that we care about for each point, i.e. points only need to check 12-1 = 11 boxes (points) from themselves

Karatsubas Algo for multiplication faster
x = x1*10^(n/2) + x2
y = y1*10^(n/2) + y2
xy = (x1y1)*10^n + (x1y2 + x2y1)*10^(n/2) + x2y2
we can replace n/2 digit multiplications with 3
x1y2+x2y1 = (x1+x2)(y1+y2) - x1y1 - x2y2
so T(n) = 3T(n/2) + O(n) = O(n^log_2 3)

Strassen's Algorithm, adapts Karatsuba for matrix mult
Naively, we need 8 multiplications of size n/2, but we can reduce it to 7, making O(n^3) into O(n^log_2 7)

Median and Selection
Find the kth smallest element, min k=1, max k=n, median k=floor([n+1]/2)
O(n) to find min max
O(nlogn) for sorting
O(nlogk) for binary heap
We can do this in n time since selection is easier than sort
We use Randomized Quick Sort, once partitioned:
if k == j (the size of the left one), then return that element
elif k < j (its in the left one), then Quick Select the left one
else (its in the right one), then Quick Select the right one
Partition is O(n) time so T(n) = T(a) + T(n-a) + O(n), but if a is very small we have T(n) = T(n) + O(n) = O(n^2)
Picking a good pivot is necessary for this: break the n elements into groups of 5, find the medians of each group in each group (constant time), then we find the median of all these medians and use it as a pivot.
1/2 of medians smaller than pivot p, 3/5 of each these groups is smaller than p, so 3/10 elements are less than pivot, and 3/10 elements are greater than pivot (at least)
So the largest piece of T(n-3/10 n) is what we need to recursively compute.
Basically O(n) time

So why 5 groups? let m be the number of groups we pick, then our median is bigger than n/2m medians, and in each of the size m groups, it is bigger than m//2 of those. So in total, our median of medians is bigger than (n/2m)(1 + (m-1)/2) = (n/2m) (m+1)/2 = n(m+1)/4m

T(n) = T(n/m) + T(n - n(m+1)/4m)
In the case of m = 5
T(n) = T(n/5) + T(n - n(6)/20) = T(n/5) + T(n - 3n/10)
For it to be linear, we want T(n/m) to be some linear T(cn/m), and for T(n - n(m+1)/4m) to be cn - cn(m+1)/4m such that -cn(m+1)/4m outweighs cn/m, i.e. -(m+1) > 4
And m = 5 is the first value for which it works

Greedy Algorithm (Also known as Myopic)
Basically look for immediate maximal benefit and take that route

Interval Scheduling
Job j goes from sj to fj
2 jobs are compatible if they dont overlap
Find max subset of mutually compatible jobs

Sorting by finish times does work. Choose the earliest finishing on, then choose the first one that fits in with the earliest time afterwards.

Proof of the Optimality of Greedy with Earliest Finishing time
Assume contradiction that greedy is inoptimal
Let i_r+1 and j_r+1 be 2 compatible selections with the previous selections, where i_r+1 finished before j_r+1. Consider replacing the j_r+1 with i_r+1, this is still a solution that is also optimal, so the greedy solution is still optimal and our assumption is correct.
This does not say that it is the only optimal solution, it just says that it is an optimal solution

We can also prove by induction

Interval Partitioning: in this situation we have n people to do these jobs, we want to group jobs into the fewest number of partitions where all jobs in a partition are compatible
Find max compatible set using previous scheduling algorithm? This doesn't work.
Let's go through the other orders of lectures to greedy by: Only earliest start time works.
Algo:
Sort by earliest start time
d is class rooms
if lecture j is compatible with some classroom, add it
else add a new classroom, increment d and schedule lecture j in that classroom
return classrooms

store classrooms in a priority queue.
if s at least as large as min key, increment min to finishing time of s.
else add a new element to priority queue.
priority queue operations is n, sorting is nlogn

Proof of optimality
Absolute minimum # of classrooms is the max of conflicts within the sections.
We will show that our greedy only uses this many classrooms.

Interval Graphs
We can see interval scheduling/partitioning as graphs
Let sections be vretices, Any 2 vertices that overlap have an edge.
Interval scheduling essentially becomes the graph problem of maximum independent set, i.e. a set of vertices in a graph with no edges between them.
Interval partition essentially becomes a graph coloring problem, i.e. paint all vertices a color, no colors can be joined by edges.
These are both NP-complete problems
Therefore P=NP. q.e.d.

Interval Graphs are special since we cant have certain types of cycles, e.g. chordal graphs (4+ vertice cycles)

Minimizing Lateness
1 machine, we have jobs j that require time tj and are due dj
If its scheduled to start at sj, it will finish at fj = sj + tj
Lateness lj = max{0, fj - dj}
Minimize the maximum lateness L = max_j lj
Total lateness minimization is NP-Complete
We get to choose the start times

The best lateness we can get for any one job is to put it at the beginning lj = max(0, dj - tj)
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
Document written with n distinct labels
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

Proof of optimality
Induction on the number of symbols n
Base Case: n=2
0 for one, 1 for other, done
Induction Step:
Assume n-1 symbols has the optimal encoding
Consider n symbols
Lemma: if wx<wy, then lx > ly in any optimal tree. Proof: otherwise swapping x and y will strictly reduce overall length
Lemma: There is an optimal tree where 2 least frequent symbols are siblings. Proof: prove they first have same longest length. Then if they are not siblings, chop the tree and rearrange the tree to make them siblings (exercise). If there is another one with longer length than 2nd lowest, then we can swap them and then the total length must decrease and the original tree is not optimal.

Huffman Proof:
Let x and y be the 2 lowest freq
Huffman combines them into xy
Let H' and T' be trees obtained from H and T by treating xy as one symbol with freq wx+wy
Len(H') <= Len(T')
Len(H) = Len(H') + (wx+wy)
Len(T) = Len(T') + (wx+wy)

Recap: Greedy chooses the myopic action with the most immediate reward.

Dynamic Programming
Break problems into simpler subproblems, solve each distinct one once and store the results for use if it comes up again.
Saves computational time in return for space, aka memoization
Different from divide and conquer since we only solve each subproblem in D&C once, i.e. we have no cyclic relationships between problems and subproblems

Weighted Interval Scheduling
Job j starts at sj finishes at fj, with weight wj (what a surprise)
Find a set S of mutually compatible jobs with highest total Sum_(j in S) wj (last week we had all wj = 1 where greedy was optimal)
Greedy doesn't work in this situation, consider a long job with infinite weight.
None of the orderings work in this situation.
We sort all jobs by finish time: f1 <= f2 <= ... <= fn
p[j] contains the largest index i < j where job i is compatible with job j
Let OPT be an optimal solution
2 cases regarding job n:
- 1. job n is in OPT
  - Can't use incompatible jobs p[n] + 1, ... , n-1
  - must select optimal subset of jobs from 1, ... , p[n]
- 2. job n not in OPT
  - Must select optimal subset of jobs from 1, ... , n-1
OPT is the best one from these 2 cases
So in both cases, knowing the prefix of orderings is enough to solve the overall problem

OPT(j) = max value from compatible jobs in [1, ... , j]
Base Case: OPT(0) = 0
For job j:
- 1. job j in the solution: optimal value is wj + OPT(p[j])
- 2. job j not in the solution: optimal value is OPT(j-1)
So OPT(j) = max(OPT(j-1), wj + OPT(p[j]))

Bellman Equation:
OPT(j) = 0 if j = 0 else max(OPT(j-1), wj + OPT(p[j]))

Complexity
T(n) = T(n-1) + T(p(n)) + O(1) = 2T(n-1) + O(1), so it takes exponential time O(2^n)
Then we check if j is compatible with j-1, and if so, only execute the part where we select j.
Now the worst case is T(n) = T(n-1) + T(n-2)
Complexity is high from so many calls to the smaller subproblems several times. So we memoize it.
This takes nlogn time, since nlogn time to sort, and Compute-OPT is called at most once per j, so O(n)

Tutorial
m machines, S is set of jobs with start time sj and end time fj
For one machine we order by earliest finishing time
The minimum number of machines we need is the maximum number of concurrent jobs
Want to minimize the minimum empty space between jobs

For m machines we start with one machine doing the earliest finishing time, and then if there are any conflicts throw it into a new machine

Proof of correctness by Induction
G_i-1 is optimal for first J_i-1 jobs
Base case: i = 0, trivially holds
Induction step:
Case 1: Job i doesn't fit in G_i-1, so G_i = G_i-1 = OPT_i-1 = OPT_i. So since our previous one is optimal and we cannot fit job i into it, we have an optimal solution? I have no clue whats going on
Case 2: Job i does fit into G_i-1 so G_i is OPT
Case 3: Job i is in G
Case 4: Job i is scheduled on G_i and OPT puts it onto

We choose job i scheduling based on our greedy solution is to put job i on the machine that minimizes the gap between start of job i and end of job j (the lastest job at the machine

Making Change
Mod the largest coin and add the quotient to count, and continue doing the same to remainder
Doesn't work with 75 or 30 coin, e.g. 150 (100+25+25) compared to (75+75), and 60 (25+25+10) vs (30+30)

MST
False, Consider a double path between 2 nodes sharing the same minimum weight
True, suppose we have tree T' with vertices V' and E' that is MST, suppose for contradiction e not in E'. Take out some e' in E', now we have 2 seperate trees. Let e be (u,v) and e' be (u',v) where u,u' are on one tree, and v is in the other tree. We know w(e) < w(e'), so connecting the 2 trees with e is a strictly smaller weighted spanning tree, so it contradicts our assumption that T' is a MST.

CRRCRRRCR, k=1
Can be done in O(n) time, O(1) space
Keep indicies for cops and robbers, c=0, r=1.
If can be caught, catch, mark it down and go to the next cop and robber. Otherwise increase the smaller one to the next of its kind.

There is top down, bottom up, and tracking the optimal solutions for subsets of the problem.
DP works pretty well for problems with optimal substructure property, i.e. OPT solution contains OPT' solutions to subproblems

Divide and conquer only solves each subproblem once

Knapsack problem
n items: item i provides value v_i > 0, and has weight w_i > 0
Knapsack with capacity W
Assume everything is in integers

OPT(w) is the max value we can pack into a knapsack with capacity w
OPT(w) must use at least 1 item j with weight <= w and then optimally pack the rest of w-wj
Let w* - min_j wj
So greedily choose the max value item that can fit in
This might use an item more than once

We can redefine OPT(i,w) be the max value we can pack into capacity w with items 1,...,w
The original problem is OPT(n, w)

Consider item i
If wi > w, we caht choose i, so we just use OPT(i-1, w)
else,
- if we choose i, the best is vi + OPT(i-1, w-wi)
- else the best is OPT(i-1, w)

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

If we approximate weights and values up to desired precision to solve an approximate knapsack problem in poly time
Known as Fully Polynomial Time Approximation Scheme FPTAS


Single Source Shortest Paths
Directed graph G=(V,E) with edge length l_vw for each edge (v,w) and a source vertex s
If all edges are positive, we can use Dijkstra's algorithm or Prim's
Fails if negative edge lengths, DP to the rescue

No shortest path if there is a cycle with net negative gain, can be infinitely negative cost
Claim: with no negative cycles, there is always a shortest path
Consider a simple shortest path s -> t path P
consider u as the vertex that immediately precedes t in this path
p is the shortest, s->u is also the shortest path, and we must use 1 more edge to get to t
OPT(t, i) - shortest path from s to t using at most i edges
So it uses at most i-1 edges OPT(t, i-1)
else it uses i edges min_u OPT(u, i-1) + l_ui

OPT(t, i) = {
- 0                                               if i=0 or t=s
- inf                                             if i=0 and t!=s
- min( OPT(t, i-1), min_u (OPT(u, i-1) + l_ut) )  otherwise
}
We know i can at most be n=|V| in a simple path, t is also at most n so we have O(n^2) calls of O(n) time each (min) so its O(n^3)

Can we use similar DP to compute max length? No positive cycles
Even with simple paths its difficult (NP-Hard)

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
How similar are strings X and Y, we can delete or replace symbols. How many operations do we need?
OPT consider last symbols xm and yn
3 options
- Delete xm, OPT(x1, ..., xm-1) with yn
- Same for yn
- Or replace xm with yn
We have to delete if the other string is empty
O(nm) time and space

TSP
Directed graph G, distance d_ij is the distance from every node i to every node j. Complete graph
Minimum distance which needs to be traveled to every node and back to start

Start at node 1, cycle so starting point don't matter
Want to visit all other nodes
Distance is d_1,2 + d_2,3 ...
Consider vn the last node before visiting 1, call it c.
Want to find the optimal order of visiting node in {2, ..., n} not including {c}
Define OPT[S,c] = mim total distance starting at 1, visiting nodes in S exactly once, and ending at c in S. (doesn't count the cost of c to 1)
Main goal is to calculate min_c OPT[S, c] for S = {2,...,n}
OPT[S,c] = min_m in S\c (OPT[S\c, m] + d_m,c)
Space complexity of O(n2^n)

Network Flow
Directed Graph, each edge has capacity c: E -> R>=0
Source node s, target node t
Want to output the maximum flow from s to t
Assume no incoming edges to s, and no edges out of t
Edge capacity is non negative integer

Constraints on flow:
forall e edges, 0 <= f(e) <= c(e)
forall v vertices except s and t, sum of flow into the vertex = sum of flow out of the vertex
Collorary of 2nd constraint, s_out = t_in

Define value of flow f as v(f) = f_out(s) = f_in(t)
So our problem is that we want to find a maximal flow value

Greedy approach
Start with 0 flow
whenever we find a path from s-t P in G such that f(e) < c(e) for all e
Increase flow to the min capacity along the path

Reverse flow:
Send a reverse edge backwards, we subtract from the curr flow value in this case

Residual Graph:
G_f has same vertices as G
For each edge e = (u,v) in G, G_f has at most 2 edges
Forward edge has capacity c(e) - f(e), this is how much we can send more flow on e
Backward edge has capacity f(e), which is the amount of flow we can reduce
Only add edges if their capacity is nonzero

Augmenting Paths
Let P be an s-t path in the residual graph, if we can find such a path, it means our current flow is non maximal
Let bottleneck(P,f) be the smallest capacity across all edges in P
So we send x units of flow along P, forward edges we increase the flow, negative means decrease flow

We also need to make sure that the in and out flow is conserved
Each node has 2 incidental edges, in both cases net flow zero

Ford Fulkerson
Init f(e) = 0 for all e
While there is an s-t path in G_f
- f = Augment(f, P)
- update_residual(G, f)
Done

n vertices with 2m edges at most, up to c calculates so O((n+m)c), where c can be arbitrarily large
We can't have polynomial time if we choose an arbitrary path in G_f each time
Edmonds-Karp algo says to find shortest augmenting path, runs in O(nm^2) time
Another one is to find maximum bottlenexk capacity augmenting path, runs in O(m^2 logC)

We know this terminates since the flow increases by at least one each iteration, and since there exists a max flow, we will achieve it.
Correctness can be shown using Cuts.

Cuts and Cut Capacity
(A,B) is a s-t cut if it is a partition of vertices where s in A and t in B, and A union B = V, and A intersect B = emptyset
The cut capacity cap(A,b) is the sum of capacities of edges leaving A into B

Theorem: For any flow f and any s-t cut (A, B), v(f) = f_out(A) - f_in(A)
Proof: use the flow conservation, since s in A and t in B, all the flow is conserved. So the net movement of flow from A to B is the flow value (since that is what is ouputted by s)

Theorem: For any flow f and any cet, v(f) <= cap(A,B)
Proof: v(f) = f_out(A) - f_in(A) <= f_out(A) = sum f(e) <= sum c(e) = cap(A,B)
Max flow is at most the min capacity of any cut
We want to show that these are actually equal.
Want to show that the flow it generates is the capacity of some cut

Let f* be the flow returned by ford fulkerson
Look at G_f* but define a cut in G
A* = nodes reachable from s in residual graph G (this doesn't include t since otherwise ford fulkerson would not have halted), call these vertices A, and the rest B
The edges leaving have no more room, the edges entering have zero flow, otherwise there is another augmenting path
So v(f*) = cap(A*, B*)

Edmonds-Karp Algorithm
Lemma 1: Length of shortest path never decreases
Lemma 2: After m augmentations, the length of shortest path must stricly increase
Theorem: Takes O(m^2n) time

Level Graph
Direct graph G
l(v) = length of the shortest s->v path
level graph L_G = (V,E) is a subgraph of G where we only retain edges (u,v) in E where l(v) = l(u) + 1
uwu

Integrality Theorem
In ford fulkerson the flow is always integers, even though only the capacities are enforced to be integers.

Linear Programming
Finding optimal solutions to problems with linear constraints

Brewery can invest its inventory of corn, hops and malt into producing some ale and beer. We have constraints related to the capacity of corn, hops and malt that we can store
Total profit is 13A + 23B
s.t.
5A + 15B <= 480
4A + 4B <= 160
35A + 20B <= 1190

Linear function f can be represented as a matrix a^T
Linear constraints are a hyperplane in R^n
a is the normal vector of the line represented by a^Tx = c (constraint)
a^T x <= c represents a half-space, the area in which the constraint is satisfied

Linear programming tries to max/min a linear func subject to linear constraints
Assume linear constraints are nonnegative
The intersection of these half spaces is know as a polytope
Want to find the maximal point in the polytope

This is always a convex polygon, so the maximum must be at a vertex
All points on a line connecting 2 points in the set are in the set.
due to the linearity of the transformation and since lambda and 1-lambda are inbetween 0 and 1
So we can move towards the boundary in a direction where the objective value does not decrease.
Choose a direction, moving one way must be at least non decreasing
reach a point that is tight for at least one constraint, repeat until vertex
Could potentially have 2^n vertices to check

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

We can try to increase z by adding to the one with largest coefficient.


input is c, a1, a2, ..., am in R^n, b in R^m
n variables and m constraints
Maximize c^T x such that
a_1^T x <= b1
a_2^T x <= b2
...
a_m^T x <= bm

Simplifies to Ax <= b

If any entering variable has no constraints, then LP is unbounded and z = infty

Strong Duality Theorem:
For any primal optimal x* and dual optimal something something

Shortest Path via LP
Maximize d_t, subject to
d_v <= d_u + w(u,v) for each edge in E
d_s = 0

Multicommodity Flow
Graph with edge capacities and k commodities (si, ti, di) where si is the source of commodity i, ti is the sink and di is the demand
Where we restrict edges to capacity, and the flow of each commodity in is equal to the flow out. Something about demand and all flows are nonnegative
The only known polynomial time algorithm is LP

If we restric LP to integer values, we will later prove that it is NP complete

Complexity
Polynomial, not polynomial. That's it.

Computability
Church-Turing Hypothesis: Everything that is computable can be computed by a Turing Machine (Something that can be unambigiously represented as code).
Halting Problem: Something a machine cannot solve. Will my program halt? or will it go on forever?

Encoding: we can write a finite set of symbols on the tape. Length of input is length of encoding. Output is in the set of all possible permutations of these symbols

Independent Set
Claim: 3 SAT <= p Independent set, we amalgamate the problem to a well known NP Complete Hard or whatever problem like the independent set.

3 SAT is a set of clauses anded together
(x or y or z) and (~x or y or ~z) and (x or ~y or z)
So we need to check each of the clauses

For independent set of size k (k triangles), we can only choose a max of 1 vertice to connect from each triangle.

Subset Sum
Is there a subset that adds up to some constant W
Claim that its NP
We need to show there exists polynomial time algo

3SAT <= p Subset Sum
Given formula 3 SAT

Set of integers S = {w1, ..., wn}
Check elements of S' sum to W in polynomial time, so we know that it is NP complete

3 Coloring is NP
Advice is the colors of nodes, can check in polynomial time for correctness
Now reduce to a 3SAT formula
I mean do it backwards?

General Steps:
Some Polynomial sized advice to verify
Can never verify that its a no instance
Advice can be non-trivial, like in LP optimization
Take some known NP problem A and reduce it to B

Want to write B in polynomial in terms of size of A

Integer Linear Programming
Restrict input x to integer
Does it even satisfy Ax <= b?
In binary, the negation of xi is 1-xi

Vertex Cover
Cover all edges with k vertices?
Complement of independent set, so np

We can try solving NP complete problems in P time with an approximation algorithm
Decision Problems: Is there .. where... >=k
Optimization: Maximize this
If decision is hard, then optimization is hard too probably

Given an input I, our soln returns ALG(I), the optimal is OPT(I), then the approximation ratio of ALG on I is, for minimization:
COST(ALG(I)) / COST(OPT(I))
Higher ratios are worse, want the ratio to be >= 1

We say c-approximation as a worst case ratio of c, so 2-approximation (sometimes refered to as 0.5-approximation) is when we get within a factor of 2 the optimal solution

PTAS, FPTAS (Polynomial time approximation scheme and Fully same shit)
Arbitrarily close to 1 approximations, very good
FPTAS: for all epsilon > 0, there is a 1+epsilon -approximation algorithm that runs in time poly(n, 1/epsilon) on instances of size n
- PTAS: for all epsilon > 0, there is a 1+epsilon -approximation algorithm that runs in time poly(n), so it would have exponential difference on 1/epsilon

Makespan
so basically you have a span and then u make the span and then you have a make span! QED
m machines, n jobs, job j requires time t_j
Assign jobs to machines to minimize makespan
Let S[i] = set of jobs assigned to machine i in a solution
Load on machine = L_i = sum_j in S_i t_j
Minimize max L_i

Reduce 2 machine case to Partition problem which is reducable to SUBSETSUM
Partition problem: S contains n integers, can we partition S into 2 sets of equal sum?

Parition with S union {somthing - 2w}

A greedy way is to assign new job to smallest load
No way its optimal, but we hope that it is close


## Tutorial 5 - or something

E = {x1, ..., xn}
S = {h1, ..., hn} for all i such that hi subset E
Want the smallest such that forall i in [m]

I really dont know figure it out

Given graph G = (V,E), find if there is a triangle in the graph
Naive approach is n^3 so P and NP

Given G=(V,E) does there exist a k-clique, i.e. k vertices connected by pairwise edges (all possible edges to each other). Its NP hard

In Makespan, we can consider ordering the n jobs in some nice sorted order, where we assign each job j to a machine with the smallest load. O(n log m) time

Theorem, this is 2-approximation
Proof


Put heaviest job earlier, sort by processing time
If there are more than m jobs, then L* >= 2 * t_{m+1}
Cause condider the first m+1 jobs, since there are m machines, we need to fit at least 2 of them onto the same machine, and since t_m+1 is the smallest of the jobs, L is at least 2 of it

This is 3/2-approximation
Similar to previous proof
Consider bottleneck machine i and job j* that was last

Tighter approximation is 4/3-approximation

Unweighted Vertex Cover
Greedy: S = empty, E' = E
While E' not empty
let uv be an arbitrary edge in E'
M = M union {(u,v)}, a matching
S = S union {u,v} (we take both, when the vertex cover is actually one of them)
Delete all edges in E incident to either u or v

This is 2-approx, Since if |S| is any vertex cover, and M is a Matching, then |S| > |M|
wtf is a matching

ILP Formulation, for each vertex v, create binary variable x_v = {0,1} indicating whether v is chosen in the vertex cover
Compute min weight vertex cover is equivalent to
min sum_v w_v * x_v
Where
x_u + x_v >= 1 for all uv in E
x_v in {0,1} for all v in V

k Center Problem
Set of n sites s1, .., sn and an integer k
Retrun set C of k centers s.t. the maximum distance of any site from its nearest center is minimized
Min r(C) = max_{i in {1,...,n}} d(s_i, C) where d(s_i,C) = min_{c in C} d(s_i, c)
Sites are points in some metric space with distance d such that
d(x,x) = 0
d(x,y) = d(y,x)
d(x,z) <= d(x,y) + d(x,z) for all x,y,z

Bad greedy
Put first center in optimal location for k=1
Place next to reduce objective value as much as possible, dont know how but assume possible
Imagine 2 clusters, first one goes into the middle, next on into the larger one, which is supposed to be one in each

Good greedy
Place on top of site, then place next one at the site furthest away from the the nearest center
Imagine we run this k+1 steps instead of k steps and obtain C_{k+1}, where all k+1 centers are sites

For all s_i, s_j in C_{k+1}, d(s_i,s_j) >= r(C_k)
Proof by construction of algorithm

If C* is the optimal set of k centers, then r(C_k) <= 2 r(C*)
draw a ball of radius r(C*) from each center in C*
At lest 2 sites in C_{k+1} belong in the same ball, must be in the same ball
so d(s_i, c^*), d(s_j, c*) <= r(C*)

Tutorial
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

Lecture
Sort sets by high values is m-approx
Sort sets by values / num items is m-approx
Sort sets by values / sqrt(num items) is sqrt(m)-approx

W = solution returned by greedy
OPT_i represents the sets in the future in OPT that are blocked by set i
OPT subset of union of all OPT_i for i in W
We just need to show for all i in W:
\sqrt(m) * v_i >= sum over j in OPT_i v_j
Value of greedy choice is within 1/sqrt m of the OPT solution it blocks
Observation: for j in OPT_i, v_j <= v_i * sqrt(|s_j| / |s_i|)

Local Search
Provably returns an optimal solution, an example of this is network flow.
Starting with zero flow is a local search init. We could also get stuck in local maxima, then we would want to find a bound on how bad the local maxima could be

Max Cut, find a partition that maximizes the number of edges going across the cut
NP-hard problem
Local search algo is to check if moving any vertex u to the other side increases the opjective value
At the end, every vertex has at least as many edges going across the cut as within the cut, so at least half the edges are going across the cut. So worst case 2-approx

Exact Max-k-SAT
Each clause has weight, we want a truth assignment that maximizes the truth assignments under T
N_d(T) = set of all truth assignments that can be achieved by changing at most d variables in T
Local search with d=1 gives a 2/3 - approximation to Exact Max-2-SAT

Proof: let T be local opt, let
S_0 = set of clauses not satisfied in T
S_1 = set of clauses in which exactly 1 literal is true under T
S_2 = set of clauses in which bot literals are true under T
Goal: W(S_1) + W(S_2) >= 2/3 * (W(S_0) + W(S_1) + W(S_2))
Same as
W(S_0) <= 1/3 (W(S_0) + W(S_1) + W(S_2))

Exact max-k-sat
If we could guarantee W(S_0) <= W(S_2), then we could add S0 and S2 to each side
4 W(S0) <= W(S0) + W(S1) + W(S2), which is 3/4 approx

Claim: If we do just one more assignment (tao' = complement of tao) in the neighborhood of it

Same technique works for higher values of k, gives 2^k - 1 / 2^k approx for exact max k SAT

7/8 for max 3 sat, getting any higher is NP-Hard

Randomized Algorithm
Input + Randomness = Output
Want it to always take small amount of time, could be okay with small in expectation

Exact Max-k-SAT
Want to satisfy maximum weight of clause satisfaction
Naive is to set variable true with 1/2 chance and false with 1/2 chance
How good is this? Probably not very lol
Given clause C_i with k literals, we have probability of clause not satisfied is (1/2)^k
So probability of satisfaction is (2^k - 1)/2^k

So our expected solution weight is
sum over i from 1 - m ( w_i * Probability C_i satisfied )
= (2^k - 1) / 2^k * \sum over w_i >= (2^k - 1) / 2^k * OPT

How do we derandomize this?
If we deterministically make the choice for x1
So we can compute E[W(t) | x_1 = T] and E[W(t) | x_1 = F] and pick the better one
Then we continue this logic for x2 onwards

So to calculate:
E[W(t) | x_1 = z_1, ..., x_i = T] or E[W(t) | x_1 = z_1, ..., x_i = F]
Some clauses evaluate to T/F already, so they cancel out
Some do not resolve but dont include x_i, so they cancel out
For the rest, we know clause C_r contains x_i, it contribute w_r to the T term and (2^l - 1) / 2^l * w_r for the F, where l is the number of clauses left

Better approximation with 1 - 1/e ~ 0.6321
LP + randomized rounding

Random Walk + 2-Sat
Start with an arbitrary assignment
While there is an unsatisfied clause x or y
Pick one literal with equal probability, and flip the variable so C is satisfied

Can this fuck with other clauses? Yes obviously, but does it matter?


If there is a satisfying assignment T^*, then the expect time to reach a satisfying assignment is at most 2n^2
Proof: fix T^*, let T_0 be the starting assignment, let T_i be that of the i-th time assignment
Consider hamming distance: number of coordinates in which T_* and T_i differ (variables), this is at most n
Want to show we will hit d_i = 0 in 2n^2 iterations or earlier

d_i+1 = d_i - 1 or + 1
Since we change one variable in each iteration

We claim: Pr[d_i+1 = d_i - 1] >= 1/2
Proof: T_i contains an unsatisfied x or y. T_* satisfies at least one of them, while T_i satisfies none
We pick literals randomly, so there is at least a 1/2 chance we pick the one that differs in the T_i and T_*. Which decreases distance.

If we don't flip an unsatisfied clause, then there is an equal or higher chance of increasing distance

Define T[i+1, i] as expected time to go from i+1 to i
T[i+1, i] <= 1/2 * 1 + 1/2 T[i+2, i] <= 1/2 + 1/2 (T[i+2, i+1] + T[i+1, i])
So T[i+1, i] <= 1 + T[i+2, i+1]
=> T[i+1, i] = O(n)
Thus
T[n, 0] <= T[n, n-1] + ... + T[1, 0] = O(n^2)

Drunken Local Search, hope to god its polynomial
Schoning extends this technique to k-SAT, no longer polynomial time but kSAT is NP hard so like nice

Randomization for Sublinear Running Time
little o o(n) is a strict upper bound, up to but not including n time
So log n, sqrt(n), n ^0.99999, n / log n
Does not get to read the entire input.
4 possibilities:
Exact or Inexact: if the algo returns exactly the optimal solution
Worst or Expected: if the algo always takes o(n) or only in expectation

Given a sorted doubly linked list, find if a certain item is in the list
Want a randomized + exact algorithm with expected running time O(sqrt(n))
Choose sqrt n random indices
Accesses each of those random indices, goes through list of x_j's
find nearest x_j on either side of x
At least one must exists (if x is more or less than all x_j)
Pick one that exists, keep going towards x until we either reach x, the other bound, or the end of the list.

If we throw sqrt n bounds on a list, they will be roughly evenly spaced, probability there is no dar in c sqrt n elements to the left is very low

We can estimate the average degree for an undirected graph in less than n time cause they are conditional given the others

