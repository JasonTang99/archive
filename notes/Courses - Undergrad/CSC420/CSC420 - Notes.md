---
course: "CSC420"
title: "CSC420 - Notes"
tags: [undergrad, notes]
---

Fourier Transforms
Sinusoids are like Acos(omega t - phi)
Amplitue, frequency, and phase
Vectors can be decomposed into a linear combination of basis vectors
Under this vector space, we have addition, constant multiplication, associativy, etc.
Sometimes also has dot products
Trivial for any R^n, basises can be made of n elementary vectors

dot product of <f(t), g(t)> over an interval [a, b] is int_a^b f(t)g(t)dt

Can write any function out of a sum of sinusoids
Let f(t) be a periodic function with period T
f(t) = a_0 / 2 + sum_k=1^infty a_k cos(2pi kt/T) + sum_k=1^infty b_k sin(2pi kt/T)

a_k = 2/T int_0^T f(t) cos(2pi kt/T) dt
b_k = 2/T int_0^T f(t) sin(2pi kt/T) dt
f(t) = a_0/2 + sum A_k cos(2pi kt/T - phi)

For more general functions
F(omega) = int f(t) e^-{i omega t} dt

Greyscale images store luminosity and only use 1 channel
Usually values are 8-bit [0, 255], sometimes even 16 or 32 bit images
Sometimes normalized to [0, 1] range for easier convergence
By adding a constant its brighter, but we need to care for overflow and maxed out images

68.2, 95.5, 99.7 rule
Central Limit theorem, for any distributions X1, X2, ... and add up all of them, its approximately normal
Gaussians can be infinitely supported, but the discrete filters use finite kernels based on parameters sigma (no mu coz 0)
Smoothing removes high frequency points

Flattened f = F(:), T_ij = window of size 2k+1 x 2k+1 centered on i,j, t_ij = T_ij(:)
G(i,j) (cross correlation) = f dot t_ij
Can also normalize it based on magnitudes of ||f|| and ||t_ij||

Convolution is F(u,v) * I(i-u, j-v)
Basically flipped in 2 dimensions
Gaussian stays the same
Convolution is commutative, associative, distributive, and associative with scalars

Fourier transform of f conv g is equal to Fourier(f) dot Fourier(g)

If filter is KxK, a conv takes K^2 operations per pixel
In case of seperable filter, can do 1 pass of horizontal and another of vertical, meaning 2K
F = vh^T
vh^T = v conv h^T only if v is x by 1 and h is x by 1

Gaussian is seperable
Seperable iff
F = vh^T, where v and h are k by 1
Rank v = 1 and rank h = 1 so seperable if rank F = 1

Singular Value Decomposition
A_mxn = U_mxm Sigma_mxn V_nxn
In the case of rank 1, we have 1 singular value, and sqrt(sigma_1) u_1 and sqrt(sigma_1) v_1 are the vertical and horizontal filters

Edge detection
Maps image to set of curves, more compact than pixles
Edges are invariant to luminosity
Since discrete, just have f[x+1, y] - f[x,y]
filter is [-1, 1]

Prewitt: [-1, 0, -1]
Sobel: [1, 2, 1] [1, 0, 1]
Smooths
Roberts: detects diagonal images

Gradient direction (orientation of edge normal) is given by theta = tan^-1 (delta f/delta y / delta f / delta x)
Edge strength given by L2 norm of dy dx

Can combine gaussian and edge detector filter through convolutional association in order to have a filter that does both

Canny edge detection
Makes binary connected image with thin edges
Filters image with derivative of gaussian
Finds magnitude and orientation of gradient
Non-maximal suppresion
- Along the edge normal, keep only the maximal values (check pixels in both directions) to thin out the edges (non maxima are zeroed)
Linking and thresholding (hysteresis): 2 pass filter, low and high threshold.
High to find where edges start. Then low to find where weak edges continue along the tangent of the high threshold lines


Image Pyramid
Can drop every other row/col to downscale images, looks terrible
Subsampling at a too low frequency can mistake the original frequency
Nyquist rate is the minimum rate
Find highest frequency via fourier transform, sample at double that rate
(a, b) = rcos(theta) + r sin(theta)i = r(cos theta + sin theta i)
= r e^{theta i}

g(x) = 1/sigma sqrt(2 pi) * e^{-x^2 / 2sigma^2}
G(x) = sqrt(pi/a) e^{-pi^2k^2/a} = e^{-pi^2k^2 2sigma^2}
Since G(x) is always negative, a bigger sigma makes the maximum frequency smaller
So to iteratively subsample an image, just first gaussian it
makes it less noisy

