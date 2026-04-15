---
course: "RL"
title: "RL - RVL Notes"
tags: [undergrad, notes]
---

How does the initialization work
Note states have dependencies, and need to take actions to transition
Need tir to output predicted tasks, need hnet to take in this (maybe wrong) predicted tasks and train it end to end to make sure the gradients dont conflict

Encoder to do the EM part
Encoder can't forget
Encoder evolves over time
Encoder must be optimizable with the dynamics model

Use MBRL to generate state transitions to train TIR
Replay buffer of previous data
How do we learn task embeddings

Raw softmax output, if everything is too low then add new logit task
Multiply with CRP prior
Or if high entropy (still heuristics)

Energy Based Models
Only do Task Boundary Detection

Siamese network 5 inputs before, 5 inputs after, is it the same task?

EBM OOD detection, 95TPR to choose the boundary so take sample sizes of 20 and drop the highest energy one then update the threshold weighted against the number of samples we have seen so far (so we have approximate 95TPR for entire distribution, can use recent weighting to put more emphasis on current threshold)
Allows us to not store data


3. In distribution for past tasks revisitation
1. Comparison with other EBM papers and using it along with HNET
2. Test time inference

Hnet learns task encodings? Make new task encodings each task boundary (task id unknown) and if 2 task encodings get close enough, classify them as the same class? Or try out hnet predictions on all previous tasks and add new one otherwise
When doing predictions with past task embeddings, look at the energies of the target network, i.e. how certain is the model in its prediction.

HNET-ENT analyzes


Validate with other datasets and more epochs
FMNIST, Tiny Imagenet, Permuted MNIST, Split MNIST,
Validate code correctness
Think about how to identify data in the task given correct detection of boundary


Look at matlab signal processing documentation
tensorboard filtering / exponential moving avg
Kalman filtering
csc477

Generate weights from hnet and get entropies from target network predictions on new data

