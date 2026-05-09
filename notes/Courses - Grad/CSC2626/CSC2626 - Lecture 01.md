---
course: "CSC2626"
title: "CSC2626 - Lecture 01"
tags: [grad, lecture]
---

Imitation Learning
Can robots learn our objectives from demonstration? Inverse RL

Where to apply learning skills from demonstrations?
- Defining cost fns is hard, too many variables and intermediate goals
- Hierarchy of interacting decision processes

Covariate Shift - Shifting underlying data distribution
- Augment dataset by shifting left and right, which we know the correct commands to
Catastrophic Forgetting
- Maintains a core set of old (image, action) pairs
- Need to ensure diversity and not outliers
- Can do this by k-clustering, or diversity in actions
Maybe underfitting? Used a linear model from image features and was able to get decent results so no.
Maybe overfitting? Test performance was close to training errors

Imitation learning is not the same as Supervised
- Not i.i.d. since actions affect future data
- Compounding error effect so expected test error is not Te, it is T^2 e (errors are dependent)

Why T^2?
Once you make one error at time t out of total time T, then we have the rest as errors too so T-t per.
Assumes once you make an error you keep making errors
Expected # of errors = e ( T, T-1, ..., 1 ) <= eT^2

DAgger: Dataset Aggregation
Interactive learning/supervision
Query the expert for cases where the agent deviates, assume the expert is available for actions
This reduces expected errors to be O(Te), so similar to supervised learning

No-regret online learner
Regret after n time steps is loss between policy with data up to time i vs policy with data up to time step n
No regret means lim_n->inf r_n -> 0



Behavioural Cloning = Supervised Learning

Self driving trick: add left and right cameras to replace the synthetic augmentation
Good trick since demonstrators don't need to do anything different than usual (no manual annotation)

Visual Teach and Repeat
Want to show a robot a path once and then have it do it.
- Use manifold map using relative coordinates
- Visual Odometry
Uses detected features to match to images recorded and uses that to stick to the route

End to End just means image -> action function, everything needs to be differentiable