Upsampling
Can just copy each pixel an x number of times, shitty
Linear interpolation is another choice between the pixels
Cubic as well

Interpolation by convolution
spread pixels and enter zeros inbetween
Consider a gaussian like filter and convolve it over the spread out image

Nyquist Shannon Theorem
Sampling Frequency > 2 * highest frequency component
Blur the image with a gaussian, to cut out all the high frequencies
In the simplest form, without constants, the gaussian formula is:
f(x) = exp{-ax^2}
the fourier is
F(f(x)) = int exp{-ax^2} exp{-2pi i k x} dx
Variable in the frequency domain is represented by k, so this is just
= F(f(x))(k)
= int exp{-ax^2} (cos(2pi i k x) - isin(theta 2 pi i k x))
by the polar coordinate thingy above
Since sin is odd f(-x) = -f(x), the integral from -infty to infty gives 0 since everything is equalled out
Since cos is even f(-x) = f(x)

= int exp{-ax^2} cos(2pi k x) dx
= sqrt(pi/a) exp{-pi^2 k^2 / a)

So convolving gaussian and Image is multipling the fouriers
g(x) conv I(x) <=> G(k)F(I(x))

G(k) = sqrt(pi/a) exp{-pi^2 k^2 / a)
If we look at a real gaussian
g(x) = 1/(sigma sqrt(2pi)) exp{-x^2/2sigma^2}
So a = 1/2sigma^2
G(k) = 1/(sigma sqrt(2pi)) sqrt(pi 2 sigma^2) exp{-pi^2 k^2 2 sigma^2}
= exp{-2pi^2 sigma^2 k^2}

This is the gaussian fourier. For a fixed sigma, we know that as k (frequency) goes up, G(k) goes down, approaching 0 but upper bounded by 1
Makes frequency smaller and smaller

Now just blur, then subsample, repeat

A sequence of these subsampled images is a gaussian pyramid of 1x1, 2x2, 4x4, ..., 2^k x 2^k images

Upsampling
Make image bigger. Naive: repeat rows and columns, looks shitty.
Interpolation: Linear, cubic, etc.
Linear formula:
G(x) = (x_2 - x)/(x_2 - x_1) F(x_1) + (x-x_1)/(x_2 - x_1) F(x_2)

Taylor Expansion
f(x) = f(a) + f'(a) (x-a) + f''(a)(x-a)^2/2! + f'''(a)(x-a)^3/3! + ...
(x-a)^i gets smaller, and divided by larger and larger numbers. If x is close to a, then f(x) approx f(a) + f'(a)(x-a)
Denote y = x-a, and a = delta y
f(y + delta y) = f(y) + f'(y) delta y

Consider 2d case for images I(x,y)
I(x+u, y+v), when u,v are small, we have:
approx I(x,y) + u dI/dx + v dI/dy
= I + uI_x + vI_y
Smallest u and v possible in images is 1

Interest point/Keypoint matching
Brute force is naive version. Compare all possible n^2 patches to other n^2 patches O(n^4) time.

Identify k << n interest points. Extract feature vector around each interest point (SIFT) better than patches due to invariances.
Want enough interest points to have matches, want not too many to reduce runtime
How to select? Corners, edges.
On square corners, both I_x and I_y are large. But for diagonal lines these get fuzzier
On corners, a change in position causes a large change in patches
sum_x sum_y w(x,y)(I(x,y) - I(x+u, y+v))^2
where w(x,y) is a weighting function, s.t. all values are >0 and sum to 1
Denote this E_{WSSD}(u, v) (weighted sum of square differences)
w: window function (weight)
want E(u, v) biggg for any small u,v
Replace:
sum_x sum_y w(x,y) (I(x,y) - I(x,y) - u I_x - vI_y)^2
= sum_x sum_y w(x,y) (-uI_x - vI_y)^2
= sum_x sum_y w(x,y) (u^2I_x^2 + 2uvI_xI_y + v^2 I_y^2)
= sum_x sum_y w(x,y) [u v] @
[I^2_x   I_xI_y]
[I_xI_y  I^2_y ]
@
[u]
[v]

=[u v] (sum_x sum_y w(x,y) [[I_x^2, I_xI_y], [I_xI_y, I_y^2]]) [[u], [v]]

Call this center term M, which is 2x2, so final result is a scalar. Call e = [[u], [v]]
E_{WSSD}(e) = e^T M e

For small u,v, want large E_{WSSD}(u,v)
SVD: A_mxn = U Sigma V^T
If A is square, we can do eigenvalue decomp
Av = lambda v -> (A-lambda I) v = 0

