---
course: "CSC263"
title: "CSC263 - Notes (Additional)"
tags: [undergrad, notes]
---

## 263

Gay Dynamic Tables

T: Table

Operations: Insert Delete

Load Factor $\alpha\left( t \right) =$ \#of elements in T/ size of T

Insert into a full table

Allocate a larger table

Double the size

Copy over the elements to new table

Insert element into new table

Takes constant time

Analysis

Total cost of a seq of n inserts starting from empty table of size 1

N = 25

> first one is constant
>
> cost is 1 + size of table

So total cost is 25 inserts + costs of copying over to a larger table

$$T\left( n \right) = n + \sum_{i = 0}^{\lfloor log_{2}n\rfloor}2^{i}$$

$$T\left( n \right) = n + \frac{2^{\left\lfloor \text{lo}g_{2}n \right\rfloor} - 1}{2 - 1}$$

$$T\left( n \right) \leq 3n$$

Accounting Technique

$\lbrack a\ \ b\ \ c\ \ d\ \ e\ \ f\ \ g\ \ h\rbrack$

Insert e should be charged:

1 for cost of insert

1 for cost to move e eventually

1 for credit to move a (from the first half of the array)

Table expansion and contraction

$\alpha(t)$ becomes small

Allocate a smaller table

Copy all elements to smaller table

We want

$\alpha\left( t \right) \geq constant\ c$, so we minimize waste of memory

Amortized cost of each operation is $\Theta(1)$

When loading factor is ¼ we half the size of the table, that way we have breathing space

Charge 2, 1 for actual delete and 1 as credit for the contraction

Graphs

$G = \left( V,E \right)$

Vertices and Edges

Directed or undirected

> Can represent it with a hash table esque thing, have each index point to each of its respective neighbors
>
> This is $O(n + m)$ space, where $n$ and $m$ are $|V|$ and $\left| E \right|$
>
> AKA Adjacency List
>
> Adjacency Matrix is a similar thing but it's a matrix of size $\text{nxn}$ with a 1 if there is an edge
>
> Undirected graphs are reflective about the diagonal of zeros, directed graphs are non reflective

BFS Breadth First Search (Lets get this breadth)

$G = \left( V,E \right)$ take some $S \in V$, want to do $\text{BFS}\left( G,S \right)$

Explore $S$ and then explore nodes

Explore nodes in order of discovery, first discovered first explored

Color of the nodes:

> white = not yet discovered

gray = discovered but not explored

black = discovered and explored

S discovers a bunch of shit until it finds v, we call this $S \rightarrow u_{1} \rightarrow u_{2} \rightarrow u_{3} \rightarrow \ldots \rightarrow u \rightarrow v$

We count the length of these edges, in which $d\left( S \right) = 0,d\left( u \right) = d\left( v \right) - 1$

> We explore breadth first, so we keep exploring $S$'s nodes until there are none left, then onto the next first discovered nodes
>
> Color(S): $d\left( s \right) < - \ 0\ $

$$\forall v \in V - \left\{ s \right\},\ white \rightarrow colour\left\lbrack v \right\rbrack,\ \infty \rightarrow d\left( v \right),\ P\left( v \right) = null$$

While Q is not empty, $\text{deq}\left( Q \right) \rightarrow u$, explore $u$ and make check for any white boys

For every $\left( u,v \right) \in E$, if color of v is white, gray it, $d\left( v \right) = d\left( u \right) + 1$, $P\left( v \right) = u$, enqueue(Q,v)

After all that is done, blackface node u

Just look at the slides

Proof for BFS algorithm complexity

A shortest path from s to v $\delta\left( s,v \right)$

Length of Discovery Path $d\left\lbrack v \right\rbrack = d\left\lbrack u \right\rbrack + 1$

So $d\left\lbrack v \right\rbrack \geq \delta\left( s,v \right)$

After BFS(S), $\forall v \in V,\ d\left\lbrack v \right\rbrack \geq \delta\left( s,v \right)$

Want to show, after BFS(S) $\forall v \in V,\ d\left\lbrack v \right\rbrack = \delta\left( s,v \right)$

First lets show another lemma

Lemma: If u enters queue before v enters queue, then $d\left\lbrack u \right\rbrack \leq d\left\lbrack v \right\rbrack$

Suppose the lemma is false, for contradiction.

