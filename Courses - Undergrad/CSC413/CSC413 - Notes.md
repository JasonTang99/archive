---
course: "CSC413"
title: "CSC413 - Notes"
tags: [undergrad, notes]
---

Neural Nets

Logistic Regression: squish into [0,1] with sigmoid
Log linear is linear z = w^Tx + b, with sigmoid activation

Multilayer Perceptrons
Directed Acyclic Graph: Feedforward neural network
Recurrent neural network loops
Fully connected layer: all input units are connected to all outputs

Midterm Feb 14 6-8pm

Backprop
Find Topological ordering: v1, ..., vn
derivative of vn = 1
derivative of vi = \sum_{j in children_i} d v_j / d v_i derivative of v_j
Sum up affects on the resulting loss

Backwards pass twice as long due to need to compute affect of weights on output


Automatic differentiation
Engineers have to design computational graph and run the forward pass
The backward pass is creating derivatives through autodiff
This is not finite difference (takes 2 forward passes for each pertubation, number of pertubations is large)
Inspects the forward pass and creates a sequence of primitive operations (for which we know the derivatives of)

Jacobian is matrix of partial derivatives
J = dy / dx = [a_ij] derivative of y_i w.r.t. x_j
Backprop
\bar{x} = \bar{y}^T J
To get a column vector, we have
\bar{x} = J^T \bar{y}

Elementwise operation is a diagonal of the partial derivatives on the diagonal and zeros on the sizes

Backprop can be thought of as an aggregation of VJP's from its children, then propogate that to your parent when its your turn

Generative Approach:
Build p(s), a prior, which gives how likely a sentence is
Build p(a|s), likelihood of sentence s leading to the acoustic sound a

