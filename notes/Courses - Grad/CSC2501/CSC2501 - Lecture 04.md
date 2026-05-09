---
course: "CSC2501"
title: "CSC2501 - Lecture 04"
tags: [grad, lecture]
---

Dependencies Parsing
Labels are all weird, everything is a terminal node
Dependency structure is a directed graph, where the heads act as targets for tails to modify
Must be weakly connected (connected if its undirected), acyclic, single head (only one head per node), projective (i->j => i ->* k, for any k s.t. i < k < j or j < k < i, i.e. you can draw a dependency graph on paper without crossing edges, only in certain languages - non-free word order)
Connectedness is enforced by adding a special root

Semantic dependency graphs breaks all these rules

Shift Reduce for DP too
Nothing goes on the stack unless its a word
We can throw things off the stack without putting it in the queue, cause dependency edges in the stack hold onto it

Yamada
For left and right dependencies pop the child since the adult is still in the stack

