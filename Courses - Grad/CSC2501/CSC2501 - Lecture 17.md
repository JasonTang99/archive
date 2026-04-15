---
course: "CSC2501"
title: "CSC2501 - Lecture 17"
tags: [grad, lecture]
---

November 4

Inside Outside Algo (EM algo)
Parameter reestimation
Improves upon MLE parameters
Might overfit so use held out validation data

How to count number of times a rule is used in a parsing chart?
Check how many times used in certain positions cross set of i,k,j

For every big ass tree, we can pick some inside subtree with root N
Only want to use counts that got us to a sentence parse (other parses resulting in random stuff doesn't count)
Break it down into a DP style recursive algorithm
Do it within the context of creating a spanning sentence parse tree from 1 to n

Each parse gives us the probability of 1 tree parse, not the sum
Can't really use data likelihood, since we are computing tree probability, not string probability

Cross Label
when the boundaries overlap its quite bad, and when the boundary spans are wrong, then its okay but still a little bad
Lower is better

Improvements
rn probabilities are based on POS classes and structure
But using actual words could be quite useful
Heads/Central words of phrases are useful
Refine grammar to condition on the heads. Push words into the constituents (NP-with-head-"abacus")
Needs finer grained probabilities now that we condition on specific words
throw in the head of the parent as well? We know it since its a top down model

Collins Model 1
Walk n to the left of the head and m to the right, generates constituents (w/ head words)
Calculate probabilities of L_i and R_i conditioned on heads (independence assumption)
Can also add in distance measure to track

Model 2
Random variables for verb subcategorization, and argument/adjunct distinction (whether args are optional?)

Model 3
Identifies traces too, GAPs (similar performance to 2)

Incorporates lexical information and other things we learned in class
Weakness: supervised training, overfit on genre and type of text



