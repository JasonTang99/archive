---
course: "CSC263"
title: "CSC263 - Notes"
tags: [undergrad, notes]
---

Abstract Data type

Priority Queue
- Set S of elements with "keys" ("priorities") that can be compared
Insert(S,x): insert x into S
Max(S): returns an element of the highest priority in S
Extract_Max(S): returns Max(S) and removes it from S

OS can use Priority Queue to maintain set S of jobs and schedule the according to their priorities
- New jobs invokes Insert(S,x)
- Processor becomes available to execute job, invoke Extract_Max(S)

Implementing a priority queue
- Unordered Linked List
- Insert it in front, Theta(1)
- Extract Max, Theta(n)
- Ordered Linked List
- Insert may take Theta(n)
- Extract Max, Theta(1)

Goal is to find a data structure that does each operation in Theta(log n)

Max Heaps
Elements of Max heap are contained within a complete binary tree
Which is a binary tree, every level L except maybe the last level has 2^L nodes
If the bottom level is not full, then all the nodes are on the left

Height of a tree, number of edges in the longest path from root to any leaf
Height of a CBT with n nodes is floor(log_2 n)

Heap of S is not unique

Array Representation of a Heap
Stored from top to bottom, left to right
So position 1 contains top layer, position 2-3 contains 2nd layer and so on
Also contains a heapsize

To get the child of a parent, multiply index by 2 to get left child, multiply index by 2 and add 1 to get right child
To get the parent of a child, divide index by 2 and floor to get parent

Heap Operations
High level idea for operations:
- Maintain the CBT shape
- Maintain the Max-Heap property
Insert(A,x)
- Increment Heapsize
- Insert x into the last array slot
- Compare to the parent and swap if x is higher priority
- Continue until not higher priority than parent or x is at the first index
Worst case runtime of this is Theta log(n)
Extract_Max(A)
- Decrement Heapsize
- Remove the element in the first index
- Plug the hole with the element in the last index
- Compare to both children and swap with the higher priority child
- If neither are larger than the parent, then exit
- Also exit if the index is greater than heapsize/2
Worst case runtime of this is Theta log(n)

User: student
Pass: csc263-W19
Midterm: Thursday Feb 28 8-9:30pm

Worst Case Complexity of Algorithm A
T(n) = Max # of steps algorithm A takes on inputs of size n
t(x) = # of steps taken by A on input x
T(n) = max{t(x) | inputs x of size n}

max(s) <= c <=> forall e in S, e <= c
max(s) >= c <=> exists e in S, e >= c

----- Jan 14 -----

binomial tree of degree k
k=0 is a single node

Binomial tree is a node made up of children that are B_0 to B_k-1
The number of nodes at each depth are kCdepth

B_k tree has height k
B_k tree has 2^k nodes

Binomial Forest of size n, denoted F_n
Sequence of B_k trees with decreasing size k
Basically the binary version of n denoting the trees we need

F_n has n nodes
n=<b_t, b_t-1, ... , b_0>_2
where t is floor(log_2(n))
Trees where the bits are 1

Let a(n) be the number of 1s in the binary representation of n
we have a(n) total binomial trees

The forest has n-a(n) edges

Min Binomial Heap of n elements is a Binomial Forest F_n such that
- Each node of F_n stores 1 element
- Each B_k tree of the forest F_n is Min-Heap ordered

Place each element into each B_k in increasing k order
Compare the 2 elements and place them in right order, place these pairs with other pairs comparing the top values, repeat

Thus building a binomial heap of n elements can be built in O(n) key comparisions, one per edge

Pointers in the Forest
- Every non top node has a parent pointer
- Every parent has a pointer to the LEFTmost child
- Every child has a pointer to its RIGHT sibling (node with the same parent)
- Every top node has a sibling pointer to the higher tree
- Also theres a HEAD node that points to the smallest tree

Every node has
- Parent pointer (unless its top)
- Key for comparision
- Degree = num of children
- Left Child pointer (unless no children)
- Right sibling pointer

Union Function(T,Q)
- Combining 2 min heap B_k trees into a B_k+1 tree only takes 1 key comparision
Suppose T has 3 nodes, and Q has 7 nodes
So T has B_0, B_1, Q has B_0, B_1, B_2
Combine the B_0's into a B_1, combine the B_1's into a B_2, Then we can combine this B_2 with the original B_2, so B_3.


----- Jan 21 -----
Balanced Search Trees
Height: # of edges in the longest path from v to leaf
Height of tree of 1 node is 0
Height of an empty tree is -1