A_mxm = V Sigma V^{-1}
if A is real valued and symmetrict, then lambda is real
V^T = V^{-1}

M = sum_x sum_y w(x,y) [[I_x^2, I_xI_y], [I_xI_y, I_y^2]]
M is called the 2nd moment matrix. (Structure tensor)
We can see that the matrix is symmetric, and weighted sum is also symmetric.
Therefore M is symmetric and real, so eigenvalues are real
det(the matrix) = 0, so at least 1 eigenvalue is 0, the other must be positive. This is definition of positive semidefinite matricies

weighted sum of PSD matrices is still PSD, i.e.
M has eigenvalues >= 0

Ae = VSigma V^{-1} e
V is orthonormal, so it doesnt change magnitude
E_WSSD (u, v) = e^T M e
= e^T V Sigma V^{-1} e
To make this maximal, we want both lambda1, lambda2 to be large. PSD so at least 0
If both large, then we have a corner
if both small, then boring/flat area
if one big, then edge along a direction

M = V Sigma V^{-1}
det(M) = det(V) det(Sigma) det(V^-1)
since V is rotation, we know that det(V) = det(V^-1) = 1
det(M) = lambda1 lambda2

Harris corner detector: R = det(M) - alpha trace(M)^2
Then threshold on R
If we get the smaller eigenvalue to be above some threshold then we have a lower bound on the det(M)
Also needs some nonmaximal suppresion


Optimal Flow
Can recover motion by extracting important features and track them across frames
Must assume
- Brightness stays constant (brightness constancy)
- Points do not move very far (small motion)
- Points move like their neighbors (spatial coherence)

(1) Intensity I(x, y, t) = I(x+u, y+v, t+1). Take taylor expansion
f(x) = f(a) + f'(a)/1! (x-a)  + f''(a)/2! (x-a)^2 + ...
I(x+u, y+v, t+1) = I(x, y, t) + I_x * u + I_y * v + I_t * 1
I(x+u, y+v, t+1) - I(x,y,t) = I_x u + I_y v + I_t
By our assumption
0 = I_x u + I_y v + I_t
Nabla I . [u v] = -I_t
(this is the result of the first order expansion of the RHS)

2 unknowns, 1 equation. WANT MORE
Small motion is used already to assume taylor expansion is reasonable approx
So use Spatial Coherence

Consider (x, y) moving in direction (u, v). Movement along the edge cannot be measured, i.e. Nabla I . [u' v'] = 0
So Nabla I [u + u', v + v'] is also 0

Aperature problem: Too small of a scene image to see actual motion

Assume pixel neighbors have the same (u, v) motion vector and brightness constant
For all pi, Nabla I(p_i) . [u v] + I_t (p_i) = 0

Consider A = [I_x(p_i) I_y(p_i)] as each row for each p_i rows
d = [u v]
b = - [I_t(p_1), I_t(p_2) ...]
Ad = b
d is unknown but solvable
A^T A d = A^T b
d = (A^T A)^-1 A^T b
A^T A gives second moment matrix
Sums over all the pixels in the neighborhood
This is Lucas Kanade equation

Solvable when
A^TA is invertible
A^T A should not be too small due to noise. Consider its eigenvalues lambda 1 and lambda 2
Let l1 >= l2, and e1 and e2 accordingly. If l1 > l2, then e1 is the direction of maximal alignment with gradients in the neighborhood
If l1 > 0 and l2 = 0, then all gradients are a multiple of e1, i.e. an edge
If l1 = l2, then no promenient gradient direction.

Lastly, A^T A should be well conditioned, i.e. l1 / l2 should not be too large

For edges, l1 >> l2, but edges are difficult to track
For low texture, both l1 l2 are small. Hard to track still
For high texture regions, both l1 l2 are large, ideal case to recover motion

Suppose A^TA is invertible and not too much noise.
Errors occur if any of the 3 assumptions are not met

Dealing with larger movements: break up motion into small motions, keep solving LK equation for movement and keep repeating with interpolation until moves are small enough

Can deal with small motion assumption by downsampling, i.e. total motion becomes smaller. Can go up in resolution to refine movement
Coarse to Fine optical flow estimation. Run iterative LK on smallest image, warp and upsample then refine


Scale Invariant Interest Point Detection
Corners are not scale invariant, if we zoom in, most corner pixels become edges
Want SIFT features to match objects between images that are of different scales, rotations, viewpoints, etc.

Find some interest points in both images, then compare points and see if any correspond
Need to define feature vectors in a region, since points themselves are useless.
Take a patch around each point and describe it with a feature vector.

