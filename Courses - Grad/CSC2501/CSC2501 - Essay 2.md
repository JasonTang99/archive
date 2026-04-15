---
course: "CSC2501"
title: "CSC2501 - Essay 2"
tags: [grad, essay]
---

## 2501 Essay 2

CSC2501 Essay 2 Jason Tang (tangja10)

In the paper (Sima\'an 2002), "parsing" refers to assigning grammatical structure to an utterance, which often requires the disambiguation of any phonological or syntactic ambiguities in order to select the most probable dependency tree or sentence. The objective of this paper is to formally prove that several common probabilistic disambiguation problems are NP-complete.

As the extra-linguistic world knowledge that the human language system relies on for disambiguation is difficult to fully model, some computational disambiguation methods instead select the probable parsing of an utterance through probabilistic models to optimize over sets of possible parses or even sentences in the case of ambiguous inputs. Specifically, these models use probabilistic grammars extracted from treebank databases to assign probabilities to grammar rules conditioned on their surrounding contexts, based on the frequency with which they co-occur in the database. These probabilities are then used to compute the likelihoods of sentences or parse trees, which then allow the optimizer to select the most probable parsing for the utterance over sets of possible sentences or parse trees.

While these context conditioned probabilistic models produce high quality parses, there are improvements through neural network methods performing accurate dependency parsing while maintaining a polynomial time inference. For example, in (Gómez-Rodríguez, Shi, and Lee 2018), features extracted from a bidirectional Long Short Term Memory neural network are used in the MH4 algorithm, a non-projective parser, to outperform maximum spanning tree methods. Additionally, (Xie and Pu 2021) summarizes recent advancements and current challenges in emerging work in the field of "commonsense" reasoning in neural networks. With further advancements, it could become possible to circumvent the need to utilize intractable probabilistic methods altogether. However, there are drawbacks to neural network methods in the form of inaccurate parses, but the probabilistic methods are also fallible as their approximated knowledge from treebanks does not fully capture the world knowledge of a human.

To prove that each probabilistic disambiguation problem is NP-complete, Sima'an first proves NP-hardness through a deterministic polynomial time 3SAT reduction to a modified decision based instance of each problem, such that any answer to the modified disambiguation problem also answers the associated 3SAT problem. This demonstrates that solving these problems is at least as difficult as solving the 3SAT problem, and therefore is NP-hard. Then, NP membership is shown by illustrating a deterministic polynomial time verification algorithm for any given solution in each problem, so NP-completeness follows. The author attributes the NP-completeness of these problems to the summation over probabilities of potentially exponentially many stochastic processes that could generate the problem (Sima\'an 2002).

In lecture, we examined several related projective and non-projective parsing algorithms which ran in polynomial time, but came with strong restrictions which can reduce the overall quality of parsing. Notably, polynomial time non-projective parsing methods such as Deterministic Parsing and First Order Spanning Tree are confined to features that can only be defined over direct edge relationships between 2 elements of the utterance. This is an issue as we cannot utilize wider contextual information regarding neighboring decisions, which has been shown to increase parsing accuracy. For example, in (Yamada and Matsumoto 2003), they improve parsing quality by passing states with contextual information about the labels of neighboring nodes through support vector machines to decide parsing actions. Probabilistic models avoid this constraint by considering the probabilities of symbols or partial derivations conditioned on surrounding context, allowing for probability estimations over sets of parse trees and sentences, but coming at the cost of becoming intractable in terms of complexity.

***Sources***

Gómez-Rodríguez, Carlos, Tianze Shi, and Lillian Lee. \"Global transition-based non-projective dependency parsing.\" *arXiv preprint arXiv:1807.01745* (2018).

Sima\'an, Khalil. \"Computational complexity of probabilistic disambiguation.\" *Grammars* 5, no. 2 (2002): 125-151.

Xie, Yubo, and Pearl Pu. \"How commonsense knowledge helps with natural language tasks: a survey of recent resources and methodologies.\" arXiv preprint arXiv:2108.04674 (2021).

Yamada, Hiroyasu, and Yuji Matsumoto. \"Statistical dependency analysis with support vector machines.\" In *Proceedings of the eighth international conference on parsing technologies*, pp. 195-206. 2003.