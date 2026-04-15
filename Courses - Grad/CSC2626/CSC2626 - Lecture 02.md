---
course: "CSC2626"
title: "CSC2626 - Lecture 02"
tags: [grad, lecture]
---


## Lecture 2 - Optimal Control and Model Based RL

Observation(y_t) = f(state(x_t), action(u_t), noise(e_t))
Policy pi_t selects action based off observation (some subset of the state)
Want to minimize expected cost c(x_t, u_t) over all time steps and noise
Policy has access to all previous observations and actions
Assume dynamics f is known.

In CS (prev was Eng), we do some things differently
Maximize Cumulative reward, needs discounting for infinite problems (divergence issue)
This is over the expected trajectory tao, sampled from initial state probability, times product of all policy and dynamics for next state probabilities

Eng: Cost to go, with optimal actions, what is expected cost
- Requires DP to solve, and an expectation over noises
CS: Value function, with optimal actions, what is expected reward
- Also requires DP, expectation over next states given dynamics
- Call the expected next reward + current reward Q
- Optimal denoted with *
- Value function can be parameterized by pi, equal to expectation over pi expected next actions

Linear Quadratic Regulator (LQR)
Assumes
- Linear: x_t+1 = Ax_t + Bu_t
- Can model omnidirectional car, but not a regular one (state depends on previous actions nonlinearly)
- LQR stabilizies it around x_t = 0 and u_t = 0, so it stays there forever due to linearity
- Quadratic cost
- penalizes deviation from zero vector, parameterized by Q
- penalizes high control signals (big actions), parameterized by R
- if they dont matter we can set Q or R to 0
- Require Symmetric and positive definite Q and R
- Makes it a norm
- negative costs means it can stay there forever
- zero is bad since we want to stabilize around 0, not some other position
- (Technically we only need one to be positive, the other can be semidefinite)

Can now solve control problem
Open-loop plan, given the first state it creates all action sequences, no replanning in the middle

Let J_n(x) be cost to go from x for n steps
Start from end, J_0(x) = x^TQx, i.e. paramed distance from 0 vector
DP time:
- J_0(x) = x^TP_0x (rename)
- J_1(x) = min_u [xQx + uRu + J_0(Ax + Bu)] = min_u [c(x,u) + J_0(x_T)]
  - = min_u [xQx + uRu + (Ax + Bu)P_0(Ax + Bu)]
  - = xQx + min_u [uRu + (Ax + Bu)P_0(Ax + Bu)]
  - = xQx + xAP_0Ax + min_u [uRu + Ax + Bu)P_0(Ax + Bu)] (finish expanding)
Derivative of this and then simplify
u = K_1x (messy matrix)
then P1 simplfies to some bunch of matrixes
Easy recursion -> J_1(x) = x^TP_1x, ..., J_n(x) = x^TP_nx

So basically, we start from the end of finite horizon, backwards compute P_0, ..., P_n
and then forward pass from x_0 (has to be selected/given), but for different x_0', no need to backwards pass again

LQR assumes low dim so matrix invertibility is faster
LQR also accomodates affine terms (+ b_t) in state transitions and costs

Even with zero mean gaussian noise, optimal policy is still the same, but we have feedback and need to observe/estimate x_t each step

Downsides of LQR: Linear dynamics, can't model obstables/constraints in either action or state space

What able non-linear cases? x_t+1 = f(x_t, u_t), with some diffable function f and cost c
Try to linearize
Start with initial sequence of states and actions
Taylor expand and get a function on f(delta x_t, delta u_t), keep initial dynamics and jacobian
Taylor expand the cost and quadratize it? Keep initial cost, the jacobian, and hessian
Backward compute with this, then forward pass to get deltas to update with
Dangers:
- Careful step sizes, might not be close to actual term
- Can penalize magnitudes of deltas
- Need to init well and not get stuck in local minima
- Might not be positive definite Hessian. There are tricks where you can do H + eps*I

Model Predictive Control
Plan first, then replan at every step. Assumes things are bad
Can use LQR or iLQR or other planner to get all u_t's
Very time consuming, could speed up with smaller horizon, execute more than just the first one, warm start certain planners like iLQR with init, use a better opt

MBRL
Learning a dynamics model
Collect (xt, ut, xt+1) dataset, minimize ||xt+1 - f(xt, ut)||, use f as model
Difficult to capture all state action next state pairs
Can do this the same way as Dagger, explore environment and keep learning
Could also minimize multi-step errors (instead of being good at single step)
Could also predict delta of stage change instead of next state (helpful in large state space, e.g. altitude of planes)

Value Aware trajectories
Weigh sampled next state based on value function of the sampled state
Only need correct dynamics along the optimal trajectories

Basically, use f_theta(xt, ut) to plan next action and get xt+1
Could cause exploding gradient due to dependency on past actions






