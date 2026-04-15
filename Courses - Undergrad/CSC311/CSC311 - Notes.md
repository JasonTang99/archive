---
course: "CSC311"
title: "CSC311 - Notes"
tags: [undergrad, notes]
---

CSC311

probability for the purpose of manipulating uncertainty, which happens a lot in data, dumb people are dumb
Sample space (ohm) is possible outcomes
Observations (omega) is points in the sample space
Events (E) are subsets of sample space

Bayes: P(A|B)P(B) = P(B|A)P(A)
Random variables: variables that are represent random outcomes
..____............___...____..........
..|...\........../...|..|..|..........
..|....\......../....|..|..|..........
..|.....\....../.....|..|..|..........
..|..|\..\..../../|..|..|..|..........
..|..|.\..\../../.|..|..|..|..........
..|..|..\..\/../..|..|..|..|________..
..|..|...\..../...|..|..|..........|..
..|__|....\__/....|__|..|__________|..

Random variables are iid if sampled from same distribution and mutually independent

Multivariate gaussian distribution
gaussian vector is a vector of gaussians

Given a iid random variable X on some distribution P(X|theta), assume P is gaussian dist
X_1, X_2, ... , X_n is our data
P(X1, X2, ... , Xn | theta) = prod_i=1^n p(x_i | theta)

Maximum Likelihood Estimation
theta_MLE = argmax_theta P(X_1, X_2, X_3 ... | theta)
= argmax prod_i=1^n P(X_i|theta) = argmax Sum_i=1^n Log(P(X_i|theta))

Decision Trees and Ensembles
Recursively spliting on different attributes, i.e. making a decision at any split point of the tree. I 2D it looks like spliting the space on lines parallel to the axes
Internal nodes decide by testing attributes, branching is determined by attribute values
Leaf nodes are the final classifications/regressions.
Each route from root to leaf defines a specific area in Rn

Training examples: (xi, ti)'s so the classification tree set the leaf area to the most common value ti that fits in the area
leaf values set it to the average ti

Learning Decision Trees, an NP Complete problem
We resort to a greedy heuristic, i.e. start with empty tree, split on the best attribute, and recurse on the subpartitions
When do we stop? if we done we get 100% train error since each training example would have its own leaf, i.e. overfitting
Loss is the misclassification loss L(R), accuracy gain is L(R) - (|R_1|L(R_1) - |R_2|L(R_2))/(|R_1|+|R_2|), so the difference between the original loss and the loss after spliting the region into 2
If all examples in leaf have the same class: good, low uncertainty
Each class has the same num of examples: bad, very uncertain

Entropy is measured as - Expected Value over X in p [log_2 p(X)]
Measured in bits as long as the log base is 2

Entropy of a Joint Distribution
H(X,Y) = -\sum _x\in X and y in Y [p(x,y) log_2 p(x,y)]

Entropy of a Conditional Distribution
H(|,Y=y) = -\sum_x\in X [p(x|Y=y) log_2 p(x|Y=y)]

Entropy of Expected Conditional Entropy:
H(X|Y) = \sum_y\in Y p(y) H(X|Y=y)
= -\sum_y\in Y and x\in X p(x,y) log_2 p(x|y)
= - expected value of (X,Y) in p(x,y) [log+2 p(X|Y)]


H is always non negative, since probability is [0,1] and log of that is always negative, and then its negated again in the equation so its non negative
H(X,Y) = H(X|Y) + H(Y) = H(Y|X) + H(X)
If independent from each other: H(X,Y) = H(Y)
But Y tells us everything about Y: H(Y,Y) = 0
By knowing X, we can only decrease the entropy of Y: H(Y|X) <= H(Y)

Information Gain
IG(Y|X) = H(Y) - H(Y|X), this is the information gain from Y due to X, aka the Mutual Information of X and Y

And this is the metric we use for deciding where to split

At each decision tree level, we must choose which variable to split and where to split it, chosen based on highest IG gain

Start with a simple greedy approach
Split based on most informative attribute and recurse on subpartitions
Possible termination: end if all examples in current subpartition are the same class (very optimistic), number of levels, or number or example in each subpartition