Then Bayes Rule to get: p(s | a) = p(s)p(a|s) / \sum_s' p(s')p(a|s')
Bottom is the same for each so leave it out and normalize later
Want our model to maximize these likelihoods
Also the same as maximizing log likelihood (nice cause sum instead of product)

Chain rule:
p(sentence) = p(w1, ..., w_r) = p(w1) p(w2|w1) ... p(wr | wr-1, ... w1)
Markov Assumption
If we only consider the nearest n words, this model is called memoryless

Finding the conditional probability table
Empirical distribution
p(wn | w1, w2 ,...) = count (w1, w2, ..., wn) / count (w1, w2, ..., wn-1)
Called n-grams where n is the number of words before the word

Issue that comes up with this is sparsity, wow its 401 all over again
Want some sweet sweet interpolation in between these sparsely spread entries

Bengio's Neural LM
Take words, find word embedding, push through hidden layer, concat with word embeddings (skip layer connections) and again hidden layer into the next word

When word embeddings are normalized, then dot product is same as cosine distance

GloVe embeddings use PCA like methods to simplify and optimize the word embeddings through matrix factorizations

Hessian Matrix
Matrix of second derivatives of loss with respect to the learnable parameters weights and bias

Second order Taylor Approximation around point theta_0
Use it to find a critical point where gradient is zero

Lots of important features of optimization landscape can be characterised by the eigenvalues of H
Since H is symmetric, it only has real eigenvalues and has an othogonal basis of eigenvectors
Spectral Decomposition: H = Q \Lambda Q^T

A is positive definite if v^T A v > 0 for all nonzero v (curves upwards in all directions
Positive semidefinite is v^T A v >= 0 (Flat or up in all directions)

Convex
f(avg) <= avg(f)

Function is smooth if can be differentiated twice
Smooth function is convex iff H is positive semidefinite everywhere
Univariate function is convex iff second derivative is nonnegative

We can show squared error (1/2 (y-t)^2) => y-t => 1
logistic cross entropy and softmax cross entropy are conver by second derivatives

Adding convex functions are still convex
If a function is convex, any local minimum is also a global minimum
For gradient descent, if we find 1 we are done

Neural Networks can be shown to be nonconvex because of permutation symmetries
For a zero loss network, we can see that by weighting the weights input weights of 1 layer and accordingly adjusting the output weights to produce the same output
so 2 local mins at different places, and average point between these 2 is likely not optimal
There are K! permutation of hidden units in a given layer, if we average all the weights, we get a network with all the same function
By convexity, this would be much better than the other ones, which is impossible

Saddle point is where derivative is zero but some directions slope up while others slope downwards
If we're exactly on the saddle, we're stuck, otherwise we can keep going

Long, narrow, ravine
Long time spent oscillating between sides of cliffs

Consider a convex quadratic objective J(theta) = 1/2 theta^T A theta (A is PSD matrix of weight coefficients)
Gradient Descent update
theta_k+1 = theta_k - alpha A theta_k = (I-alpha A) theta_k
So theta_k = (I-alpha A)^k theta_0

A is the hessian (basically)

Let A = Q \Lambda Q^T be spectral decomposition of A
(I - alpha A)^k theta_0 = (I - alpha Q Lambda Q^T)^k theta_0
= [Q(I - a Lambda)Q^T]^k theta_0
= Q(I - a Lambda)^k Q^T theta_0

We can surround I with Q and Q^T since Q is an orthonormal eigenbasis
If 0 < alpha lambda_i <= 1 decays to 0 at a rate that depends on alpha lambda_i
1 < alpha lambda_i <= 2 oscillates
2 < alpha lambda_i diverges

This gives us some intuition on how to choose learning rate
We need to choose learning rate alpha < 2 / lambda_max, to ensure non divergence

Also bounds it with alpha lambda_i < 2 lambda_i / lambda_max
So smallest eigenvalue is crippled by the limit set by the largest eigenvalue

This can be generalized to non zero centered by doing the second order taylor

The effect of this ill conditioned curvature can be alleviated by normalizing the data before training

Momentum is a way to keep an influence of the current update parameter and add a weight of it to the new parameter
Dampening should be slightly less than 1 so that it eventually slows down (similar to if theres no friction)
If gradient is constant, terminal velocity is - alpha / 1 - mu * gradient

RMSprop rescales each coordinate of gradient ot have norm 1 on average
Adam is RMSprop + momentum

SGD: random minibatch and make update based on its gradient
Moves down the total gradient in expectation
Larger minibatchs have smaller variance

For incorrect gradients: use finite differences
For local optima: random restarts
For symmetries: init W randomly
Slow progress: increase learning rate and momentum
Instability (increasing cost): decrease learning rate
Oscillation: decrease rate and increase batch size
Fluctuations: decay learning rate, iterate averagving
Dead/Saturated unit: init scale of W, relu
Ill-conditioning:

In fully connected, each hidden looks at whole image, so its hard to get low level features

If we consider derivative of L wrt x, we can interprete the model or ttry to break the model


Generalization
Want best validation performance
Overfitting when parameters get too large or validation performance increases and then starts decreasing

Bag of Tricks
Data augmentation
Reduce number of parameters
Weight decay
Early Stopping
Ensembles
Stochastic Regularization (Dropout)

Data Augmentation:
Translation, flip, rotate, shear, noise, warping, etc.
Only do to training, not to test

Parameter Reduction:
Adding smaller bottleneck layers decreases connections between layers

Weight Decay:
Small weights are less likely to be overfitting ones
We already use regularization cost to weight the weights
SGD becomes w = (1 - alpha lambda)w - alpha bar(w)
Larger weights also make the input more sensitive to noise

Early Stopping:
Training loss will likely always go down until convegence, but it is better to stop training once validation loss starts going up

Ensembles:
If convex, average of a bunch of predictions is probably better

Stochastic Regularization:
Kinda like training an ensemble of 2^D architectures with shared weights
Need to factor all weights by 1-rho at test time, e.g. if we drop inputs half the time, the neuron compensates by scaling output by 2
Batch norm also introduces stochastity


Recurrent NN

Vanishing, Exploding gradients
Consider f(x) = 3.5x(1-x)
Nesting copies of this function creates gradients that have high and low gradients
Gradient Clipping: clip gradient by normalizing it if it is large enough (larger than learning rate), this forces a limit to how far a cliff can force you to move
LSTM: have states and that keep track of it
Use linear skip connections to pass info through a network, in conv nets called a residual block (layers add a residual to the original info instead of replacing it)

Attention and Transformers

Slide 24
Scale unnormalized attention in order to alleviate gradient vanishing/exploding
Different Keys and Values
Context = attention(query, key, value)
key is like word embedding, value represents sentence structure or like syntax
Transformers use self attention, where we attend to the hidden state of the previous time step
Positional Encoding: Want to give model some idea of when the information is
Add positional informtion of a input token in the sequence into the input embeddings
Use sin and cos to do this

Computational Complexity
Cost: number of connections, number of time steps, number of sequential operations (cannot be parrellized)
Maximum path length: shortest path from first encoder input to last decoder output (how easy the model can remeber the input)

For a standard d layer RNN with k hidden units on sequence of time t
We have total of tk^2 d connections, need to store tkd hidden units during train (for backprop), and kd hidden units for test time
Can compute diagonals in parallel
For attention, the max path length becomes constant

