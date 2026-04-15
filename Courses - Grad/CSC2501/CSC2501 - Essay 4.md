---
course: "CSC2501"
title: "CSC2501 - Essay 4"
tags: [grad, essay]
---

## 2501 Essay 4

CSC2501 Essay 4 Jason Tang (tangja10)

(Essay 5) This is likely to maintain correctness as the earliest mention usually best describes the entity and has the least number of potential antecedents to choose from.

The monotonicity of a phrase within a given context defines which class of related concepts, either more general ones (monotone polarity) or more specific ones (antitone polarity), can replace it such that the original sentence entails the augmented one. It is also possible that no monotonicity information for a phrase can be deduced. After labeling, systems can use monotonicity reasoning to traverse paths through augmented sentences entailed by the original.

In the first paper by Chen and Gao, they introduce a novel polarity marking system based on Universal Dependency (UD) parse trees. Their method first generates a UD parse tree using an existing system, then reforms it into a binary search tree structure, and finally applies a series of relation-specific and word-specific polarity rules based on parent and sibling nodes in a top-down fashion to assign polarities. A similar parse tree based method is ccg2mono, which uses CCG parse trees instead. Another related method is NatLog, which only labels word-level polarities and classifies using a difficult to interpret Tregex pattern, whereas both parse tree methods assign monotonicity to constituents and have interpretable tree representations.

In their results, the proposed UD parse tree method significantly outperforms both previous methods in every measurement category. They claim that UD parsing is better than CCG parsing due to more training data and more diversity in text types, i.e. most of the advantage is attributed to available data. Due to the similarity of these two methods, a fairer comparison could be done through an ablation study restricting the amount of UD training data to that of CCG data and rerunning the experiments to better reflect the performance differences between the two methods.

In the second paper, Chen, Gao and Moss utilize the polarization method (Udep2mono) proposed in the first paper to help approach the problem of Neural Language Inference (NLI). In particular, they pose NLI as a path-searching problem from premise to hypothesis, and propose a novel inference framework called NeuralLog to solve it. NeuralLog contains both neural and symbolic based inference modules to determine the modified premises (the next step in the path) that are entailed by the premise. These modules are easily exchanged, so they begin with symbolic modules for word-level and phrase-level monotonicity inference, and a neural module for syntactic variation. Specifically, the syntactic variation module breaks input sentences into meaningful chunks based on content words and their modifiers, and then matches these chunks to those of the hypothesis using paraphrase scores from the ALBERT model. They also introduce a controller which determines the inference module to apply based on the differences that need to be addressed after aligning the current premise and hypothesis graphs. The generated premises are then scored for similarity to the hypothesis using euclidean distances between Sentence-BERT sentence embeddings and are tracked accordingly through the beam search framework. Lastly, they detect contradictions by keeping track of counter example signatures such as contradicting transitions required to move between the premise and the hypothesis.

The justification given for this hybrid model is that neural and symbolic methods each have unique disadvantages, which could potentially be mitigated through collaboration. On one hand, deep learning methods are popular and powerful, but often lack generalization and exploit artifacts found in the data that are not practically applicable. On the other hand, symbolic methods provide interpretable results, but lack background knowledge and have difficulty dealing with syntactic variations. The collaboration of these two methods in NeuralLog resulted in state of the art performance. Notably, NeuralLog is able to perform well on downward monotonicity inference problems, a scenario where many previous methods fail. As a result, I find their justification of the architecture to be convincing, both intuitively and empirically.

One potential addition is presented in (Rozanova et al. 2021), where the authors propose an additional training pipeline task of context-only monotonicity classification. They train a transformer to predict monotonicity information of a masked target based on the surrounding context. This training can be further fine tuned using large, automatically generated corpora. The authors show that this added training step helps improve performance on the challenging downwards monotone problems. This shows the potential for a neural replacement for NeuralLog's monotonicity inference modules, meaning that correctness would no longer be limited by the accuracy of UD parsing, which is a significant source of errors in NeuralLog.

**Sources**

Rozanova, Julia, Deborah Ferreira, Mokanarangan Thayaparan, Marco Valentino, and André Freitas. \"Supporting Context Monotonicity Abstractions in Neural NLI Models.\" IWCS 2021 (2021): 41.

The process of labeling this polarity information is called polarization.

-   How is the choice of NeuralLog's architecture justified? Do you find the justification convincing?