So basically, pick a variable, split by it and calculate IG gain

Trees are very easily interpreble, since they are based on classifying on variables, and not too deep so its easy to understand and generalizes well.

For regression, use squared loss rather than IG

Advantages over KNN:
- Good with discrete atrributes
- Easily deals with missing values
- Robust to scale of inputs
- Fast at test
- Interpretable

0-1 Loss for classification: loss of 0 for correct class, loss of 1 for wrong class, average over training and test sets
Mean Squared Error Loss: L(y,t) = 1/2 (y-t)^2

Bias Variance Decomposition:
Suppose training set has N pairs of (xi, ti), assume iid.
Let p_train denote the assumed distribution over training sets
We construct a classifier based on the dataset h_D
We pick a point in the dataset and compute the prediction h_D(x) = y



Tensor: array of nums, 0D scalar, 1D vector, 2D matrix
Matrix Transpose: Flip rows with columns
(AB)^T = B^T A^T
Dot Product: C = AB, rows by cols
Identidy Matrix: I_n means nxn matrix with diagonals of 1's

If m < n: underdetermined
if m = n: unqiue solution, Ax = b then X = A^-1 b
Full rank: linearly independent matrix

Norm: p: v in V, [0, inf), measures how large a vector
Semi Norm: allowed to assign 0 to non zero vector
||x||_2 = \sqrt(x1^2 + x2^2 + x3^2 + ... + xn^2), this is L2 norm which is euclidean distance
L1 norm is total absolute loss
Max norm is infinite norm, i.e. max element in array

Orthogonal Matrices
Square matrix where rows and cols are orthogonal (dot product is 0) and unit vectors

Trace is the sum diagonals
Angle between vectors: cosine law: a^Tb = ||a||||b||cos(a_b)

Projection
L = {cv, c\in R}, so its a line along vector v
proj = cv and (x-cv)v = 0, so xv-cvv = 0, c=xv/||v||^2
a_1 = ab is the orthogonal proj of a onto b, where
a_1 = ||a||cos theta = ab_hat = a b/||b||

Bagging
Suppose we could sample m independent train sets {D_i}^m_(i=1) from p_dataset
We could then learn a predictor h_i = h_D, based on each one, and then take the average of h = 1/m sum_(i=1)^m h_i
How does this affect the terms of the expected loss?

So far, we have the procedures for learning: KNN, decision trees, bagging, random forests

Supervised Learning, we have an output denoted by target, we have input features x, and want to learn f: X->T, such that t approx y = f(x), trained based on D
Linear Regression, we have linear functions of the inputs x to make predictions y of target t, y is the prediction, w is weights, b is bias (the parameters). In situations with more than 1 feature, the y function is a hyperplane and is still linear
We train this by minimizing loss over all samples, loss is the outcome of a function applied to the residual (y - t), usually 1/2 (y-t)^2
Design Matrix X with one row per training example, and all the targets are in a target vector t. Then we have:
Xw + b1 = rows of (w^Tx(1) + b) = y(1) = y vector, then compare it to target t
Our X is n*D matrix, w is D*1, b is scalar, so y is size n

We can remove the bias vector by adding a column of 1's to the left, and then add a b at the top of the weights, then we just have Xw = y
Partial Derivative of the Loss with respect to wj = (y-t)xj
Partial Derivative of the Loss with respect to bj = y-t

Partial Derivatives of the Cost w.r.t. wj = average of (y-t)xj over j
Partial Derivatives of the Cost w.r.t. bj = average of y-t over j
The minimum cost occurs when these derivatives are zero, so if they aren't zero we can optimize it

In a non linear situation, we apply a feature mapping phi(x), where all the x's are turned into a polynomial value and we linearly regress over it up to degree M.
But too many M's can overfit the training data.
As M increases, the magnitude of coefficients gets larger. We can control this by adding the cost of regularization.
L2 Regularization, we add a cost of L2 Norm squared on our weights multipled by how much we want to penalize this. Then our algo must optimize on both the correctness on the training data, and the size of the weights.
L1 Regularization, we add a cost of our absolute weights, which encourages our weights to be exactly zero

