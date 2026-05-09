---
course: "CSC2501"
title: "CSC2501 - Lecture 11"
tags: [grad, lecture]
---

October 14
Word2Vec is words to vectors, but linguists care more about word senses

Encoding meaning in vector diffs
Ratios of co-occurence probabilities
I.e. compare how much "ice" vs "steam" co-occur with a seperate third word such as solid, gas, water, random
Ratio them, if they are different, get the right answers, if the third word is unrelated, then ratio of 1

GloVe utilizes a log of these ratios, and then forces an activation function
Works much better than word2vec. Competitive with sets that use word senses instead
Better isolates meaning of semantics instead of just position and classification through syntax

Compositionality
Can we detect similarity between sentences as a whole? Or other things such as entities, descriptive terms, facts, stories, etc.
Combine the semantics of the parts to create the whole
Parsers help compose meaning? So let's map the parses to vectors

Take the word vectors of parse tree things
Apply RNN to combine into intermediate nodes. Also output other number? Use it for error backprop
This number is task dependent, for example semtiment analysis, which we can actually label
But this has to use the same RNN for combining potentially unrelated words in the tree

Syntactically-Untied RNN
Use the symbolic CFG as backbone for syntactic structure
Each relation has its own RNN weight parameters

Matrix-vector RNNs
each word is modified by a matrix first, then combined and a non-linearity applied

Recursive Neural Tensor Network
Tensor is a 3D matrix, so each slice (a word) can interact with each other multiplicatively
Still want a standard weight matrix to multiply so we can model both multiplicative and additive interactions

Tree LSTM
LSTM good since we can remember more stuff
Tree version is just how much we want to remember the children of the intermediate nodes

Natural Language Inference
Recognizing Textual Entailment challenge: Does one piece of text imply the next?
4 choices: x => y, y => x, x <=> y, no implication
Baseline of 25%

