---
course: "CSC2501"
title: "CSC2501 - Reading 3"
tags: [grad, reading]
---

J&M: 19.1-5, 20.8

19.1-5
Lexeme: Pairing of a form and its meaning
Lexicon: finite list of Lexeme
Lemma: grammatical form used to represent lexeme, i.e. base form (lemmatization [not always deterministic], the more specific words are called wordforms)
- Are also POS specific

Word Sense: discrete representation of 1 aspect of a word meaning
Homonyms: same lemma, unrelated senses
Polysemy: same lemma, similar/related meaning
Metonymy: same lemma, systematic relationship between senses (one refers to the other, e.g. the school)
Zeugma: use of 2 antagonistic senses conjoined in a single sentence
Homophones: senses linked to lemmas with same pronounciation but different spellings
Homographs: opposite of ^

Sense mappings can be solved via a database of relationships, or a first principles approach from atomic sense relations

19.2
Synonym aka same Propositional Meaning
Reversives: opposite direction antonym
Distinguishment is difficult between syn and ant since they can mean almost the same thing but different directions

Hyponym: a sense that is a more specific subclass of another
Hypernym/Superordinate: other direction, superclass

Semantic Field
We could use individual lexical relationships but that doesn't really encompass the whole of sets of words
the background of sets of words is called a frame/model/script

19.3
Wordnet: set of nouns, verbs and adj/adv with lemmas and sets of senses, each sense with a gloss (dictionary def) and a synset (synonyms)
Synset is kind of like a concept of a word. Also contains hypo/hypernyms so we can make chains out of them

19.4
Semantic roles
- Thematic Roles: attempt to capture semantic commonality between deep roles such as "Eater" and "Breakers"
- Subjects of both are agents (a thematic role)
- Affects objects such as food and doors, the thematic role of which is "Theme"
- Gives us an shallow idea of semantic language
- Thematic Grid / Case frame (theta): set of thematic role arguments taken by a verb.
- Multiple different orderings and structures are called verb/diathesis alterations
- Difficult to standardize and formalize

Propbank
Sentences with annotated sem roles, defined w.r.t. individual verb sense

FrameNet
Recognize that increase, rose and rise are the same
Roles are specific to a frame, with a set of core and non-core semantic roles called frame elements

Selectional Restriction
Use context clues and common sense to limit the selection of objects based on the specific verb (Word sense disambiguation)
State the restrictions on synsets instead of concepts (vague)

19.5 Primitive Decomposition
Break semantics down to first principles, i.e. semantic features (some primitive meaning like female, adult, species)
Conceptual Dependency (CD) breaks down everything into 10 primitive predicates, very difficult to come up with a set of primitives like this.

20.8
Can infer hyponyms through "such as" phrase
Bootstrapping: assume words in a relation will show up in many patterns with the same relation. So only need to start with small set of obvious rules, then find more sentences and extract patterns from them
Issue is semantic drift which could occur if we iterate too far

