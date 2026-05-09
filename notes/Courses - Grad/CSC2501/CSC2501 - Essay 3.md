---
course: "CSC2501"
title: "CSC2501 - Essay 3"
tags: [grad, essay]
---

## 2501 Essay 3

CSC2501 Essay 2 Jason Tang (tangja10)

In Lu and Nguyen's paper, they utilize knowledge extracted from the Word Sense Disambiguation (WSD) task to improve the performance of the similar Event Detection (ED) task in a process known as transfer learning. Specifically, transfer learning refers to learning models for multiple distinct tasks and sharing knowledge between them in order to improve individual task performance. The goal is to utilize knowledge from other domains to perform better at a certain task compared to learning an independent model without any shared knowledge, the authors refer to this separated learning as SEPARATE. For transfer learning to improve performance, the tasks generally should be related to some degree, and should have similar inputs and outputs, both of which are satisfied by the WSD and ED tasks.

One method of transfer learning is to train the multiple tasks with a shared feature representation learning model, followed by individual output layers for each distinct task. This process (ALT) forces an exact match in feature representation between tasks and only allows for differences in the few layers of each output head. Since the tasks of WSD and ED are only somewhat similar, the authors instead propose a looser constraint for feature representation similarities in a process called MATCHING, where the ED task receives an additional loss term proportional to the L2 distance between the ED and WSD feature representations for the same input. This process provides more flexibility to reduce loss if the WSD feature representation is significantly detrimental to the ED task while still pushing for similarities between WSD and ED representations. As a result, MATCHING was able to outperform both ALT and SEPARATE baselines and even reached around state of the art performance without requiring the generally unrealistic assumption of given manual entity annotations as previous state of the art methods do.

In the results, the authors find that only WSD to ED transfer learning improves performance, whereas ED to WSD proves to be detrimental to task performance. This is attributed to the fact that WSD requires a higher level of specificity and attention to nuance to disambiguate accurately compared to the coarse-grained differentiation needed in ED. However, one unaddressed instance where the ED to WSD transfer could prove to be useful is when the WSD dataset is small. It makes logical sense that knowing information regarding the event type of a sentence or context would help slightly in disambiguation, especially in this situation where the disambiguation does not have a significant number of training examples to refer to.

In Raganato, Camacho-Collados, and Navigli's paper, they present a unified framework for fair evaluations of WSD performance with consistent preprocessing pipelines and standardized datasets. The purpose of this framework is to address the differing formats between WSD corpora, which usually require the construction of mappings to one another that can give rise to errors and inconsistencies. Moreover, there is no standard preprocessing pipeline for any dataset, making it difficult to fairly compare the results of systems presented in different papers. Using this framework, the authors evaluate several supervised and knowledge-based WSD systems using the F-measure accuracy on five all-words fine-grained WSD datasets after standardization. The results show that supervised methods dominate knowledge-based methods, potentially due to knowledge-based systems using context bags of words which consider entire documents as context, and weigh each word equally. This becomes an issue when the document context implies one sense whereas the local context implies another.

In terms of evaluation, it is not clear if F-measure accuracy, the harmonic mean between precision and recall, is a good metric to measure WSD performance with. In particular, the F-measure accuracy does not consider the degree of confidence with which the classifier predicts, nor does it consider how similar the predicted and ground truth senses are. This issue becomes extremely important for comparing the performance of WSD systems on verbs, the most ambiguous word type with only minute differences between senses in WordNet labeling. In "Performance Metrics for Word Sense Disambiguation" (Cohn 2003), Cohn highlights the shortcomings of using precision and recall for WSD and proposes area under Receiver Operating Characteristics curve (AUC) as an alternative which better models the quality of disambiguation by penalizes easily confused sense misclassifications less.

**References**

Cohn, Trevor. \"Performance metrics for word sense disambiguation.\" In Proceedings of the Australasian Language Technology Workshop 2003, pp. 86-93. 2003.

their formats, sense inventories, and preprocessing pipelines were

-   Training

    -   ALT is one method where the base layers are shared between the 2 models, only output heads are different

        -   WSD and ED are not similar enough to make this effective, especially with the specificity required in WSD but not in ED

        -   So instead, they propose a process called MATCHING where 2 models are used and representations are encouraged to match through a weighted L2 norm.

    -   Training with matchings improves ED but decreases WSD performance, again due to specificity differences.

    -   Baseline is ALT, and SEPERATE, where ED model is trained without any use of WSD models.

-   Results:

    -   MATCHING outperforms baselines and even state of the art models in the TAC 2015 dataset while performing just below state of the art in the ACE 2005 dataset, without requiring the generally unrealistic assumption of given manual entity annotations as previous models did.

-   Specifically, by matching neural parameters/representations learned in the two tasks

    -   Loss applied on feature representations to push the ED model to mimic the feature representations in the WSD for the same contexts.

    -   Provides more flexibility to reduce loss if WSD representation is detrimental to the ED task instead of just fixing ED to use the same representations as WSD.

-   Important since we utilize WSD data to learn useful feature representations which help guide those learnt in ED.

```{=html}
<!-- -->
```
-   Results

    -   OMSTI automatically annotated data appears to help with accuracy, even though the labeling may be noisy and less accurate than human annotations

    -   Knowledge-based systems with using context bag of words have issues identifying correct word senses when the disambiguation using the document as context differs from the word sense implied by the local context clues.

        -   Also only babelfy beats the WN first sense baseline, but this is hardly a surprise as it utilizes the WN first sense when the confidence in its own disambiguation is too low (63% of the time)

        -   However, they perform slightly above baseline for nouns, likely since wikipedia, a lexical resource used, mainly provides connections between nouns.

    -   Verbs have higher ambiguity, and therefore lower performance

    -   Preprocessing could have mistagged POS's which may impact performance

    -   Heavy bias on MFS

    ```{=html}
    <!-- -->
    ```
    -   Many differing and unstandardized ways to set up experiments, even within the same datasets

        -   Unreliable and incomparable results due to divergence in experiment settings

```{=html}
<!-- -->
```
-   Needed fair evaluation of supervised vs knowledge based systems

    -   Supervised is usually better

    -   But NN with unlabeled data can outperform simple (but well performing) supervised models

        -   

-   Purpose of paper:

    -   Standardize datasets

    -   Convert annotations to wordnet 3.0 (just more standardization)

    -   Consistent preprocessing

-   Supervised WSD

    -   Use mostly context based features to guess WS using labeled corpora

    -   Semi-supervised:

        -   Unlabeled pre-training, i.e. word2vec

        -   Labels are expensive to generate, so sometimes auto generated

    -   Examples:

        -   IMS: SVM over features

        -   IMS+Embeddings: IMS with word2vec

        -   Context2vec: word2vec but for context and word senses, using bidirectional LSTM

-   Knowledge Based

    -   Utilize structure of semantic graphs (graph based) or knowledge resources (dictionaries)

    -   Examples:

        -   Lesk: measure overlap of context with a dictionary definition for each word sense, with tf-idf weighting (saw in class)

        -   UKB: random walks over semantic graphs, doesn't rely on external info

        -   Babelfy: also random walks, heuristic for densest subgraphs, considers entire document instead of only sentences or k-word neighborhood

-   Baseline

    -   MFS (Most frequency sense): simply guess the most frequent sense of a word.

These all-words evaluation datasets are particularly expensive to label as human annotators need to refer to different dictionary definitions of word senses for every word in the document instead of simply annotating the different senses of a few words in different contexts.