-   Syntactic chunking cannot handle separated modifiers and discards that information even though it may be useful in determining if 2 chunks are paraphrases of each other.

    -   Results:

        -   State of the art

        -   Performs ablation studies removing the ALBERT based syntactic variation module and the monotonicity based inference modules (lexical and phrasal), both of which show significant degradation in performance and justifies their idea that combining neural and symbolic approaches is beneficial to performance.

        -   Errors are mostly due to incorrect UD parsing and a lack of background knowledge

    -   Critical:

        -   Are there other ways to modify sentences?

            -   Paper mentions logic-based dynamic semantics, and neural-based commonsense reasoning as potential additions.

        -   Search Engine

            -   Takes polarized parse tree and searches for inference path from premise to hypothesis

            -   The search space is generated by the 3 sentence inference modules (lexical, phrasal, and syntactic variation)

            -   Beam Search scores premises based on euclidean distance between sentence embeddings from Sentence-BERT.

        -   Sentence Inference Controller

            -   Decides which inference module to apply based on graph alignment, which involves aligning components between the premise and hypothesis graphs and searching for maximal word similarity.

            -   Decides based on the differences after the alignment, which represents the words and components which need to change within the premise in order to reach the hypothesis.

        -   Entails if a path is found, Contradicts if a counter example signature is found, and Neutral otherwise.

            -   Counter example signatures are found by searching for contradiction transitions requires between premise and hypothesis

            -   Systems checks if all the contradictions combine to form a real contradiction

    -   Goal: merge neural and symbolic approaches into a single inference framework called NeuralLog

        -   Allows for insertion of different DL-based inference modules to handle syntactic variation and logical inference.

            -   Deals with syntactic variation by detecting paraphrases between 2 sentences.

                -   Uses neural models at different levels of "chunking" to do so.

        -   Utilizes polarity marking method from the first paper.

            -   Models the monotonicity reasoning as the vertical action in the path search problem.

                -   Monotone inference moves up and simplifies a sentence while antitone inference moves down and makes a sentence more specific.

        -   Horizontal actions represent syntactic variation and synonym replacement.

        -   Basically want to do these vertical and horizontal moves until the premises equals (and therefore entails) the hypothesis, or we run out of potential premises (limited by Beam search).

    -   Components

        -   Polarity annotator (Udep2Mono from the first paper)

        -   3 sentence inference modules

            -   Lexical: word replacement based on monotonicity information (hypernyms, hyponyms, synonyms, antonyms)

            -   Phrasal: phrase-level monotonicity inference. Upwards monotone means delete modifiers, downwards antitone means add modifiers (using a dictionary of modifiers derived from the hypothesis).

            -   Syntactic variation: changes that cannot be inferred from monotonicity information. Uses transformer based language model to handle this, with the addition of sentence chunking to decompose and align chunks of the premise and hypothesis.

                -   The sentences are chunked in a meaningful way based on content words and their modifiers

                -   Computes paraphrase scores using ALBERT between each pairing in the cartesian product between the sets of premise and hypothesis chunks

---\-\-\-\--

-   The polarities for each word is automatically assigned in a processed called polarization. The result is used in monotonicity reasoning.

-   Monotonicity information determines which class of related phrases, more specific for ***[antitone polarity]{.underline}*** or more general for monotone polarity?, can be used to replace the existing phrase based on contextual information.

```{=html}
<!-- -->
```
-   UD Parsing: generates UD parse tree

-   Binarization: reforms UD parse tree into binary UD parse tree

    -   Maps each UD tree to an s-expression, which consists of triples in the form of (dependency\_label target\_1 target\_2) where the inputs can either be words or s-expressions

    -   Basically turns the UD tree into a binary tree

    -   Uses a fixed dependency relation hierarchy to determine traversal order from root to leaf words

-   Polarization: assigns polarity marks to each node in the binary UD parse tree

    -   Assigns polarity based on a lexicon of rules for each dependency relation and several special words.

    -   Polarity rules are applied in a top-down traversal fashion, but the polarity of a node could also be dependent on its sibling node, not just on its parent and children nodes.

    -   Since polarity is generated by words in the leaf nodes, the polarity and associated rules are propagated upwards to the root node.

    -   Once a leaf node is reached, word specific rules are applied as well.

-   However, the only major difference between the UD method and ccg2mono is the binarization step, but the reasoning behind this design is not discussed.

Replaces previous method based on CCG parsing

-   Trained on more data so higher accuracy

-   Works on more text types (e.g. web texts, email, reviews, tweets, more languages)

-   Handles multiword quantifiers such as "all of the ..." better

    -   CCG itself improves upon NatLog by allowing for polarization markings on constituents (i.e. not just leaf nodes)

        -   Binary trees are much more understandable than a Tregex pattern used in Natlog

        -   Also cannot handle multiple negations in a single sentence.

    -   

    -   Results:

        -   Significantly outperforms NatLog and ccg2mono on the ccg2mono evaluation dataset.

        -   Relies on neural parser to generate UD tree from sentence

    -   Critical Assessment:

        -   Is it simply an issue of data? Could consider an ablation study restricting the amount of UD training data to the amount of CCG training data for a fairer comparison between the 2 methods.

            -   Most of the advantages of UD over CCG can be attributed to this difference between amounts of available training data

        -   Doing better at numbers with pragmatics?