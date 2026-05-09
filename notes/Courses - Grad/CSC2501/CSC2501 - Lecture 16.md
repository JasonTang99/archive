---
course: "CSC2501"
title: "CSC2501 - Lecture 16"
tags: [grad, lecture]
---

November 2

Want to generate trees in a context-free way
Calculate probability for a tree, or even better, the most probable tree for a fixed sentence

1. Top down: attach s at the top to words at the bottom
2. Consider that trees end in preterminals (noun, verb, det, etc.) but theres another system which generate words at the end.
- a part of speech tagger.
3. Thing of tags as vertical strips of trees sitting above one word
- glue together individual trees at the end
- aka SuperTagging

POS tagging
Given words w_i, label syntactic category C_i
Can't do it greedy since they are dependent on each other, need to be context based
Also difficult due to POS ambiguity in english
Maximize conditional probability (bayes), approximate it with empirical counts via labeled data
Practical way: look individual words for frequency of POS
- Called a unigram MLE model
- relies on naive bayes, i.e. doesn't care about context
- yields 90% accuracy (word-token level)
- Sentence-level accuracy is 0.9^{avg len of sentence}
Special case: unseen word POS pair
- gives 0 probability which obliterates all other probablities when multiplied together
- also could have Neologism: new word
Smooth it by adding small epsilon to numerator and associated N * eps in the denominator
- add1 smoothing works well when N is large
- some interesting cryptographic smoothing techniques

Apply bayes rule to the conditional P(C | W) = P(C) P(W | C) / P(W)
Simplify to maximize only numerator
Approximate P(C) by thinking in N-gram model
- dependent on the previous N-1 C_i's
- Use special C_0 (START) and C_end (END) padding to handle edge cases
Approximate P(W | C) using naive bayes:
- lexical generation probabilities (somewhat more independent of context)
- naive bayes within bayes rule so its not quite as naive as the Unigram model

Still have the issue of finding argmax over C_i (expoential)
Don't actually need to enumerate all of them since we assume independence
Use a hidden markov model, only get the emission probabilities, where a certain word can be produced by several states
Try to find the most likely path through the HMM based on the emissions

Count lexical generation probabilities P(w_i | c_j)
Count bigram table P(c_{i+1} | c_i)
Use DP to calculate all probabilities, best way to get to some C_{i-1}
aka Viterbi Algorithm

Statistical Chart Parsing
Begin at s, apply rules and their probabilities (use MLE)
Source normalized probabilities (the history is the LHS, the next state is the RHS)
P(C -> alpha | C), normalize over all possible alpha
Independence of context, and independence of vertical historical information (everything encoded in the parent non-terminal)
Can do it bottom-up as usual? As long as source normalized probabilities
What? Start at top again? P(S) = 1

Inside Outside Algorithm
Context free grammar version of maximizing corpus probability
1. Parse unannotated corpus using MLE probability
2. Adjust parameters according to expected rules?
- Look for A->BC, i,k,j as the rule A->BC applied at i,k,j in the chart parse

