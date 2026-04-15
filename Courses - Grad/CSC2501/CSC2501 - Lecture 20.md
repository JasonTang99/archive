---
course: "CSC2501"
title: "CSC2501 - Lecture 20"
tags: [grad, lecture]
---

Nov 21
PRPN: Parse-read-predict
Learn a language model, hope it learns to build trees in the midst, then use that portion as a "unsupervised" parser
Learning LMs usually only requires next word predictions, and help through POS

Corner Dom: highest ancestor where node is left corner
Left extent: the left corner of the corner dom's parent
Dependency-range gate: 0 before left extent, 1's until we reach our current node, undefined afterwards
Height: start from bottom and 1
RH dist: find shared parent height of left node (neighbor) and current node, the higher it goes, the higher the distance goes.
(parent - 2) / (root - 1)
Padding of the ends of the tree with h(r) + 1

Knowledge of RH distance preserves all tree data, but is only local

Dependency range (ver 2): look at 2 RH distances, relative distances matter
- Gives better encapsulation metrics for subtree containment
Right multiply them together to do this
g^t_i represents probability that subtree

P(l_t = i) becomes a direchlet process which assigns probability of parse tree related information (l_t) only using previous words seen

Throwing this into a NN
Soften Dependency range into hardtanh
2 layer convolution, learn RH distance
We could, at this point, use supervised data to make this better, but this exercise is to not use them
So instead, take these, pass it through an attention-based read model, then predict the next word
Then pass the loss through

CCM: Brackets and Spans
Bracket matrices to predict instead of trees
Does better than PRPN, but is supervised

Maximum Ent: lets us throw in subsets of features and then will compute how important each combination is
Disc vs Gen: Disc is very straightfoward and doesn't work too badly even if we don't know how to model the underlying problem compared to gen


