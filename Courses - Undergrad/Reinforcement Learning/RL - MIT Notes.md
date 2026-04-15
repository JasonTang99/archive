---
course: "RL"
title: "RL - MIT Notes"
tags: [undergrad, notes]
---

Observations: o
Action: a
Policy: pi_theta (a|o)
Weights: theta
Time step: t
State: s
Difference: Observation is like the image, and state is the configuration of the things in the image. Say we have a cup, and a pot is placed in front of it. The observation changes, but the state of the cup does not. State is basically the ground truth and observation shows a part or all of the state.
States gives rise to observation, and we compute the action from observation. Then the environmental transitions determine the next state given the current state and action taken. p(s_{t+1} | s_t, a_t)
Once we have the next state, we can forget the current state due to Markov property

Imitation Learning
Data of observations and actions, can learn policy? No. For states outside of the data, the policy will fail. If the state has a small mistake, the state will become more and more outside of the realm of training and experience worse and worse policy choices. In practice, with enough data it works well enough though, and a small heuristic that allows this to work. The thing is that we have a camera to the right and left, and stabilizes these drifting off course issues by giving the training action as the forward camera action + a small shift to the left/right, respectively.

DAgger: Dataset Aggregation
Collect training data from p_pi instead of p_data
First train pi, then run pi to collect observations, then ask human to label correct actions for each of these observations. Aggregate this new data and the old data together. Then repeat, this is an on policy algorithm.

Can we make this work without more data? In theory no, in practice yes.
DAgger addresses drift in data distribution, but what if we never drift?
Why would we fail the expert data?
- Non-Markovian Behaviour, policy depends on events far in the past. Can use a CNN combined with a recurrent neural network to handle variable input size
- Multimodal, 2+ correct actions, but our model tries to get both in a unimodal and end up picking the average, which is worse. Fixable by outputing mixture of gaussians. Implicit density model, still output single gaussian or even single numbers, also input noise that is similar to GANs and VAEs. Autoregressive discretization, discretize first dimension, sample from the softmax, then input both original input and this sample into the next layer.

Markov Chains: States S and a transition T, defines p(s_{t+1} | s_t)
If the probabilities of p(s_t) are in a vector mu_t, then mu_{t+1} = T mu_t

Optimal Policy Parameters theta^* = argmax_theta E_tao in p_theta(tao) [ sum_t r(s_t, a_t) ]
Policy Gradient directly differentiates this. Evaluates the returns and then improves it with a gradient
Value based estimates value function or Q-function of optimal policy (no explicit policy) then set policy to the argmax of value function for runtime
Actor Critic estimates value function or Q-function of current policy and then uses it to improve the policy. Fits the Q-function, then evaluates returns using this functions
Model Based methods tries to estimate the transition model in the environment and then uses it for something (i.e. planning with backpropagation to optimize actions, backpropagate gradients into policy, or learn a value function with Dynamic Programming)

Tradeoffs:
Sample efficiencies (how many samples does it need to converge/gets good enough). Is the algorithm off policy? That way we don't need to generate new data each time the policy is updated. Usually, the less efficient an algorithm is, the more parrallelized it can be.
Stability and Ease of use (how easy is it for it to converge). Does it converge? to what? every time? Often doesn't use gradient descent, so not as well researched.
Value Function fitting minimizes error of fit (Bellman Error) which is not the same as expected reward

Assumptions:
Full observability (State and Observations are the same)
Stochastic/Deterministic
Continuous/Discrete
Episodic/Infinite horizon

Different problems:
Easy to represent policy?
Easy to represent model?

Policy Gradient
theta^* = argmax_theta J(theta)
J(theta) = E_{tao in pi_theta(tao)} [r(tao)]
nabla_theta J(theta) = nabla_theta E_{tao in pi_theta(tao)} [r(tao)]
Basically, the derivative only depends on the policy and the rewards, no need to know thetransition and environmental dynamics
We can see that the maximum likelihood gradient uses this gradient log pi stuff, but policy adds in the sum of the rewards, in order to scale this gradient

Policy Gradient issues:
If we add a constant to the rewards outputted, we completely change the direction of the gradient. This is an issue with high variance, if we add more samples we will decrease this issue

