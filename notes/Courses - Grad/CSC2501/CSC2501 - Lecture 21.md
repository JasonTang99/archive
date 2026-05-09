---
course: "CSC2501"
title: "CSC2501 - Lecture 21"
tags: [grad, lecture]
---

Nov 28
Lagrange multipliers: a way to make constrained optimizations into unconstrained optimization, just need to wait until gradient of lagrange is 0

Max ent: makes the least amount of assumptions, only needs to do so for seen data points

Kuhn Tucker
When components are convex, then we can solve the dual algebraically by first calculating optimal p, and then calculating optimal lambda

Generalized Iterative Scaling / Sinkhorn? simple optimization algorithm also used in regularizing policy gradients
Needs nonnegative, define a slack feature, i.e. max - count = new_feature

Joint models with a fixed marginal constraints (e.g. only data likelihoods that we've seen)

