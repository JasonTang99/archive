---
course: "CSC2626"
title: "CSC2626 - Lecture 06"
tags: [grad, lecture]
---

Inverse RL Problem
Given expert trajectories, find the reward function

start with uniform prior, giving max entropy, if we know the bounds
if unbounded and only expectation and var, use gaussian

want the empirical mean to match the parameterized expectation

Need to compute the gradient of the log likelihood to compute MLE
Need expectation over trajectories over this but that is hard
Uses DP algo similar to Value function to compute exact visitation frequencies

Can we sample from the trajectories? Not likely, need to compute multiple steps for trajectory and we don't know dynamics
Importance sampling: estimate properties from 1 distribution p by sampling from another distribution q
Can also just use unnormalized q to compute weight w
this q function needs to change each gradient step, which can improve the sampling over time
These from guided cost learning:
- Given cost fn c, dist of trajs that GPS computes is close to p(tau | theta)
- I.e. a good surrogate distribution of trajectories

GPS
Learn linear gaussian dynamics: adds noise to deterministic LQG (promotes exploration)
While also making small KL divergence changes in dist per iteration
Basically, gives us a way to track the hard to sample from p(tau), i.e. q(tau)

Preference Elicitation
2 vehicles, simulator generates near accident, human annotates ideal annotation for preferred action
Active reaction instead of just passive reaction
Preference is noisy
Weights from a distribution
Simplifies by taking difference between trajectories, and simplifying weight distribution
How to generate these 2 trajectories?
Pick highest entropy reducing point. I.e. give ambiguous scenarios to the user


