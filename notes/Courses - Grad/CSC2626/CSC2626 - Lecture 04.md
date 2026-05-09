---
course: "CSC2626"
title: "CSC2626 - Lecture 04"
tags: [grad, lecture]
---

Vector field, there are contractive 2nd order acceleration forces to a point
Think of a spring oscillator, with a fixed goal point and an additional force F
This is harmonic

Forcing function is built from some gaussians
They are explicit functions of time
Basically can use these gaussians over time to make any shape

Canonical System
Phi is a time function, of gaussian? Depending on time x, certain ones are activated
Trying to figure out when the system is done
Weight these phi's, and normalize
Then x itself decays over time as it gets closer to y_9, so bigger change as we are farther away

In each position, velocity, acceleration, at time t
We have a target setting for each value, i.e. we want to be in position ... by then or whatever

We only control second derivative
Target data taken from human demo
Solvable analytically

What if theres obstacles?
Add in velocity in different angle, then another forcing function forces it away from the obstacle

Generalizes well
But no control, only the path is given
Controller needs to figure out how to perform the path


Guided Policy Search
Learn dynamics model, then run with LQR and a controller. Using this controller gather data and train a generalizable neural network policy that predicts the LQR action
But iLQR is deterministic, but we want exploration, gaussian it
Now we have a distribution of potential trajectories, since we have stochastic policy (above) and a stochasitc dynamics

Use collocation (x_i in the middle of trajectory as targets? instead of shoothing method where small changes in initial x_0 can drastically change final x
Also add in a trust-region KL divergence constraint, such that the new trajectory distribution doesnt move too far

Expand out the KL divergence, assume dynamics and initial distribution don't change, so now all we have is policy over policy

Update Lagrange?

Learning a globally-valid NN policy
Optimize over actions, states and policy parameters
Do the objective but also KL div between p(x)pi(u|x) || p(x, u) from the dynamics model. Basically same policy action as LQR controller, scaled by how probable the state is

The main TRICK is that we can pass o_t observation to policy instead of x_t, i.e. LQR has priveleged information about state x_t

