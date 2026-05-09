---
course: "CSC2501"
title: "CSC2501 - Lecture 06"
tags: [grad, lecture]
---

September 26
Machine Translation
Originally threw away most ambiguities until only a nucleus of meaning is transferred over
Vauquois Triangle: Original language -> Langugage indep encoding -> Translated language
Current MT systems do well and possibly have unextractable linguistics notions in them
Now the language models are good but the transfer of meaning is not as great

Info Extraction
Processes documents into drivers license esque templates to summarize
- Chunking instead of parsing
- Break apart sentences into NP/VPs, throw away the internal structures
- Named entity recognition
- Template filling

Lexical Semantic Disambiguation
- Word sense dis (WSD)
- Used to be done by taxonomical databases
- Now we use probability dists over possible meanings

Computational Morphology
Looks at sequences of morphemes, minimal splittings of meanings

Understanding requires knowing structural/hierarchical meaning
Many to one mapping: many ways to say the same thing

Lexical Ambiguity: Different meanings of words depending on context, frequencies
Syntactic Ambiguity: different ways of parsing syntax trees, usually use language models to analyze statistical likelihoods of both. Sometimes even need to look at discourse for more context
Garden path sentences: resolution comes too quickly, hard to recover from
Semantic Ambiguity: sentences with agreed upon structure but have different meanings
Pragmatic Ambiguity: different intentions/beliefs, plan recognition, do you know what I'm saying?



