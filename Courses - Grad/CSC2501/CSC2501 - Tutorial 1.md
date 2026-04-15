---
course: "CSC2501"
title: "CSC2501 - Tutorial 1"
tags: [grad, tutorial]
---

First part of A1
Dependency parser: sentence -> dependency parse tree
- Transition Based:
- Stack of words
- Input buffer to be pushed onto stack
- List of predicted dependencies (arcs)
Can only handle projective trees

1. Shift: buffer.pop(), stack.push
2. Left-arc: looks at top 2 items, pops off left
3. Right-arc: same but pops right
Both left and right create new dependencies (so the popped element isnt lost)

Procedure: check top 2, if not arc able, then shift
Process the Root arc last

Gap Degree:
- Sentence: max gap degree of words
- Word: max gap between words in substring consisting of itself and all descendants (contiguous substrings means 0 gaps)
Note: always 0 for projective parsing

Neural Dependency Parsing
Word embeddings for entire sentence -> action (shift, left, right)


