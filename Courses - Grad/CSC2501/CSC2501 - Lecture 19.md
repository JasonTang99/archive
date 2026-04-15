---
course: "CSC2501"
title: "CSC2501 - Lecture 19"
tags: [grad, lecture]
---

NOv 18
Tutorial on TRALE
===> for phrase, ---> for words
rule is keyword
bot sub? means define non-terminal things? all are subtypes of general type "bot"

good way to do subject verb agreement is to use features to carry around the info
can add shared variables to match subject and verb
Also need to add this information to the lexicon too
() means complex variable, [] means list
also need to declare types and features, i.e. set it as a subtype of bot

also reserved word intro, which sets the attributes
TRALE assumes unique feature introduction, i.e. if np and vp both share attributes, but they don't have a shared parent with the features
Can't put it on bottom either (other rule), make a supertype like bottom that introduces these attributes

use compile_gram not compile
rec [*] to run a list with sentence in the middle?

1. run trale
2. run compile_gram
2.5. maybe run translate
3. run rec []

How to use subcategorization frames
Need to sometimes add agreement with outputs, i.e. vp -> v np

list sub [e_list,ne_list]
ne_list intro [hd:bot,tl:list]
such that we can use something like [NP|Subcat], breaks it into 2 things, fills in the NP first and passes Subcat upwards

Can't save 2 same level greatest lower bound parent between 2 classes

could also have goal> 's where you can write code that runs

