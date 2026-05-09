---
course: "CSC2626"
title: "CSC2626 - Lecture 03"
tags: [grad, lecture]
---

Model-based vs Model-free
Based: p_phi(r | s), p_phi(s' | s,a), and p_lambda(o | s) but we usually ignore the last one
Free: do not model rewards or dynamics, interact with env to optimize policy, plan using real reward and transition data
Mixed: trust modeling for a few steps, then use real data

Most model free one is genetic/evolutionary methods, don't even need gradients
Policy gradients: optimize expected value function based on observed rewards to modify policy parameters
Actor Critic, have policy and value function estimates
Dynamic Programming: some learn Q or V function w/o policy, sometimes learns a policy too

On-policy vs Off-policy: first uses data gathered from policy actions, off can learn from any policy
Batch Off-policy: only get one gather of the data off some other policy
Can do better than dataset due to stitching between demonstrations in the dataset
Q-learning recovers optimal policy from random data

Dataset can have several trajectories, define policy generating dataset as pi_beta(a|s)
Policy of a trajectory is p(s1) product of policy randomness and next state randomness, we can expand and marginalize on a state s_t at time t, then sum then up across time to create visitation frequency of s_t

Actor Critic
Critic Q must decrease L2 distance of bellman error
Actor V must increase Q

Q Learning
Only need to learn the critic, policy is just to argmax the critic (if in continuous space this will be solving an optimization problem)

Read when should we prefer offline RL over behvaioural cloning

Policy Gradients
Only need to interact w system, dont need dynamics
REINFORCE Gradient Estimator

Q function sometimes overestimates its max value since it goes outside the region of known data points, this propogates and the whole function becomes overconfident
Limit this perhaps by staying within the known datapoints, a policy constraint

Can also penalize Q function instead of policy
penalize large values of Q, while also satisfying the dynamic programming target
Conservative Q-learning, provably underestimates Q function, also a tighter lower bound where you can underestimate the Q function in expectation
This second bound wants things outside dataset to be small, and things in the dataset to be higher
Safe Exploration: important if failure is not an option, limit probability of visitng unsafe states during training (not just in inference)

Constrained Safety Critics (CSC)
Maximize task value function, but probability of an accident should be upper bounded, and also slow changes in policy
Might underestimate the probability of accident, so use a flipped CQL rule to ensure overestimation
Maintains task rewards mostly but reducing death

D4RL: different levels of expert data


