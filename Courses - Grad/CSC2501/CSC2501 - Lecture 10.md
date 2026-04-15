---
course: "CSC2501"
title: "CSC2501 - Lecture 10"
tags: [grad, lecture]
---

October 12

Neural Approaches
Word embeddings to Co-Attention layer
Does better than Lesk
Can also add in hierarchical model
Very VERY slightly improved accuracy. Does require much less domain knowledge in linguistics

Yarowsky: Unsupervised decision-list learning
DL is a ordered list of strong, specific clues to senses of homonym
E.g. disambiguate "Bass". Target can be "fish" within k neighborhood, or "piano" within k words, each with a log likelihood attached to it
Learns these rules itself
THen applies it to large unannotated corpora. Makes some assumptions, one sense per discourse, one sense per collocation
Then we have a automatically labeled corpora, for the homonyms that were able to be labeled in the corpora
Some kind of a bootstrapping method?
Can then get more rules from certain rule applications, which can bootstrap itself
Stop when convergence is done (starts overfitting on val data)

Cons: needs to be trained on each word at once, also only homonyms, no fine grained senses (people tried with polysemy but fails)


Vector Based Semantics
One hot encoding is a naive but inefficient choice (also orthogonal so no cosine similarity)
Lemmatization helps a bit
Judge a word by the company it keeps.
Distributed distributions also capture syntactic and semantic patterns

LSA vs word2vec
Factorize word context matrix (singular value decomposition, aka latent semantic indexing)
A has rows per word with a k window
Decomposes into U, Sigma, V.
Sigma is diagonal but nxm so padded diagonal
Can reorder Sigma by magnitude and wlog U and V
PCA: pick the most important x number of encoders
U and V are orthonormal basis
Remultiply once lower importance is filtered to get the word embedding

Word2Vec
Uses neural nets instead.
CBOW: Given the context bag of words, predict center word
Skip gram: Predict context words based on the center words
Inputs are still one hot, and the 2 methods are basically different
Push them through one hidden layer (no non-linearity)
The hidden layer representations rows map to a single one hot encoded word.
So these layers represent the word embeddings

Word2Vec is also sexist and racist :)
The a->b : c->? equation also requires d is different



