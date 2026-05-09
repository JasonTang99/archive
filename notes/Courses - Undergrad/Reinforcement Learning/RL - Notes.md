---
course: "RL"
title: "RL - Notes"
tags: [undergrad, notes]
---

MC Prediction: generate episode, go through episodes, calculate discounted return (until the end of episode) and average the returns of each state
MC Control: Exploring starts, start at a random place (all state-action pairs must be possible), follow policy. Update state-action pairs with discounted return (until the end) and average the returns. Then update policy by picking maximal action at state s.
MC Control: On policy episilon soft. Update state action pairs the same way as MC Prediction, then update policy by epsilon chance of picking any action, and 1-epsilon chance of picking maximal action. Perform next episdoe using this updated policy.
MC Control: Off policy, for when we cannot generate more data. Want to evaluate a target policy when data is generated using a behaviour policy (generally more exploratory). Uses the importance-sampling ratio, where the returns used in learning are scaled by the probability of the trajectory taken by b to be taken by pi. Then to compute the average, we either divide by the number of results in that state (called ordinary importance sampling) or by dividing by the sum of importance ratios (0 if its 0, called weighted importance sampling). Weighted is used more since it creates less variance.
Discounting Aware Importance Sampling: In cases with small discount values, only a certain number of time steps affect the return for the current time, but all of their importance ratios are multiplied into ours. Discounting aware Importance sampling treats discounting as a probability of early termination and scales the importance sampling ratios accordingly. No effect if discounting rate = 1.
Per-decision Importance Sampling: Tries to reduce variance even without discounting. Basically, the importance ratios of future steps shouldn't affect the reward for current step (causality), so we only scale rewards using the importance ratio at and before that time step. This only works for ordinary importance sampling so far, it is unknown if a version for weighted importance sampling converges to the true value.

TD Prediction: Update at each time step with V(S_t) += alpha * (R_{t+1} + gamma V(S_{t+1}) - V(S_t)), bootstraps on another estimate rather than waiting for actual rewards.
Sample updates vs Expected updates: MC and TD update using single samples (one state/state-action pair) instead of averaging over all the possibilities like DP.
TD Error: The difference between the current estimate V(S_t) and the better one V(S_{t+1}) + \gamma V(S_{t+1}), occurs a lot around reinforcement learning
MC finds a model that minimizes MSE on training set, whereas TD finds the MLE of the markov process.
TD Control On-Policy SARSA: for any control, we need to learn state-action pair values, and with TD, we need converge using the TD Error: Q(S_t, A_t) += alpha * TD Error. This requires the quintuple S_t, A_t, R_{t+1}, S_{t+1}, A_{t+1} to update, hence the name SARSA. Then we update policy with epsilon greedy/soft policies and continue.
TD Control Off-Policy Q-learning: Famous algorithm, updates using the greedy target policy and some exploratory behavioural policy. Q(S_t, A_t) += alpha (R_{t+1} + gamma * max Q(S_t, a) - Q(S_t, A_t)), this way, the learned policy Q directly models the optimal greedy action value function q*. This is considered an off policy control since we are learning a different policy (argmax) than the behavioural policy.
Expected Sarsa: updates using a weighted expectation over possible next moves the policy allows. This moves determistically in the direction that Sarsa moves in expectation. It is a generalization of Q learning as we can do it off-policy and just set pi to greedy and its exactly Q learning.

deep expected sarsa

q-learning and expected sarsa do not converge differently based on value of learning rate alpha, only sarsa does
and expected sarsa deterministically goes in the expected direction of sarsa

expected sarsa is a generalization of q-learning in that if the learned policy were the greedy one and the actoin picking one more exploratory, we would have q learning

Maximization bias, a lot of the time our learning algorithms take the max of the next state values, so we have a positive bias.
We can see that this could be due to the same experience contributing to deciding the maximal action, and deciding the value of said maximal action
Solve this by using 2 estimators, Q_1(a) and Q_2(a), which both try to estimate the true value q(a). We then use Q_1(a) to determine maximal action A^* = argmax_a Q_1(a), and the second to estimate its value Q_2(A^*), this is unbiased since E[Q_2(A^*)] = q(A^*). And we can repeat this with Q_1 by again choosing A^* = argmax_a Q_2(a) and Q_1(A^*).
This is called double learning

Afterstate learning
Afterstate value functions measure the value of the state after the agent has played their move.
Very useful if we know the initial dynamics of the game (i.e. we know the immediate effect of our moves)

MC is discounted reward from t to T
TD 1 step is reward + discounted value from t to t+1
TD 2 step is reward + gamma reward + gamma^2 value from t to t+2
TD n step is reward + ... gamma^{n-1} R_{t+n} + gamma^n V_{t+n-1} (S_{t+n})

So n steps acts as MC but is truncated after n steps and the remaining rewards are estimated by V_{t+n-1}
Since we need R_{t+n} and V_{t+n-1}, we need to store the previous values starting at t until t+n in order to perform the n step update
V_{t+n}(S_t) = V_{t+n-1}(S_t) + alpha [G_{t:t+n} - V_{t+n-1}(S_t)]
and all other states remain the same

Also note that we don't make any updates the first n-1 steps of the episode, these are replaced by an extra n-1 steps after reaching the termination step, with G_{t:t+n} replaced with G_t since we have no further values past T.
This n-step return uses value function V_{t+n-1} to account for values past R_{t+n}. An important property is its error reduction property, i.e.
max_s { E_\pi [G_{t:t+n} | S_t=s] - v_\pi(s) <= gamma^n max_s |V_{t+n-1} (s) - v_\pi(s) |
This allows us to show that all n-step TD methods converge to correct predictions under appropriate conditions.

n-step Sarsa
replace V(S) with Q(S,A)
We can also use n-step expected sarsa for faster convergence at a cost of some extra computation (replace last Q(S,A) with sum pi(A|S)Q(S,A))

