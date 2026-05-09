---
course: "CSC2501"
title: "CSC2501 - Lecture 14"
tags: [grad, lecture]
---

October 26
Sharing features
For 2 features to be equal, we can check copies or pointers
Might not even need to be equal, only compatible

Subsumption
X subsumes Y if Y has all info X has and maybe then some (Y is an extension of X)
Basically like X subsets Y

Unification
X union Y = Z, the most general feature structure Z subsumed by X and Y (smallest feature structure)
Union Find algorithm
Fails if incompatible X and Y features

Chart Parsing Features
Each edge has a feature structure
Arc Addition needs building of feature constraints
Arc Extension (fundamental rule): check agreement features? Enforce feature constraints

Morphological Analysis
English has irregular forms that have special rules: Children -> Child, Sang -> Sing
Rules could be even more complex in other languages

Semantics Entry
Have Sem as a Lexical feature

Verb Subcategorization
Features on verbs that constraint what arguments they can modify

Tense and Aspect
Temporal location, and progress markers (completed? finished? begun?)
Aspect has Simple, Progressive (in progress), and Perfect (completed), and also Perfect Progressive (continuous, had been riding)

Modal Verbs
Auxillary verbs such as "will be", "must be"

Voices: Active and Passive

Features
VForm: tense/aspect form
CompForm: tense/aspect form of the complement
e.g. "is riding", "riding" is the complement of "is"

Can adopt the passive voice to remove object from active rule
VP -> V NP X, into
VP -> V X
e.g. "I ate pizza" -> "Pizza was eaten"

One issue is we lose track of what the NP looks like semantically
Introduce a GAP feature (empty word), where we would've had a form in the active voice but no longer in the passive
GAP basically says look towards the beginning of the sentence for that arg

