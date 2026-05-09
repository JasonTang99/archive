---
course: "CSC2501"
title: "CSC2501 - Lecture 09"
tags: [grad, lecture]
---

Word Sense Disambiguation WSD
Most words types are not ambiguous, the others tend to have >2 senses (overall average 3 to 4)
Ambiguous words are also more likely used, sense distribution is also not uniform, most dominant word sense usually hovers around 40-60%
Difficult to standardize senses, could potentially have tokens with 2 senses at the same time
Sometimes context doesn't even help with this matter
Corpora themselves are difficult to construct. Human annotators only agree 70-95% of the time
Most likely sense is around 39-62% accurate.
Assume POS given.

Can sometimes combine common phrases into one big word. e.g. Private eye
Collocation: words appear together to form some meaning. e.g. Private School
One sense per discourse: only assume one sense per word per document. No bank on the banks. (not true for polysemy)

Context
Nowadays use n words neighborhood, can also use sentences or document.
Circumstantial context is also necessary. Things like world knowledge or historical knowledge that is assumed of humans.

Selectional Preferences
Constraints imposed by nouns or verbs in the context. crane, elapse, etc
Presuppositional negations: Things like "you cant eat good intentions"
Applies in only 20% acheiving 50% acc

Lesk's Algorithm: needs a dict and a way to compute set overlaps
Given word w, with n senses (s_i) in a dicitonary
Build a word vector for each sense
For all words in the definition description, set 1 in the vector
Not actually all words, exclude stop list words (and, the, or, etc)

Go through context words too, build word vecs
These are bags of words (no ordering, sometimes there is number of words)
Compute the overlaps of these bags with the original word, select maximizing word sense
Use cosine normalized instead of just dot product
Pretty decent acc, even better (70%) wiith small tweaks
- Add in examples from the dict if available
- Use other manually tagged examples (many corpus have wordnet category of word sense for each word)
- POS tags
- Infrequent words should get more weight (tf.idf)

Bae's Rule
P(A|B) = P(B|A)P(A)/P(B)
argmax_A P(A|B) = argmax_A P(B|A)P(A)
Philosophy: P(A) is a prior assumption, experiment is a P(B|A), calculating the posterior knowledge P(A|B), P(B) just normalizes (nothing special)

Pick word sense such that argmax_i P(s_i | C) = argmax_i P(C|s_i)P(s_i) = argmax_i P(s_i) prod_j P(v_j | s_i)
Naive Bayes assumption: all context word vectors v_j are independent of each other (not true at all but easier)
P(v_j | s_i) = c(v_j, s_k) / c(s_k)
P(s_i) = c(s_i) / c(w)
This is frequentist

Needs a large annotated corpus, since rare words don't appear a lot in corpora









