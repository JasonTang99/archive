---
course: "CSC2501"
title: "CSC2501 - Essay 5"
tags: [grad, essay]
---

## Essay 5

CSC2501 Essay 5 Jason Tang (tangja10)

The analyzed paper proposes a novel system to perform coreference resolution: the task of finding all expressions which refer to the same entity (H. Lee et al. 2013). The first major step, mention detection, focuses on high recall and selects a broad list of possible candidates to minimize false negatives. Even when false positives are selected, the system can filter them out in post-processing if they remain as singleton clusters, i.e. no other mentions match with them. The second major step, coreference resolution, sequentially applies a series of rule-based coreference models, referred to as "sieves", in order of decreasing precision. Instead of considering all coreference pairs in quadratic time, the proposed system only resolves the earliest mention in each cluster outputted by the previous sieve. Additionally, the authors also utilize an entity-centric model where each cluster shares information and attributes such that the sieves have more information to make decisions with.

The chosen sieves are largely focused on nominal coreference resolution, which find known coreference constructs and also use different forms of matching between the texts and head words of clusters. The two exceptions are the first and last passes, which focus instead on pronominal resolution. Pass 1 exploits known structures of speaker discourse to match pronouns and mentions, while Pass 10 utilizes cluster entity attributes such as number, gender, person, animacy, and NER label to perform pronominal matching within a sentence distance of 3.

One concern is the sentence distance limit, which could cause false negatives in different datasets. A simple improvement is to set the distance limit as a variable, which represents an adjustable tradeoff between running time and accuracy. More generally, Pass 10 could be improved by including more features, such as the number of existing mentions in the antecedent cluster, and the number of other clusters between the antecedent and the pronoun. As for other potential sieves, with modern machine learning systems, a distance metric (e.g. cosine) between word or phrase embeddings of two nominal mentions could be introduced.

In the end, the proposed system outperforms previous state of the art on all analyzed settings of the CoNLL-2011 shared task using the CoNLL F1 metric, and reaches around previous state of the art performance on the ACE and MUC corpora, where gold mentions are used in order for previous methods to function. Despite the existence of powerful supervised and unsupervised pattern-recognition based methods in 2013, the presented rule-based system still outperformed all other methods by providing a less complex alternative which had no reliance on labeled data and generalized well, and additionally could perform inference on a global scale better than the machine learning models could.

The authors then use ablative studies to demonstrate the performance improvements realized through the inclusion of various parts of the proposed system, such as the entity-centric model, the sequential multi-pass sieves, the choice of sieves, feature groups, and the order of sieves. Notably, they show that a greedy search for the highest precision sieve through empirical results at each pass leads to a slightly different ordering of sieves and a slightly improved F1 score. This demonstrates that a learned or dynamic ordering of sieves could be a potential area for improvement in the proposed system.

Lastly, the authors analyze the common errors produced by their system. Empirically, it is shown that the system performs poorly when context-dependent semantics are needed to resolve coreferences. In the paper "End-to-end Neural Coreference Resolution" by K. Lee et al. (2017), an end-to-end coreference resolution model utilizing attention mechanisms to process contextual information is presented. Specifically, they use an attention-based model to generate contextual span embeddings, which is then used to produce learned mention and antecedent scores, as well as coreference scores between mention pairs. The system then prunes unlikely spans using the mention scores with a limit on span length and how many antecedents are considered to improve efficiency. As a result, they reached a 68.8 F1 score on the CoNLL-2012 task whereas the rule-based system reached a 60.7 F1 score on the CoNLL-2011 task.

**References**

Lee, Heeyoung, Angel Chang, Yves Peirsman, Nathanael Chambers, Mihai Surdeanu, and Dan Jurafsky. \"Deterministic coreference resolution based on entity-centric, precision-ranked rules.\" *Computational linguistics* 39, no. 4 (2013): 885-916.

Lee, Kenton, Luheng He, Mike Lewis, and Luke Zettlemoyer. \"End-to-end neural coreference resolution.\" *arXiv preprint arXiv:1707.07045* (2017).