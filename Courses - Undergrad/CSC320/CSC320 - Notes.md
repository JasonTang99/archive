---
course: "CSC320"
title: "CSC320 - Notes"
tags: [undergrad, notes]
---

Something about cameras

----- Jan 16 -----
Radiant power is photons per second
Even if there are no photons there is I_0, the black level
Saturation current I_m is the limit to the number of photons, so photons increases from I_0 to I_m
Gain is an amplification of the signal, applies to both the I_0 + \gamma \delta t  and I_m
Quantized Digital Value (DN) is the floor of the min of the above
gamma correction is function f, makes the brighter points much brighter so we can actually see the bloody thing

All this is for 1 pixel

Radiant power is determined as a double integral of the product of
Q(\lambda) Quantum efficieny, which depends on wavelength and sensor (electrons collected per incident photon at given wavelength)
H(q, \lambda) Incident spectral irradiance, its what is actually coming in from the scene (photons/s at given wavelength)
S(q) Spatial response at collection site


Image Matting
Background Pixel C_B = [R_B, G_B, B_B]
Foreground Pixel C_F = [R_F, G_F, B_F], \alpha_F
Color C = alpha_F * C_F + (1-alpha_F)C_B

Matting Equation
We want to extract all the foreground C_F and matte alpha_F
Given is the Background color C_B and Composite color C, where the composite color is the actual color

Seperate out the different RGB channels into 3 different equations
We dont know any of the foreground or backround colors, and the alpha, so 7 unknowns

Approach 1: Known Background

So we need to reduce the unknowns
Just assume the background 4head
Then alpha matte is known since if its the background color, alpha is 0 and not => alpha is 1
Also the foreground cant have that background color

Approach 2: Blue Screen Matting

Assume background contains only blue, C_B = [0,0,B_B]
Also foreground cant have blue
2/3 of all hues contain blue
Even is comehow it is contained, blue/green spilling is when light reflected from outside the scene casts a blue component onto the foregrounf

Approach 3: Gray or Skin colored Foreground

Still blue screen but generalize a little
Assume Foreground color is either
- Gray: F_r = F_g = F_b
- Flesh 2F_r = F_g = F_b
But now there are 2 unknowns with 3 equations

Approach 4: Triangulation Matting

Increase the number of equations, by using 2 different backgrounds
Assume Backgrounds B_0 and B_1 are known, with foreground in the same spatial position


HDR High Dynamic Range
Our visual perception is way different from the photo
Usually in very bright or dark areas
Dynamic Range: ratio between the brightest and darkest points on the image
Human ~ 14 EV stops (Exposure Values on a log scale)
8 bit image ~ 6 stops
Best sensor is 14 bit image
We can't display HDR well TV are from 6-10 EV stops

Capturing HDR
Take multiple images in order to get all bright pixels and dark pixels

Displaying HDR
Tone Mapping: use a gamma function to better display linear images, to display more tones from out HDR image in 8-bit LDR display

Each exposure captures a limited representation for each radiant exposure
Change exposure times between the exposures

Want to find the scene irradiance, so we want to inverse the camera response function and apply it to the pixel value

Map the 2D image to a 1D image
Collect P photos, with exposure times delta t_j
estimate irradiance_ij
Combine estimated irradiances over j to get irradiance_i

When merging the pixels weight the estimated irradiance for how close it is to being overexposed or underexposed, such that the middle ones are weighted higher

----- Jan 18 -----
Ax = B
Where A is a mxn matrix, m>n is where the solution is overdetermined, more equations than unknowns

call e the function where e=Ax-b
e(x) = (Ax-b)^T (Ax-b)
= (x^TA^T - b^T) (Ax-b)
= x^TA^TAx - Axb^T -x^TA^Tb + bb^T

de/dx = 2A^TAx - A^Tb - A^Tb + 0
= 2(A^TAx - A^Tb)
Want it to be 0, so x=(A^TA)^-1 A^T b

SVD Singular Value decomposition
A = U\SigmaV^T
where A is mxn, U is mxm, \Sigma is mxn and V^T is nxn
and U and V^T are orthogonal, and Sigma is a diagonal function

Pseudo inverse: (A^TA)^-1A^T
A^-1 = (A^TA)^-1A^T
Split it into U Sigma V^T and simplify to V Sigma^-1 U^T



----- Jan 23 -----
RANSAC Algorithm
Randomly choose 2 pixels, fit a straight line through the datapoints
Count the number of pixels of vertical distance threshold t from the line
If there aren't enough, repeat (but not more than k times)

ax + b = y is the line equation
a and b are unknown, we know x and y
We have many points around this line (this line should be the lsr line)
[x_1 1]		[y_1]	[e_1]
[x_2 1]		[y_2]	[e_2]
[x_3 1] [a] = 	...   + [e_3]
[x_4 1] [b]	...	...
...		...	...
[x_n 1] 	[y_n]   [e_n]

where e i sthe errors on the gaussian distribution


----- Jan 30 -----
2D Image Patches
Origin is at the top left
Could range from an entire image to a single pixel
Define discrete function z=I(x,y)
Where z in [0,1] is the intensity of the image
Find the gradients

Discrete Gradients
One option is to approximate the derivative using the smallest finite difference, a pixel
Forward Difference is f(x+h) - f(x) / h
Backwards Difference is f(x) - f(x-h) / h
Central Difference is f(x+h) - f(x-h) / 2h

Partial derivatives to do this seperately for each direction
Thresholding the gradients gives the highly contrasted edges

Edges are salient, i.e. they have lots of indormation about the scene
Edges have a variety of causes, each gives us information about the scene
Difficult to distinguish edges from different causes

Gradients are very sensitive to noise
Try to approximate each pixel by a weighted function of its neighboring points, e.g. a Gaussian
Apply this sliding window across the image and then take the gradient of it
* is convolution, not matrix multiplication

Sobel Filter is the merging of a smoothing function and the central gradient
Typically the normalization is ignored

Using gradient magnitude to find edges is not ideal
Edge from gradient magnitude is thick, we want it to be localized to one pixel
Using the second derivative, we can potentially get better localization of estimation

Lapacian is delta delta f
Approximated as f(x+1,y) + f(x, y+1) + f(x-1,y) + f(x,y-1) - 4f(x,y)
So we are looking at pixels in a cross around the central pixel

Lapacian has a convolutional filter form
0  1  0
1 -4  1
0  1  0

Lapacian is also sensitive to noise
Smooth the image before applying the lapacian with gaussian
Unlike the gradient we dont get direction of edge

Lapacian of Gaussian with different sigma results in edges at different scales
Lapacian of Gaussian is well approximated by subtracting 2 gaussian functions, aka Difference of gaussians

Gaussian filter is seperable, can compute it with 1xk and kx1 filters

Ideal Edge Detector
- Minimize false edges
- Minimize true edges missed
- Close to true edge location
- Only 1 pixel for any true edge location

Canny Edge Detector
Smooth using gaussian
Central Difference Gradient

Use Non Maxima Suppression
- Compare the gradient magnitude along the nonzero pixels in the edge mask pixels in the +/- gradient direction
- Keeps the largest gradient, zeros out others

Use 2 thresholds, upper and lower
Find initial edge points using high threshold
Use lower threshold to find ones that agree with the initial ones
Combining best of both worlds

RANSAC Circle Detection
Want to fit a model of a circle to out edge points
Select 3 random edges to find the parameters for a circle
Don't want colinear lines
Don't want close points

Set the pairs of vectors to the points equal and solve

Hough Transform
Considers all possible models for each point


