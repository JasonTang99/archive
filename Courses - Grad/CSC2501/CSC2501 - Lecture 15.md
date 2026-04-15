---
course: "CSC2501"
title: "CSC2501 - Lecture 15"
tags: [grad, lecture]
---

October 28
Gap features
Basically a small, invisible version of the NP that is no longer needed in the passive voice
Now we have a rule where NP -> epsilon (empty string)
Can also be used elsewhere, as a replacement for keeping track of subcategorization of verbs
Helps pass around useful information around phrase structure trees
"Seems" verbs send one of their agents to be the argument of an infinitive verb with a missing subject
- e.g. He seems to have left.

Statistical resolution of PP attachment ambiguities
e.g. Verb, object, preposition, object
John saw the man with the telescope
Is it a V-attach (saw using the telescope) or N-attach (the man had the telescope)?

vnp triples, v could be missing "-"

Bootstrapping
Set random attachments (except when v is null, set n to pronoun, or p is of), a bunch of rules to follow
Repeated compute lexical association scores for triples, label new scores

How to calculate
log likelihood ratio of verb- and noun- attachment
Difficult to get probabilities empirically from data (rare)
Estimated from data we do have.
P(N-attach p | v, n) ~ P(N-attach p | n) (assume v doesn't matter)
P(V-attach p | v, n) ~ P(V-attach p | v) P(Null | n)

Ratio and Log in order to make it more numerically stable
Now we can calculate these scores based on empirical counts from data

Brill and Resnik
Corpus based, non-statistical methods
Transformation-based learning: no numbers attached to them, only some particular order
e.g. flip attachment decision: If any of the v,n,p,n is word 1 [and potentially is word 2], flip attachment decision
The learner takes in the initially labeled (potentially incorrect) assignments
Tries different orders of rules until it is correctly labeled
Mathematically inoptimal (usually just use greedy approximations)
But gives interpretable rules, and can build in bias into initial annotation

