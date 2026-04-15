---
course: "CSC2501"
title: "CSC2501 - Lecture 12"
tags: [grad, lecture]
---

October 17
MacCarthy's Language Inference
Deals with full complexity of compositional semantics
Bunch of possible relations:
- Equvalence
- Forward/Backward entailment
- Negation
- Alternation (non-exhastive exclusion) (either or)
- Cover, some overlap
- Independence, None of the other 6 apply

Can combine 2 relations between AB and BC
Can use NN to output these lexical relations
Needs manual inference annotations

NN performs medianly but requires no knowledge compared to the other methods

BERT
Get brand new word embeddings (and potentially reordered) after attention layer with surrounding context
CLS tag gives some room for document level information (sentiment analysis and such)