Balance Factor of a node v = height of right subtree - height of left subtree
Would like the balance factor to be 0 everywhere

AVL Trees
a BST where every node v has a Balance Factor is between -1 and 1, inclusive
BF of +1 is called "right heavy", -1 is "left-heavy"
BF of all leafs are 0, since both left and right subtrees are -1 so its balanced
These trees have a height of logn
Can do inserts and deletes while maintaining the tree balance in logn time

Search is just search (logn)
Insert:
insert x as a leaf
The line upwards to the root have their balance factors affected by this insertion
So we trace back and make sure the balance factors are still within -1 to 1
break when the node height doesn't change
Rotate it if its out of balance

If the rotation child direction is the opposite direction of the parent, then rotate that child first
Then rotate the parent


----- Jan 23 -----
Time complexity of Rotation:
3 changes to pointers ( 6 total )
T2 must switch parents, pivot nodes swap parent, and new parent creates pointers with its parent
So constant time

Special case is h = -1 (as in all the subtrees are empty)
Hardcode it into [A,x,B] where A is the parent of B in the original tree


----- Jan 30 -----
Set S of elements with keys k from univer U = {0,1,2,3,....,u}
Operations are Insert, Delete, Search
|U| is "small"
store S in a direct access table T[0,1,2,...u]
store Element X with Key k in slot T[k]

U={0,1,2,...,9} S={2,5,9}
T is a direct access table with every possible key
Insert is take the element and place it in the key slot
Delete is take the element and delete it

If the universe is a bit larger
Assume k is made of 64 bits, 2^64 possible keys

Hash Table
n is |S|
m is size of T[0,1,...,m-1]
Hash Function takes any key in Universe and maps it into an index of the table, U->{0,1,2,...,m-1}
m << |U|
Store element with key k hash it into h(k) and place it into T[h(k)]
What happens in a collision?
Have all of the indicies a double linked list, just shove it in there, insert it in the front for constant time
Delete(x), given a pointer to an element is constant time, just remove it from the double linked list
Search(k), hash k and then go search in index h(k), iterate over the list until we find it.
In the worst case we have to iterate over the entire list, and in the worst case all n elements are in that one hash index.
Then there is a worst time cost of n

But under some assumptions, the expected cost of search is constant time
SUHA(Simple Uniform Hashing Assumption) Any key k is equally likely to hash into any of the slots (independently of other keys)

Enter n keys into the table, expected length of T[n_i] is n/m
uwu
Anyways
Under SUHA, expected cost of search(k) is n/m, also known as the load factor of the table, aka alpha

In practice, keep the size of the table within a constant factor of the items you will enter



----- Feb 4 -----
Bloom Filter
Space efficient Probabilistic Dictionary
Maintains the fingerprints of the elements of a set S
BF_Search(x):
- "No" if its not in S
- "Probably Yes" if x is probably in S (might just be another element with the same fingerprint)
- False positive if it says "Probably Yes and it isnt"
Example
- Malicious URLs
- Contains 10 Million URLs, will take ~500mb to store this
- Use bloom filter to store into user side
- Check if BF_Search is in S
- BF is size 10mb with false positive rate of 2%

Is initially an array of m bits, all 0's initially
Comes with t independent hash functions, h1, h2, h3
Each h_i takes each input into an index
Each h_i satisfies SUHA, i.e. every element is equally likely to go into any slot

Hash every input x with each h_i, then the fingerprint of x is in the table as 1's in the slots
If there is any intersect with other fingerprints in future inputs, keep the slots as 1

BF_Search, hash the search x, and check if the fingerprint of it is there, i.e. the slots are all 0

Probability of False Positives
- Insert x_1, x_2, ... , x_n into a BF of size m with t independent hash functions
- Do BF_Search of x not in x_1, x_2, ... , x_n

- First compute probability index i of BF is still zero after n insertions
- (1-1/m)^nt
- We know 1-y = e^-y for small y
- e^-nt/m

- Probability that index i is 1 is
- 1 - e^-nt/m

- Probability that all fingerprint indices of search x are 1's is
- (1 - e^-nt/m) ^t

- But these hashes are not independent for some convoluted reason, if you see a lot of 1's first then the likelyhood of the last ones being 1 is high
- But you can pretend that they are close enough due to martingale and super martingale

- Fix the ratio m/n
- The t that minimizes the false positive can be found by taking the derivative with respect to t
- Optimal t = ln(2) m/n

- False Positive probability with optimal t
- 0.62 ^ m/n

- uwu desuuu



