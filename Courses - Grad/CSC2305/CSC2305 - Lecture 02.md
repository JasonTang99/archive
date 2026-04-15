---
course: "CSC2305"
title: "CSC2305 - Lecture 02"
tags: [grad, lecture]
---

Jan 12

The x+tp is the remainder of the function, with some unknown t in (0,1)
f(x+p) = f(x) + f'(x)p + f''(x+tp)p^2 / 2
= f(x) + ... + f^(k) (x) p^k / k! + remainder (x+tp term)
with the last term in O(p^2)

Taylors Theorem
Suppose f: Rn -> R, and f in C1, and p in Rn (search direction)
Then,
f(x+p) = f(x) + grad f(x + tp)^T p, for some t in (0,1)

Similarly, for f in C2
f(x+p) = f(x) + grad f(x)^T p + 1/2 p^T hess f(x + tp) p, for some t in (0,1)

Also
grad f(x+p) = grad f(x) + int_0^1 hess f(x + tp) p dt


Line search
min_{a > 0} f(x_k + a p_k)
Reduces dimensionality

Trust region
min_p m_k(x_k + p)
where m_k is a model function
where x_k + p is in the trust region, i.e. where m_k ~= f
Makes it slightly easier since m_k is a easy function to work with, usually a quadratic

m_k (x_k + p) = f_k + p^T grad f_k + 1/2 p^T B_k p
Where B_k approximates hessian of f_k (since it is nxn and dimensions explode)

Direction depends on the trust region size, and also determines step size.


Search directions for Line Search
Obvious choice is gradient descent, -grad f_k
f(x_k + ap) = f(x_k) + a p^T grad_f_k + 1/2 a^2 p^T hess f(x_k + tp) p

derive w.r.t. alpha, set to zero
= p^T grad f_k

Min_p p^T grad f_k, where ||p|| = 1
p = -grad f_k / ||grad f_k||

Sidebar
x^t y = ||x|| ||y|| cos theta

p^T grad f_k = ||p|| ||grad f_k|| cos theta

This is steepness descent, almost unusably slow in practice

We can also guarantee decrease by small alpha (terminating a^2+ terms), and just need alpha p^T grad f_k to be negative
i.e. just need p^T grad f_k < 0


Newton Direction
f(x_k + p) ~= f_k + p^T grad f_k + 1/2 p^T hess f_k p + O(||p||^3) (ignore higher terms)

m_k(p) = f_k + p^T grad f_k + 1/2 p^T hess f_k p

the hessian determines if its a saddle point, a local min, or local max

grad w.r.t. p
grad m_k(p) = grad f_k + hess f_k p
set zero
grad f_k + hess f_k p = 0

p = -(hess f_k)^{-1} grad f_k

Only useful if m_k ~= f

Could send us to random numbers if our approximation is bad

Not an issue if hess is PD

Benefits of newton
the only remaining error in the gradient is grad O(||p||^3) = O(||p||^2)
basically converges quadratically

Almost like trust region
We could do something more like line search after we find p through newton


Stronger
If hess PD and p_k is newton direction
grad f_k^T p_k = -p_k hess f_k p_k <= - sigma_k ||p_k||^2 < 0
So descending

Quasi Newton methods only really need the grad f_k is correct, the hess f_k can be somewhat wrong


grad f(x + p) = grad f(x) + int_0^1 hess f(x+tp) p dt
add and sub hess p
= grad f(x) + hess f(x) p + int_0^1 (hess f(x+tp) - hess f(x)) p dt

if f in C2,
grad f_k+1 - grad f_k = hess f_k p + o(||p||) = hess f_k (x_k+1 - x_k) + o(||p||)
last term goes to 0 if p is small change
Basically, gradient changes similarly to hessian


Line search
x_k+1 = x_k + a_k p_k, alpha > 0
Pick descent p_k s.t. p_k^T grad f_k < 0
Pick a s.t. minimize f(x_k + ap_k)
Too expensive to minimize, maybe can use heuristics to guarantee something more efficiently


