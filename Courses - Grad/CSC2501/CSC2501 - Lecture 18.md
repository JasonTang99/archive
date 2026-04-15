---
course: "CSC2501"
title: "CSC2501 - Lecture 18"
tags: [grad, lecture]
---

Nov 14
Mildly Context Sensitive Grammar Formualisms

Combinatory Categorial Grammar CCG
Older, modify CG such that its more tractable
No one cares about constituents
Notation: S\NP = give me a NP to the left, I will give you a sentence
Only need a few primitive categories
Can say VP without saying VP
S \NP
(S \ NP) / NP
and other nonsense

Better models prepositional phrases, since they differ on what their arguments are, instead of internal structure

Type Raising: Modify the tag and increase it's level, X -> T/(T\X) or T\(T/X), with a limit on how many times this can occur
Forward composition: X/Z and Z/Y -> X/Y
Allows verb object to form constituent, which trees usually don't (only verb subject)
This allows for it to recognize mildly context free languages

Coordination is harder to do

Syncategorimatic rule
Special rules for Conjunctions
S/NP + S/NP -> S/NP

Basically makes the phrase structure issues like Gaps easier
Also encodes semantics somehow

Tree Adjoining Grammar (TAG)
Bunch of elementary trees at different depths
Tree substitution grammer is just CFG but in trees
Staple trees to each other
TAGs allow for certain modifiers which have stars, appears on the same thing as the root (like VP* and VP root)
Can insert these into other trees, more like splicing it in

Supertagging
Useful if not too many supertags, needs to be less than production rules
Fast, but need to make sure there are no errors
Every lexical item has one supertag for each syntactic environment (Extended domain of locality), i.e. the rich structure matters
Can use context requirements to filter out impossible supertags, either consituents nearby or exact words nearby