Optimization
Minimize or Maximize some quantity, applys to a fuckton of situations
Find theta* = argmin_theta f(theta), where theta is the parameter, and f is the funtion we want to minimize
f(x, w, b) = wx+b
f_theta(x) is the same function technically, where theta = [w b] and we want to optimize it over this
Do a partial derivative with respect to theta
Gradient_theta f_theta(x) = [deltaf/deltatheta1 deltaf/deltatheta2 ... ]^T
Hessisn_theta f_theta(x) = hessian matrix

There is a difference between calculating the gradient analytically and feeding in a sample point, versus feeding in a sample point and calculating the gradient there (Where we look locally and determine the slope with respect to the parameters)

Best method of solving the optimization depends wildly on our assumptions:
theta discrete or continuous?
What constraints are on theta
Is theta well behaved? linear, differentiable

In ML, we have some data (x,y), we want to minimize P(y|x, theta), equivalently we can minimize -log P(y|x,theta)
We need the log to simplify the derivative

We know that the gradient must be zero at the minimum
Steps are:
Calculate the gradient, negate it and apply a scalar learning rate. Add this to parameters.
Want to pick a learning rate that is small enough to not overstep the optimum, but large enough to converge quickly

Gradient Descent with Momentum:
We compute everything the same, and then add a scalar multiple [0,1) of the previous update

Checkgrad
When implementing the gradient computation, it is difficult to know if our implementation of f and gradient f is correct
We use finite differences approximation to the fradient to help:
deltaf/deltathetai = f((theta1, ... , thetai + epsilon, ... , thetan)) - f((theta1, ... , thetai - epsilon, ... , thetan)) / 2epsilon
We don't use this since we need to compute f twice per parameter.

Stochastic Gradient Descent (SGD)
Subsample a small amount of data, and use that to estimate the gradient. Noisy but fast.
This is how to optimize large datasets, because similar data gives similar gradients.
Divide the log likelihood estimate by mini batchs

Convexity
function f if convex if for any 2 points theta1 theta2 and any t in [0,1]
Very simple to compute gradients, and any local min is global min

Cross Validation
Random subsample into k chunks. One of these is the test chunk, and then train on the k-1 other chunks. Get the score for the test results.
Several variantions of this.
Expensive to train for larger sets


Milticlass Classification: obvious
D input dimensions, K output dimensions
So we have a weight matrix of size KxD, and a K dimensional vector of bias
z = Wx + b
z is not prediction, we need to throw it through a softmax like function to ouput probabilities
y_k = softmax(z1, ... , zk) = e^zk / sum_k e^zk
z is called the logits

If one of zk is very large, then it acts like a argmax
K=2 is not exactly the same as logistic, but they are one to one

Loss = -t^T(log y), cross entropy loss

Neural Nets
y = activation(wx+b)
the outputs of one layer is the input for the next
DAG, seperated into layers, fully connected between layers
This is known as a feedforward neural network

Some activations:
Identity: y = z
ReLU: y = max(0, z)
Soft ReLU
Hard Threshold
Logistic
Tanh

Multilayer Feed Forward NN with nonlinear activation functions are universal function approximators, so can estimate it arbitrarily well
Universality is cool but we don't like overfitting

Backpropagation
Gradient Descent: Weight space for multilayer NN, one per weight and bias per layer
Get Cost function between output and targets for loss L
calculate gradient of cost dJ/dw, this is the average of dL/dw over all training samples
We want dL/dw and dL/db
\Bar{y} = dL/dy just new notation


Alternative to 0-1 Loss, Hinge Loss is the max of 0 and 1-zt
Support Vector MAchines use an L2 regularizer with hinge loss

SVM
Uses vectors to seperate the 2 classes, need to find the optimal line

Weighted Training Set
Misclassification rate weighs the weight of each guess equally (1/N)
We want to reweight with a function, i.e. some guesses are more important to get correct than others

Weak Learner
Slightly better than just chance. i.e. predicts right one 0.51 probability.
Consider simple half space

