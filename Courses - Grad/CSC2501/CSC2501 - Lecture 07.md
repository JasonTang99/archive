---
course: "CSC2501"
title: "CSC2501 - Lecture 07"
tags: [grad, lecture]
---

October 3
Lexical Semantics
Word meanings and their structures and relations
Word senses are the ones that have meaning (words themselves may have multiple senses)

Lexicon contains: pronounciation, POS, morphology, pragmatics (behavour when using words, i.e. connotations and contexts)

Word sense views: constructional vs differential
Build from primitive universal word senses vs distinguished by a set of differentia (no ability to create a taxonomical tree)
Does world knowledge affect it? Is it fixed or dependent on context?

Synonymy: 2 words, same meaning (but technically its "really close" since all words might be able to be differentiated)
Means able to substitute words without changing the truth value of the sentence

Homonymy: unrelated meanings, same spelling (homography) or same sound (homophony)
Polysemy: 1 word, many senses. e.g. run, line. Difference is that they are similar in meaning at some fundamental level
Differentiate polysemy with fine grained differences, but is also systematic.
Important: context changes senses (modulation)

Hyponomy/Hyperonomy: subtype, supertype
Meronymy/Holonymy: part, whole (different part-of relationships)
Entailment (inference), implicature: logical interfences due to meronymy/holonymy, use to implicate something

Wordnet (usually noun set): nodes are synset (a bunch of words and numbers for different senses)
Distributional semantics: breaking down word meaning into a taxonomic ordering (constructionist)
Differential way: take some generic word/idea and break it down by the next level of descendants (assumes nodes are the union of its children)

Bootstrap discovery of relations: builds wordnet esque synsets and relations with only a few rules
Rules like "such as", "like"
Mine it for textual phrases for hyponymy relationships.
Use these phrases to search for more rules based on statistics, i.e. bootstrapping.

Finds different usages and rules not found in wordnet.
But also too general relations (areas like california) or too specific context based relationships (others - Meadowbrook)
Bad relationships due to parsing and not detecting full NP: children - Headstart, jobs - computer

Limitations: which word is the hypernomyn? ambiguous choices
No good patterns for meronyms
Also looking for patterns for causal inference, or temporal information