How to independently select interest pints between points?

Good feature characteristics
1) Repeatability, same feature should be found despite geometric photometric transformations
2) Saliency, each feature is distinctive, not like the other girls
3) Compact and Efficient, time and space complexity
4) Locality, want features to be compute small patches, not the entire image

Blob is a group of connected pixels in an image with shared properties, i.e. similar greyscale intensities
First property, want to detect blobs at different scales. Also want blobs to have the highest response areas, Consider a filter where the center is positive but outside is negative. If the blob size is similar to the center size, there would be a big response.

To make filters like this, we use something like center sound retina sounds.
All look like this center filter like thing but with circular boundary

Think about mexican hat and 2d gaussian
For gaussians, think about derivative and 2nd derivative, then consider upsidedown 2nd derivative
This is a perfect mexican hat for blob detection

In the 2D case, the laplacian is
L(x, y) = par^2G / par x^2 + par^2 G / par y^2

Can make ellipsoids blob detectors by using individual sigma x and sigma y

Using different values of sigma allows us to find where an extrema is reached, that is called the characteristic scale which correctly detects the blob

How to find the interest points
Use different sigmas, perfect interest points are local extrema in lots of sigma

DoG makes it easier coz seperable and approximate Laplacian
So blur image with lots of sigma, then take difference between layers



## Lecture 7

SIFT. Scale Invariant Feature Transform
Create scale invariant interest points, i.e. use sigma, ksigma, k^2 sigma, ... to blur the image, then take difference. n blurred images -> n-1 differences of gaussians

Then find keypoints in the local extrema. For a pixel in the DoG, its a local extrema if its intensity is larger or smaller than all of its neighbors, then also check if it is a local extrema in other DoG's.

This gives too many points, get rid of points that lie on edges.

Compute the gradient magnitude and orientation in the neighborhood of keypoints

Compute histograms of orientations by orientation increments of 10 degrees
i.e. 1 bin for each 10 degrees
Can also use another gaussian to weight points closer to the keypoint more
The peak histogram is the keypoint orientation


128 dim SIFT descriptor
Take 16x16 pixels around key, split into 4x4's, each one makes a 8 bin orientational histogram
Set keypoint dominant orientation to 0 and adjust all other angles as well, so rotational invariant.

Illuminance domination: Clip the largest values, then normalize using the norm

How to match? Do Norm distance between all, want to make sure its reliable, i.e. make this ratio small
phi_i = smallest distance / 2nd smallest


Linear Maps
Functions f: V -> W where U, V in a vector space, i.e.
f(u + v) = f(u) + f(v)
f(ku) = k f(u)

Origin maps to origin
Lines map to lines
parallel lines remain parallel
ratios are preserved
closed under composition

All matrixes A can be represented as a rotation, a scale, and another rotation

Translation can be represented as affine transform
Same thing as linear but origin can change

Affines are good for roughly planar objects and roughly orthographic cameras

Use SIFT to find image corresponds, sometimes incorrect (assume correct)
Can solve for A since A maps (xi, yi) to (xi', yi')
Use all the matches

6 unknowns (2x3 matrix A). So we need 3 matches to solve. But more is reliable
in which case we do Least squares estimation

But least squares is very sensitive to outliers.
RANSAC. Take minimal number of points randomly to compute what we want (3 in this case)
Compare performances, if within threshold its counted

How many iterations (S) do we need?
Let p be probability that given correspondence is valid (i.e. SIFT match is correct)
Let P be the total probability of success after S trials
Let k be the number of neccessary points, probability all k points we pick are inliers is p^k

Probability one of the k points is an outlier is 1 - p^k
Probability all S trials are bad is (1 - p^k)^S
Probability at least 1 is good is P = 1 - (1 - p^k)^S



## Lecture 8

Input is HxWx3, filters are KxKx3.
Linear filters composed are still linear. So want nonlinearities, i.e. activation functions (sigmoid, ReLU) or max pooling (non linear downsampling)
Most of parameters in dense parts

Segmentation
region proposal: gives bounding boxes over regions in the image that might contain objects
done by grouping similar clusters of pixels, combine the 2 most similar ones to get larger and larger ones
Crop the region, then warp to a fixed size and run through network

Sigmoid: R -> (0, 1)
1 / (1 + exp{-x})

Want to minimize
e(w) = - log P (negative log probability)
Take partial derivative w.r.t. w

derivative of sigmoid
h(x) (1 - h(x))

dh/dw = h(w^Tx_i + b) (1 - h(w^Tx_i + b))
dlnx/dx = 1/x
By chain rule
de/dw = - sum_i 1/h(wx+b) (1 - h(wx+b)) h(wx+b) x_i + second part


