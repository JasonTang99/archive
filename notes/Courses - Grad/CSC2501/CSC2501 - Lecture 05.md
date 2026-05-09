---
course: "CSC2501"
title: "CSC2501 - Lecture 05"
tags: [grad, lecture]
---

Attachment Ambiguities
Use statistical heuristics to solve

Classifier Based Parsing
All we need it to do is decide whether to shift, reduce, left or right
Need a classifier from parser states (feature vectors) to parser actions, using a set of examples
Might need to run a morphological algo over inputs to add features

Log Linear models for n-way classification
Decide edges based on deterministic classifiers on different heterogenous features, things like POS, known POS relationships, how many times it occurs in training data, stems only, plurarity
Use this classification to calculate total edge weight for a parse and pick max

Nonprojectivity not exactly bad in terms of all runtime. Actually does better in First order spanning tree algo

Chu-Liu-Edmonds, the funniest algo name
Select best in edge, if a cycle is created, collapse it and restart
Discount all incoming edges to cycle by max incoming edge for each node
Need to reexpand cycles with some special rules
Finds max spanning tree in weighted directed graph


