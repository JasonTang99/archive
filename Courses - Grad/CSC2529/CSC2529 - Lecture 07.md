---
course: "CSC2529"
title: "CSC2529 - Lecture 07"
tags: [grad, lecture]
---

Bayesian View of Inverse Problem
Wiener deconv works for moderate noise
Bayesian network incorporates randomness in the form of representing everything as a normal distribution
Uses bayesian optimization over bayes rule
Posterior is ~ Likelihood * prior
Allows for us to define a prior
Maximum a Posterior objective
Increases data fidelity and regularizes based on a prior

If we know it should be blurry, we can regularize on minimal second order derivative prior
For sparsity, we have the l1 norm to promote it (useful for starmaps)
For natural images, TV (total variation) loss: tend to have sparse gradients
Isotropic term: penalizes grad in each direction equally
Anisotropic: prefers axis aligned gradients

How to solve inverse problem?
Simple adam optimizer application might not work as well as others, could also get stuck in local minimum

ADMM
Split into 2 parts, have a slack term that forces x to be constrainted in some way
Usually use lagranian to solve
Optimal if all gradients are 0, implies that the constraint is enforced and that x,z gradients in the f(x) + g(x) are aligned with those in Kx-z (the constraint)
Lagrange multiplier allows for us to flip signs and ignore magnitude differences

Augmented Lagragian
Adds in a quadratic penalty term on Kx-z
Improves convergence properties
Can use scaled dual form to simplify algebra a little bit
Repeat updates until converged

proximal operator: argmin_x f(x) + 1/2 ||x-v||_2^2
Common issue in optimization, many popular priors have known priors.
Check course notes for more
Can compute x solutions to proximals using efficient FFTs and element-wise mults/divs

Can also plug in any denoiser, then we can ignore D, and plugs and plays well

Compressive Imaging
Single Pixel imaging
DMD is a mirror that allows for different projections from the same scene, changes each time
Basically element wise mult then sum each DMD
Solve ADMM problem again
Underdetermined cause otherwise we can do each pixel every time
Least Norm Solution, minimize L2 norm but subject to Ax=b, not very good solutions

Half Quadratic Splitter (HQS)
A different flavor of ADMM
Doesn't do augmented lagranian, incorporates constraint into loss through a simple penalty term
Simpler, but more sensitive to penalty term (technically should be infinite)

Compressive Medical Imaging
X-ray: faster scans, less radiation
Computer Tomography (CT scan): 1D projection, produce 2D slice or even better 3D

Compressive Hyperspectral Imaging
CASSI: captures a bunch of color filtered images? Goes through a coded aperature and a dispersive prism
Reconstruct hyperspectral cube (x, y, wavelength) from this information