Gradient Descent
Back prop, when computing forward, compute back derivatives
Abuses chain rule to keep multiplying backwards



## Lecture 9

Camera Models
Projects 3D primitives into a 2D image plane
Can be done using a linear 3D to 2D projection matrix
Distance from focal length to image plane is focal length
Virtual image plane is just so that everything is on one side

Take center of pinhole as camera center, set that as (0, 0, 0)
Z axis is perpendicular to image plane, and Y is parallel

principle point p is the intersection between image plane and Z axis
distance from p to optical center is focal length

To project a point Q onto image plane, draw a line from Q to 0, called a projection line
Intersection is called q.
We know that all points on the projection line map to the same point q. So we have no clue how far this is

Consider the YZ plane
Call focal length f. Call Y the y coordinate of Q and Z the z coordinate.
Using similar triangles, Q = (X, Y, Z) turns to fX/Z, fY/Z, f for the 3D coordinates of the projected point q.
This is all relative to p and we dont care for f so move origin to p.
fX/Z + px, fY/Z + py

This is not linear since division by Z

Represent these 2 with x, y
Add in new variable w
(wx, wy, w)

f 0 px
0 f py
0 0 1
@
[X, Y, Z]
=
[fX + pxZ, fY + pyZ, Z] = [wx, wy, w], where w = Z

So use the first matrix, call it K, to get the above, then divide by the third term Z to get x, y

Homogeneous coordinates: append a 1 to the vector
Scaling affects nothing in homo coords
Matches the thing where all points on the projection line map to the same projection point

Everything in K is camera dependent, called the camera calibration matrix or the intrinsic parameter matrix, with parameters called internal camera parameters

Could also be f_x, f_y different parameters instead of f when pixels not square

When projecting 3D to 2D:
Many to one: any points along same ray map to same point in image
points map to points, always.
Lines map to lines, usually. But at the principle point it projects to a point
Planes to planes except to lines through principle point

Parallel lines converge to a vanishing point, each direction has a different vanishing points

For parallel lines in 3D V_i, all going in direction D, we can represent each with
D * t + V_0 (or V_1 or V_2) for all t

Consider line passing though V with direction D: X = V + tD
Project it using camera calibration matrix
[wx, wy, w] = KX =
[f, 0, px,
0, f, py,
0, 0, 1]
[Vx + tDx, Vy + tDy, Vz + tDz]
=
some shit
make it homogeneous

Move infinitely far away from camera with t->inf
x = lim_t (fVx + ftDx + pxVz + tpxDz)/(Vz + tDz) = (fDx + pxDz)/Dz
y = lim_t (fVy + ftDy + pyVz + tpyDz)/(Vz + tDz) = (fDy + pyDz)/Dz

This doesn't depend on V, so all lines go to same point

Easier method: take direction D and put it as a vector from the camera center, extend and intersect it with the image plane

Parallel lines can also stay parallel (if they are parallel to the plane), i.e. converges at infinity

Doesn't go the other way around, intersecting lines in 2D are not necessarily parallel in 3D

For lines on the same 3D plane, the vanishing points lie on a line, called vanishing line. The vanishing line for the ground plane is a horizon line

We also need to determine the pose of the camera in the world
Sometimes we might have some coordinate system in place with our camera not at the origin and not with the same orientation

To project a world point (X, Y, Z) to the image plane, we need to
1. transform (X, Y, Z) to camera coordinates, so we need camera position in world coordinates and camera orientation in world coordinates
2. Project onto image plane

Call C the camera position, call u, v, w the 3 orthogonal directions of camera in room coordinate system

Q_c = Q_w - C

Orientation can be represented in orthonormal matrix R
Q_c = R(Q_w - C)
i.e. shift it and rotate it

= RQ_w - RC
I.e. in homogeneous
[Xc, Yc, Zc, 1] = R [Xw, Yw, Zw, 1]
where R is
R, -RC
0, 1
a 4x4 matrix, equivalent to
R, 0
0, 1
@
I_3, -C
0, 1
where I_3 is a 3x3 identity matrix

This is called the extrinsic matrix, moving world coordinates to camera coordinates

Kick out the 1 in the output to make it not homogeneous again
Projection matrix
1000
0100
0010

Lastly, use K to get image coordinates

[wx, wy, w] = K projection R[I|-C] [X_w, Y_w, Z_w, 1]

This entire matrix is called the projection matrix
More simply P = K[R | t]
where t is the translation (C)

So, for scenes with lots of lines, one can make a 3D scene from single image














