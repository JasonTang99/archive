---
course: "CSC2501"
title: "CSC2501 - Lecture 13"
tags: [grad, lecture]
---

October 24
SICK challenge
NeuralLog
Classifies implication or entailment or contradiction
Uses a siamese network

Topdown and Bottomup doesn't really make sense abstractly

Chart Parses
Chart and Agenda Data Structures to maintain info
Agenda: List of constituents that need to be parsed
Chart does the memoization
Notated from 0 to n, so len + 1 vertices, Arcs between define the words inbetween
Active and non-active arcs
Active arcs have a dot that represents where the work has gone until

Fundamental Rule of CP
Arc extension:
A -> X.BY active arc
B -> Z. completed or B -> word
A -> XB.Y

Arcs determined by 3 things: i, j, label
So we could have a bunch of i, j arcs with different labels
Different Matrix for each non-terminal
Can multiply them together to start applying the fundamental rule

Bottom up arc-addition rule
Works in one off the diagonal to start off the bottom up rule applications
Won't be adding inactive arc clones

Agenda: list of completed arcs
Tries to avoid predictions and expansions that lead nowhere
Basically makes it more of like a BFS instead of a DFS search
Can also add ambiguities which are handled

CP: selects agenda constituents, selects new arcs, selects chart/agenda initialization
O(n^3) time
All paths parsers


CFG Extensions
More complex non-terminals
Agreement Phenomena: morphological agreements such as subject verb agreement (plurality)
Different languages could have more complexity in agreement, i.e. gender agreement

In english, usually have a base lemma word and then add morphological ending. Sometimes there is a prefix instead, like with chinese classifiers

We could put in more non-terminals, which results in exponential rule proliferation
Also loses generalization

Feature Structure
Record containing non-terminal esque info, but also have multiple feature values, i.e. number, person, gender
Issue is many different notations and no standardization

