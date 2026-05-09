---
course: "CSC2305"
title: "CSC2305 - Lecture 01"
tags: [grad, lecture]
---

Jan 10

75% homework in matlab/python
25% final project (solo)

Optimization
Examples, chemical reactions, flight maps w crews, financial portfolios, airfoils
Optimizing continuous variables

objective F(x)
x are variables/unknowns in R^n
constraints (restrictions on x)

min_{x in Rn} f(x) subject to
c_i(x) = 0, i in Sigma (some integers)
c_i(x) >= 0, i in I (some integers)

equality and inequality constraints

Could also have integer programming and mixed integer programming (some integers, some reals)
Basis of these lie in continuous optimization, exploits the smoothness of f

Relaxation: rephrase difficult problems, try to solve them in a heirarchy

Linear programming: f, c_i all linear, not difficult in low dimension, but very applicable in high dimensions (flight plans)
Nonlinear programming are more common in sciences

Global vs Local
If f, c_i are convex, then local solution is global
it is possible to show that local minimum in restricted space is also global minimum

Stochastic vs Deterministic
e.g. in a business setting the f(x) could be slightly random, and other contraints could appears/change, e.g. stormy weather

S sub Rn is convex if for x, y in S, the line alpha x + (1-alpha) y is contrained within the set, for all alpha in [0,1]
f is convex if domain S is convex and if for x, y in S, f(ax + (1-a)y) <= af(x) + (1-a)f(y)

Polyhedron is any set in Rn limited by linear contraints (equality and inequality)

Common types of convex f
f(x) = c^Tx + alpha (vectors)
f(x) = x^T H x
where H is positive semidefinite (output is >= 0?)

Unconstrainted optimization
min f(x), x in Rn
f:Rn->R is smooth

f(x*) <= f(x)
global: x in Rn
local: x in N (open set containing x*)

Taylors theorem
Decompose
f: Rn -> R, f in C^1
then for x, p in Rn
f(x+p) = f(x) + delta f (x + tp)^T p, for some t in (0, 1)
similarly
f(x+p) = f(x) + grad f(x)^T p + 1/2 p^T grad^2 f(x) p + O(||p||^3)

in 1D
(f(x+p) - f(x)) / p = f'(x+tp)

Extension
if f in C2, grad f(x+p) = grad f(x) + int_0^1 grad^2 f(x+tp)p dt

Thm first order necessary condition
If f in C1, and x^* is a local minimizer of f, then grad f(x^*) = 0
Proof (counter)
assume grad f(x*) != 0
let p = - grad f(x*)

p^T grad f(x*) = - ||grad f(x*)||^2 < 0
by taylors
f(x&* + tp) = f(x*) + tp^T grad f(x* + cp), where c in (0, t), with t > 0

if t is sufficiently small, and the second term is negative, so then the local minimizer is violated


Second order necessary conditions
suppose x&* is local minimizer of f
Suppose f in C2, then grad f(x*) = 0 and hessian of f(x*) is PSD (x!=0 => output >= 0)

know grad f(x*) = 0
proof by contra
suppose hessian is not PSD, i.e. exists vector p s.t. p^T grad^2 f(x*) p < 0
thus, for small enough t > 0, p^T grad^2 f(x* + cp) p < 0 for c in (0, t)

by taylors
f(x* + tp) = f(x*) + tp^T grad f(x*) (goes to 0) + 1/2 t^2 p^T grad^2 f(x* + cp) p for some c in (0,t)
last term is shown to be < 0 so not local minimum


2nd order Sufficient condition
f in C2, and that grad f(x*) = 0 and hessian is PD
then, x* is a strict local minimum of f (i.e. no equality)

Proof
know that p^T hess p > 0 for all p, and for p in N around x*,
p^T hess p >= f > 0
by continuity,
p^T hess f(x* + tp)p > 0 for all f and t sufficiently small

Convexity
f is convex, and f in C1, then all stationary points are global mins

Proof for global = local min (contra)
take smaller point z, draw line from x to z, then points in neighborhood of x (local min) smaller

Second
Suppose x* and z is not global min,
grad f(x*)^T (z-x*) = d/dlambda f(x* + lambda(z-x*)) | lambda = 0
= lim_lambda->0 f(lambda z + (1-lambda) x*) - f(x*)   / lambda
<= lim lambda f(z) + (1-lambda) f(x*) - f(x*)    / lmabda
< f(z) - f(x*) < 0

i.e. if x* is not a local minimum, then it is not stationary


Algorithms covered
exploits smoothness and continuity
Starting points x_0 -> ... -> x* through a sequence of x_k
where x_{k+1} = f({x_0, ..., x_k})
Expect that x_k decreases at some point

2 ways of moving (line search, trust region)