Adaboost
Train classifiers sequentially, assign higher weights to misclassified points
1. Reweight wrong ones
2. Train new weak classifier on these weighted samples
3. Add weak classifier to ensemble, which is our final classifier

If each of our Gamma's can do gamma better than random. then our loss of the output grows at least as fast as exp(-2y^2T)

Additive Models are when we take a positive linear combination of all the ensemble models

Unsupervised Learning PCA
We want low dimensional representation of our data, helpful for computation, generalization and visualization
Given dataset with mean over features mu, we want a k dimensional subspace in R^D, S, that we can project every vector x onto (point closest to x on S)
Projection x on S = proj s (x)
Recall x^T u = ||x||||u||cos theta = ||x|| cos theta since u is the unit vector
x^Tu * u = magnitude * direction

Since S is not 1 dimensional line, we have a basis of K vectors u1, ... , uk such that every y in S can be written as a linear combination of u's
Proj s (x) = \sum^k_{i=1} z_i u_i

PCA Steps:
1. Center data, or at least keep track of the mean
2. Project the data onto our subspace
3. Add the mean back

x_projected = mu + Proj_s (x-u) = u + sum z_k u_k
where z_k = u_k^T(x-mu)
So U is a matrix with u (the orthonormal basis for S), such that UU^T is the projector matrix onto S, x_projected = mu + UU^T(x-mu)

We want these projections to be close to the originals

We can use PCA for preprocessing, then apply classifier to the latent representation, saves an incredible amount on time and space

Autoencodes are a feed forward NN who want's to take in x and output x
We add a bottleneck layer where the diension is far smaller, this represents our most important latent features
W1 is encoder, W2 is decoder, we can see that by setting W1=U^T and W2=U, we have our best possible K dimensional subspace is the PCA subspace
Deeper Autoencoders are able to project the data onto a non linear manifold

K means Objective
Find cluster centers {m_k} k=1 to K
and assignments {r^(n)} n=1 to N
to minimize the Squared erros of data points to their assigned centers
Each data point belongs into one cluster, minimize the distance. NP hard, just went over it in 373
Where cluster assignments are one hot

We can use this in RGB images to get super pixels

We know this Algo reduces the cost at each iteration
Everytime we reassign points to a closer mean, the error reduces
Everytime we move cluster centers to the means, error reduces

If assignments don't change, then we have converged to a local min
Since smallest value of J is 0 and it always reduces, we know it converges

Soft K means
Points partially belong to centers
Softmax like in nature

Gaussian Mixture Model
assumes data is generated from several gaussian distributions and try to cluster based on that

Expectation Maximization
E-step: compute posterior probs, how much do we think a cluster is responsible for a point
M-step: assume rk fixed, change parameters of gaussians to maximize probability they generate they points they contain

PCA approximates X = ZU^T, same as X^T = UZ^T
- We approximate the NxD matrix using the product of 2 much smaller U Dxk (principle components) and Z^T kxN matrices
And we want to reconstruct the minimization forbenius error

SVD Singular Value Decomposition
X is NxD matric, we can factorize
X = QSU^T
Q is NxD matrix with orthonormal columns, U is also DxD orthonormal
S is DxD with non negative values (eigenvalues) on the diagonal

Optimal PCA subspace is spanned by the top K eigenvectors
Eigendecomposition of Sigma is U Lambda U^T
So svd of X gives QSU^T = ZU^T
Basically PCA is equal to SVD that finds the eigenvectors that we care for

Collaborative Filtering
Unsupervised method of finding patterns in observed behaviour
Fill in missing data with this method, measure error on test set with masked data
RMSE and MAE are common erros
KNN within closest users is common, distance metrics can be cosine similarity, pearson correlation, inverse euclidean distance
These all assume complete vectors
We could also use matrix factorization that predicts well on known data and hope to god it works on unseend data

Fair Representatives
Enforce a Fairness Constraint, where for each center k, we ensure the difference of average probabilities between majority and minority groups is small

Final Review
Mostly stuff after the midterm