Reducing Variance:
Causality: policy at time t' cannot affect reward at time t if t < t'
change
gradient of policy = 1/N sum_i=1^N (sum_t=1^T nabla log pi(a_i,t | s_i,t) ) ( sum_t=1^T r(s_i,t , a_i,t) )
= 1/N sum_i=1^N sum_t=1^T nabla log pi (sum_t'=t^T r(s_i,t' , a_i,t'))
and we call that the reward to go (reward from current time to end of time, denoted hat{Q}_i,t

Baselines: Find trajectories that are better than average, so that adding a constant doesn't do this

Q hat is an estimation of the reward to go (i.e. the Q function), so there is a true Q that takes a weighted average over all possible futures (whether it be the stochastic nature of the policy or of the environment)
Once we have something akin to this, a very good baseline for it is the V (value) function = E_a_t~pi(a_t | s_t) [Q(s_t, a_t)]
And this Q-V is called the advantage A
Q(s, a): total reward of taking a in s
V(s): total reward of being in s
A(s, a): How much better a is compared to average

Better the A estimation, the lower the variance

Now we need to fit to one of the Q, V or A
If we fit Q or A, we will need to fit on states and actions, whos pairs appear much less frequently than just states which we could fit on if we do V. But we can also see that Q(s,a) = r(s,a) + sum_{t'=t+1}^T E_pi [r(s_t', a_t') | s_t, a_t] which is just r(s,a) + V(s_t+1)
And therefore A(s_t, a_t) = r(s, a) + V(s_t+1) - V(s_t)
So our critic network defined by phi (to be different from theta) will be fit by policy evaluation

MC Evaluation:
V(s_t) = sum_t'=t^T r(s_t', a_t')
which is not as good as 1/N sum_i=1^N sum_t'=t^T r(s_t', a_t')
but we can train this using supervised learning and without needing to be able to set the exact state of the environment
The problem is presented as (s_i,t , sum_t'=t^T r(s_t', a_t'))
Then use L2 loss for regressing onto the target

The ideal target is if someone told us the true expected reward, usually dont have so we have a MC target. Then we bootstrap the value function in r(s_i,t , a_i,t) + V(s_i,t+1) and use the previously fitted value function.
So our new training data is (s_i,t , r(s_i,t , a_i,t) + V_phi (s_i,t+1))
In the case of long horizons, we want to use discount so that our future reward is not infinite

Architecture Design
2 NN: one with parameters theta that takes in S and gives pi(a|s), the other with phi and gives V(s) (Simple and stable, but doesn't share low level features)
1 NN: shared parameters, harder to train

Online AC in practice: very high variance
We can do batch updates by either:
- Only evaluating and updating the policy every n steps (quasi-online)
- Have multiple workers generating samples in a synchronized parallel AC, so the n workers generate n samples and then compute gradients that are then added up, then updates the parameters. Completely decorrelated. (This leads to Asynchronous parallel AC [A3C])

We can combine the bias variance with n step returns
Generalized Advantage Estimations: choose all possible n's and we take a weighted combination, lower n's are weighted higher
Take w_n proportional to lambda^n-1


## Lecture 5 - Actor Critic

Second NN that acts as a critic
Reward to go: estimated reward to go if we take action a in state s. We only get a single trajectory from our current state action but there could be many paths as a result of stochastity in policy or environment, the true one would be the expectation over all futures
If we were able to get an estimation of the true one, we will get lower variance which helps us converge
Might want to subtract some baseline, such as the value function for expected reward of the state, i.e. the average over a for all Q(s, a). This allows us to compute an advantage and then we can do our best to lower it
Everything stays the same (improving policy through gradient policy) and we need to fit a Q, V or A, and since:
Q = r + V
A = r + V(s_t+1) - V(s_t)
we can just fit V(s) with our NN, i.e. input is s, output is V(s_t), with parameters phi (this process is known as policy evaluation)
MC evaluation is V(s) = sum of reward to go
With the function approximation (NN), with similar inputs it will learn to output similar outputs, i.e. variance is lowered but bias is introduced.
Our training data is (s, y) where y is the sum of reward to go

ideal target is actual expected reward
MC target is single sample rolled out reward
So ideal is approximately the next reward + a value function of the next state(this is similar aside from removing the expectation over the next action a), which we can bootstrap with our current value function estimator
So new data is (state, r + V(next_state)), which is biased since our bootstrap.
We want to start off with our value function outputting small values so it can learn the rewards

Batch AC
1. Sample state, action, reward from policy
2. fit NN V(s) to sampled rewards (MC, bootstrap etc)
3. evaluate advantage = r(s,a) + V(next_s) - V(s)
4. policy gradient = sum gradient log pi(a|s)A(s,a)
5. update policy with gradient step

Discount factors: for when the episodes last forever and the value function keeps increasing

^ these are all repeats
Can also use the value function as the baseline

Control Variates: if we use the Q(s, a) function as the baseline, which is no longer correct since it doesnt integrate to 0 over a
In some cases, we could make a correction that allows this, i.e. adding the expected value of Q(s,a) to the gradient, this would be useful if our Q expectation can be analytically derived

Eligibility traces and n-step returns
Critic approach: r + gammaV(next) - V(s)
MC approach: sum gamma^{t'-t} r(s, a) - V(s)
We can try to combine these 2 to control bias/variance tradeoff
Cut off single sample estimator after a certain number of steps, since the single sample has so much uncertainty that the value function is better, even if it is wrong
n-step approach: sum_{t'=t}^{t+n} gamma^{t'-t} r(s_t', r_t') - V(s) + gamma^n V(s_{t+n})
if n=1 its Critic/TD, if its infinite its MC, generally somewhere in the middle is good
GAE: Generalized Advantage Estimation, averages over all n-step cuts and weighted average them (returns closer to the present are more accurate) so something like an exponential falloff (lambda^{n-1})
Reduces to sum_{t'=t}^infinity (gamma lambda)^{t'-t} delta
Where delta is r + gammaV(next) - V(s)
so lambda can be interpreted as having a similar effect as discount, in weighting n-step return cutoff times rather than weighting the return values