> Let v be the first node that enters queue that violates the lemma, such that $d\left\lbrack u \right\rbrack > d\left\lbrack v \right\rbrack$ for some u that entered queue before v
>
> $v \neq S$ since there are no u that entered before, as S is the first thing in the queue
>
> $u \neq S\ $since then $d\left\lbrack u \right\rbrack = 0$ and then $d\lbrack v\rbrack$ must be a negative distance, impossible
>
> $u$ and $v$ entered queue during the exploration of some $u'$ and $v'$, respectively. So $d\left\lbrack u \right\rbrack = d\left\lbrack u^{'} \right\rbrack + 1\ $and $d\left\lbrack v \right\rbrack = d\left\lbrack v^{'} \right\rbrack + 1$
>
> $u^{'} \neq v'$ since $d\left\lbrack v^{'} \right\rbrack + 1 < d\left\lbrack u^{'} \right\rbrack + 1$
>
> $u$ was discovered by $u'$, before $v$ was discovered by $v'$, so $u'$ explored before $v'$, so $u'$ was entered before $v'$ in the queue
>
> Since $v$ is the first node that violates, we know that $u^{'}$ and $v'$ satisfy the lemma, i.e. $d\left\lbrack u^{'} \right\rbrack \leq d\lbrack v^{'}\rbrack$.
>
> This is a direct contradiction to $d\left\lbrack v^{'} \right\rbrack + 1 < d\left\lbrack u^{'} \right\rbrack + 1$, so we are done

Back to proving the theorem

Suppose the theorem is false, i.e. $\exists x \in V,\ d\left\lbrack x \right\rbrack \neq \delta\left( s,x \right)$, clearly $x \neq S$

Pick $v$ to be the closest node to $S$ that violates the theorem.$\text{\ d}\left\lbrack v \right\rbrack \neq \delta\left( s,v \right)$

> By lemma, $d\left\lbrack v \right\rbrack > \delta(s,v)$
>
> Consider some shortest path to from $S \rightarrow v$ in the graph
>
> Look at the very last edge in that path, the edge from $u$ to $v$
>
> The path from $s$ to $u$ is also the shortest path from $s \rightarrow u$, which is $\delta\left( s,u \right)$

$$\delta\left( s,v \right) = \delta\left( s,u \right) + 1$$

> Since $u$ is closer to $S$ than $v$, we know that the theorem holds for $u$.

$$\delta\left( s,v \right) = d\left\lbrack u \right\rbrack + 1$$

$$d\left\lbrack v \right\rbrack > d\left\lbrack u \right\rbrack + 1$$

> Consider the color(v) just before u is explored
>
> Case 1: v is white, when exploring u, u discovers v and $d\left\lbrack v \right\rbrack = d\left\lbrack u \right\rbrack + 1$ and that contradicts
>
> Case 2: v is black, v enters queue before u, so $d\left\lbrack v \right\rbrack \leq d\lbrack u\rbrack$, but that contradicts
>
> Case 3: v is gray, so some node $w$ discovered $v$, so $d\left\lbrack w \right\rbrack + 1 \leq d\left\lbrack u \right\rbrack + 1$ by our lemma, and therefore $d\left\lbrack v \right\rbrack \leq d\left\lbrack u \right\rbrack + 1$, which contradicts so we are done

Tutorial Q3 and Q4 from a5

Insert has an actual cost of 0 comparisons

Diminish has an actual cost of $5n + n = 6n$ comparisons

Want to have a constant charge for both operations

Charge 6 for insert, so after n insertions we have 6n credits for the diminish, but what happens if we call diminish again? Now we have no money

Charge 12 for insert, after n inserts we have 12n credits, then after the diminish we have 6n credits, and an array of length n/2 so we can pay off any amount of diminishes afterwards

Dequeue, remove the first element, update suffic max if the first element is suffix max

Maximum, return suffix max

Enqueue, check all suffix maxes and remove them if they are less than the new element, add the new element to suffix max

Depth First Search

BFS -- FIFO Queue structure

DFS -- FILO Stack structure

DFS keeps track of:

Color: white, grey, black

$p\lbrack v\rbrack\ $= u iff u discovered v

$d\lbrack v\rbrack$ = "time" when v is discovered

$f\lbrack v\rbrack$ = "time" when v is done being explored

We just use a global counter and add 1 for each time a node is discovered

Initialization

Color of all nodes is white, $d\left\lbrack v \right\rbrack = f\left\lbrack v \right\rbrack = \infty$ and $p\left\lbrack v \right\rbrack = NIL$

Worst case time complexity of $O\left( \left| V \right| + \left| E \right| \right) = O\left( n + m \right)$

DFS Forest is when we only look at the discovery edges, we call these tree edges

Non Tree edges:

Forward Edges (u,v) where u is the ancestor of v

Back Edges where u is the descendant of v

Cross edges where u is neither a descendant nor ancestor of v

White Path Theorem

> When v becomes a descendant of u, there is a path from u to v that consists only of white nodes at the time that DFS discovers u
>
> Proof
>
> Suppose v is a descendant of u for some graph G
>
> Let $u \rightarrow u_{1} \rightarrow \ldots \rightarrow v$ be the discovery path from u to v
>
> Given by definition, at the time u is discovered, none of the path nodes have been discovered yet, so they're all white
>
> Suppose at the time u is discovered, there is a path of white nodes from u to v
>
> We will prover that all nodes in the path are descendants of u
>
> Assume false, let z be the closest node to u in the path that is not a descendant of u
>
> Let w be the node before z in that path
>
> By definition of z, w is a descendant of u

$$d\left\lbrack u \right\rbrack < d\left\lbrack z \right\rbrack$$

$$d\left\lbrack z \right\rbrack < f\left\lbrack w \right\rbrack$$

$$f\left\lbrack w \right\rbrack \leq f\left\lbrack u \right\rbrack$$

> So

$$d\left\lbrack u \right\rbrack < d\left\lbrack z \right\rbrack < f\left\lbrack u \right\rbrack$$

> And since we cant have overlap

$$d\left\lbrack u \right\rbrack < d\left\lbrack z \right\rbrack < f\lbrack z\rbrack < f\left\lbrack u \right\rbrack$$

> Which means that z is a descendant of u
>
> So assumption is false

Every directed graph with a cycle has a back edge

Suppose G has a cycle C

Let u be the first discovered node in the cycle, let v be the node before u in the cycle

> White path theorem: v is descendant of u, then (v,u) edge is explored which is our back edge