---
course: "CSC320"
title: "CSC320 - Notes (Additional)"
tags: [undergrad, notes]
---

## 320

Thin Lens Law:

$$\frac{1}{f} = \frac{1}{u} + \frac{1}{d}$$

$$f \equiv \lim_{d \rightarrow \infty}u$$

Depth of Field is range of distances where blur \< 1 sensor pixel, affected by:

> Pixel Size
>
> Aperture
>
> Relative size of area where light can be collected
>
> Expressed as $f$/\<value\>, i.e.
>
> 50mm 1:1.8 is equivalent to max aperture of $\frac{50}{1.8} = 27.8mm$
>
> Focal Length
>
> Cell phones have wide lens so short focal length

Shutter Speed is expressed as \# of 1/1000 s

$$Photons \propto D^{2}\Delta t$$

$$\uparrow D \downarrow \Delta t \Rightarrow small\ DoF$$

$$\downarrow D \uparrow \Delta t \Rightarrow large\ DoF$$

ISO is sensitivity to light

Higher ISO is brighter image but higher noise

CMOS Image Sensor different from vertebrate sensor cause no blind spot, does this by Back illuminating rather than Front illuminating

RAW Images are contrast enhanced, demosaicing and intensity mapped

Dark current is free electrons from thermal energy

Poisson distributed with mean $D\Delta t$ where D is thermal electron rate

Photon noise:

poisson distributed with mean $\phi\Delta t$, large source of noise in high exposures

for a large mean, poisson is normal

Readout noise:

Normal distribution with $\mu = 0,\ \sigma = \sigma_{r}$ only depends on characteristics of electronics

Amplifier, ADC and Quantization Noise

Normal distribution of $\mu = 0,\ \sigma = \sigma_{\text{ADC}}$

Amplifier noise (dependent on ISO) is the largest noise for low exposures

Summary of Noises:

Dark current Poisson$(D\Delta t)$

Photon/Shot noise Poisson$(\phi\Delta t)$

Readout noise Normal$(0,\sigma_{r})$

Amp, ADC, quan noise Normal$\left( 0,\sigma_{\text{ADC}} \right)$

$$\text{mean}\left( \text{DN} \right) = \min\left\{ \frac{I_{0} + \phi t + Dt}{g},\frac{I_{m}}{g} \right\}$$

$$\text{var}\left( \text{DN} \right) = \frac{\text{ϕt}}{g^{2}} + \frac{\text{Dt}}{g^{2}} + \frac{I_{0} + \sigma_{r}^{2}}{g^{2}} + \sigma_{\text{ADC}}^{2}$$

$$Signal\ to\ Noise\ Ration = 10\log_{10}\frac{\text{mean}\left( \text{DN} \right)^{2}}{variance(DN)}$$

HDR

Bright pixels will saturate the sensor

Dark pixels will be below the detectable threshold

So we take photos at multiple EVs, by taking photos at multiple exposure times

> To combine these images, if we have RAWs, the response is linear so we just use a linear relation, without RAWs we need to know the camera response function $f_{\text{camera}}$

$$Z = f_{\text{camera}}\left( \phi\Delta t \right)$$

$$\phi\Delta t = f_{\text{camera}}^{- 1}\left( Z \right)$$

> But some of these estimates are better than others, i.e. brighter and darker pixels

$$\log{f^{- 1}\left( Z \right)} = \log\phi + \log{\Delta t}$$

> Find each 256 discrete values of Z using some crazy maths

RANSAC

n = degree of polynomial estimate

p = fraction of inliers

t = fit threshold

$p_{s}$ = success probability

Randomly choose n+1 pixels

Fit the degree n polynomial

Count pixels whose vertical distance from poly is at most t

If there are at least (2w+1)\*$p_{s}$ pixels exit

K is \# of repetitions

Ideal K $= \frac{log(1 - p_{s})}{log(1 - p^{n + 1})}$

Image Gradients

Calculated often as L1 distance $\left| \frac{\text{δf}}{\text{δx}}(x,y) \right| + \left| \frac{\text{δf}}{\text{δy}}(x,y) \right|$

> Often the gradient is thick, since we threshold the gradient magnitude, often includes several pixels around the true edge
>
> Use 2^nd^ derivative and find the zeros to localize edges better
>
> Laplacian

$$\nabla^{2}f = \frac{\delta^{2}f}{\delta x^{2}} + \frac{\delta^{2}f}{\delta y^{2}}$$

$$\nabla^{2}f = f\left( x + 1,y \right) + f\left( x,y + 1 \right) + f\left( x - 1,y \right) + f\left( x,y - 1 \right) - 4f\left( x,y \right)$$

$$= \begin{bmatrix}
0 & 1 & 0 \\
1 & - 4 & 1 \\
0 & 1 & 0 \\
\end{bmatrix}$$

> Often we smooth the image with a gaussian applying the laplacian, different standard derivations result in different edges detected
>
> No direction of edge
>
> Laplacians of Gaussians is well approximated by subtracting 2 gaussians, known as difference of guassians
>
> Difference of Gaussian has a separable representation, more efficient than Laplacian of Gaussian

Edges

Occur at the extrema in the first derivative, but gradient is sensitive to noise

So we smooth it out with a Gaussian, applied like a sliding window

This avoids random noise and cleans up the extrema in the gradient

In practice we use a centre weighted average (bootleg gaussian):

$$g\left( x \right) = \frac{f\left( x - 1 \right) + 2f\left( x \right) + f(x + 1)}{4}$$

$$g\left( x \right) = \frac{1}{4}\left\lbrack 1\ \ \ 2\ \ \ 1 \right\rbrack\begin{bmatrix}
f\left( x - 1 \right) \\
f\left( x \right) \\
f\left( x + 1 \right) \\
\end{bmatrix}$$

$$f'(x) = \frac{1}{2}\left\lbrack - 1\ \ \ 0\ \ \ 1 \right\rbrack\begin{bmatrix}
f\left( x - 1 \right) \\
f\left( x \right) \\
f\left( x + 1 \right) \\
\end{bmatrix}$$

Sobel Filters

$$\text{Sobe}l_{x} = \frac{1}{8}\begin{bmatrix}
 - 1 & 0 & 1 \\
 - 2 & 0 & 2 \\
 - 1 & 0 & 1 \\
\end{bmatrix}$$

$$\text{Sobe}l_{y} = \ \frac{1}{8}\begin{bmatrix}
 - 1 & - 2 & - 1 \\
0 & 0 & 0 \\
1 & 2 & 1 \\
\end{bmatrix}$$

But often the 1/8 term is ignored

Canny Edges

Filter with Derivative of the Gaussian

Same as Sobel but use a gaussian to smooth

Calculate Magnitude/Direction of the resulting gradient

Direction is discretized to 4 possible angles (0, 45, 90, 135)

Thin out thick edges ("non-maxima suppression")

We only want 1 pixel response for each edge

> So compare gradient magnitude along the nonzero pixels in the edge mask pixels in the +/-, then keep the largest one and zero out the others

Hysteresis

> Uses 2 thresholds, upper and lower (recommended ratio upper:lower between 2:1 and 3:1)
>
> Find the initial edge points using upper threshold
>
> Use lower threshold to find other edge points that agree with edge curve

Hough Transform

Considers all possible models for each initial point

Voting in the parameter space

> Each edge pixel in image space votes for all possible circle centers that would have cause the point
>
> Parameter space accumulates votes for all edge points
>
> Peaks of the Hough Transform are the candidate circles
>
> Not as robust to outliers and noise, immense memory usage, does not scale

Cross Correlation vs Convolution

Cross Correlation is element wise multiplication with Template window

Convolution is element wise multiplication with the transpose with the Template window

> Cross Correlation across a line of image can be represented by a TOEPLITZ matrix, where the sliding window is placed in a zero matrix and shifted right by one every row. Multiplied by the line of image pixels
>
> Assume the image wraps around for the edge pixels
>
> Convolution is just this but with the template backwards
>
> Special Case of convolution is a template T such that $T = PQ^{T}$ for some vectors P, Q. In this case we can convolve each row with Q and every column of that output with P

Image Patches as Vectors

Template Matching

Given a template patch T, want to find patch $X_{i}$ that is most like our template

We can use Euclidean (L2) distance

$$\text{argmi}n_{X_{i}}|\left| X_{i} - T \right||$$

Square Root is an expensive cost, so we just used the squared versions

Similar thing for 2D

But in this case that the brightness of the picture will significantly affect it

A better way is to use Cross Correlation between the patch and the template

CC is just fancier dot product so it takes into account direction a lot

Another method is Normalized Cross Correlation

Which just simplifies to cosine, so it takes only the direction into account

Total of n\*m calculations overall

Natural Images are not Random

Have structure

> Even if we consider all natural images, they would occupy only a fraction of the full N-dimensional space
>
> Pixel intensities are related, for 2 pixels next to each other
>
> If we adjust the basis to have one of its axis to the direction of the line of best fit
>
> This way we can use a 1D line to represent the pixel intensities

Principle Component Analysis (PCA) Algorithm

Calculate mean of image patch vectors

Then some stuff

PCA Intuition

Would like 2 basis vectors, B minor and B major axis

Equivalently want to model out data with an ellipse

Center of the ellipse is the mean of the data

Subtract this mean from our data so we get an ellipse of data centered on our origin

Covariance

$$\sigma^{2}\left( X \right) = cov\left( X,X \right)$$

$$\text{cov}\left( X,Y \right) = cov\left( Y,X \right)$$

If X and Y are uncorrelated, then $\text{cov}\left( X,Y \right) = 0$

N-dim Ellipse (Ellipsoid)

$$\left( X - \mu \right)^{T}A^{- 1}\left( X - u \right) = 1$$

Covariance $\Sigma$ us a linear transformation, so we can just

$$\left( X - \mu \right)^{T}\Sigma\left( X - u \right) = 1$$

**Lecture March 06 Images in the Frequency Domain**

Will use basic block of

$$y\left( x \right) = A\sin{(wx + \phi)}$$

$w$ is the angular frequency

$A$ is amplitude

$\phi$ is the phase

We can represent a function $f(x)$ by the sum of an infinite series of since waves

Fourier transform:

$$F\left( w \right) = \int_{- \infty}^{\infty}{f\left( x \right)e^{- iwx}\text{dx}}$$

Euler's Formula:

$$e^{\text{iwx}} = \cos\left( \text{wx} \right) + i\sin{(wx)}$$

Where $i = \sqrt{- 1}$

Sometimes also expressed as spatial frequency $w = 2\pi f$

This cos/sin pair can encode the phase of a sinusoid (direction of vector on unit circle)

$$u\cos\text{wx} + v\sin\text{wx}$$

Inverse Fourier

$$f\left( x \right) = \frac{1}{2\pi}$$

Fourier Simplified:

$$F\left( w \right) = \int_{- \infty}^{\infty}{f\left( x \right)i\sin\text{wx} + f\left( x \right)\cos\text{wx}\text{dx}}$$

2D fourier is

$$F\left( u,v \right) = \int\int_{- \infty}^{\infty}{f\left( x,y \right)e^{- i\left( ux + vy \right)}\text{dxdy}}$$

Discrete is that but sums

Direction is based on the direction of $w = (u,v)$

Frequency is based on direction of $w = \left( u,v \right)$

Image of $\log\left| F\left( u,v \right) \right|$

> Lots of points on the horizontal and vertical axes since lots of horizontal and vertical oriented parts of the images
>
> DC Component (the point at 0,0) is the brightest component, since $e^{i\left( 0x + 0y \right)}$, so it's the average of all the pixel brightness

The image $|F\left( u,v \right)|$ codes for amplitude of frequency

The image $\text{angle\ of\ }\left( F\left( u,v \right) \right)$ codes for the phase

Low/High pass filters

Low pass, let low frequencies pass through and block high ones

High pass is opposite

Band Pass filters

Effected by the different of 2 gaussian filters

Not exactly edges are shown, but a range of structures of similar size are shown

A3: PatchMatch

Find its closest match

Inputs: image A, image B, patch size

Outputs a correspondence between patches in images

$f:A \rightarrow \mathbb{R}^{2}$

> Where A is the center pixel in image A, and R\^2 is the offset to get from the centre of a patch in A to the centre of its match in B

$f\left( \text{nff} \right)$ is a wxhx2 matrix such that $\text{nff}\left\lbrack i \right\rbrack\left\lbrack j \right\rbrack$ is the offset for patch in A centered at $\left( i,j \right)$

> Patches in an image repeat often enough that we can find a good match randomly (random search)
>
> Neighbouring patches are similar, so if we find a good match, we can probably find good matches in the neighbourhood of it (propagation)
>
> Iterate max\_iter (usually 5) times, update nnf via propagation, update nff via random search

Initialize the nearest neighbor field, we do it randomly

> Propagation, apply offsets from previously calculated patches and compare between them, picking the best one
>
> Random Search
>
> Pick random offsets within smaller and smaller windows, pick the best one

Convolution Theorem

> Fourier Transform of Convolution in spatial domain is the same as multiplication in the frequency domain
>
> Fourier Transform of Multiplication in spatial domain is the same as convolution in the frequency domain

Wavelet

Uses predefined basis, like Fourier Transform

Reduces dimension, like PCA

Transformation stores pixel difference, like Laplacian Pyramids

PCA

Calculate mean of image patch vectors

Subtract that mean from all patches

Create MxN matrix of all centered patch vectors (vectorized)

Find eigenvectors and keep only the ones with large magnitude

Wavelet

> Image is reduced to a dot product between the matrix of wavelet basis and a vector of coefficients that go from large to small, that represent coarse to fine details

Haar Wavelet Transform

Look at slides

Thank you based god yawen

Wavelet Tutorial

Image Transformation/Reconstruction

Represent each image as a linear combination of basis vectors and coefficients

For an orthogonal matrix $M$, $M^{- 1} = M^{T}$

Compute wavelet transformation

$$Y = B^{T}X$$

Keep k largest coefficients in Y

Keep the corresponding vectors in B

Compute new image by wavelet reconstruction

$$X = BY$$

> Alternatively, instead of k largest components, keep increasing k until the reconstructed image is close enough to original
>
> In 2D we do 1 averaging and 3 detail coefficients

$$A = \frac{1}{4}\left( p_{1} + p_{2} + p_{3} + p_{4} \right)$$

$$d_{2} = \frac{1}{4}(p_{1} - p_{2} + p_{3} - p_{4})$$

$$d_{3} = \frac{1}{4}(p_{1} + p_{2} - p_{3} - p_{4})$$

$$d_{4} = \frac{1}{4}(p_{1} - p_{2} - p_{3} + p_{4})$$

Recursively compute the average square until it is of size 1

Proof that the largest k coefficients are the best (i.e. $\left| \left| X - X' \right| \right|^{2}$ is minimized)

$$X = \left\lbrack B_{1}\ B_{2}\ldots\ B_{m} \right\rbrack\begin{bmatrix}
y_{1} \\
y_{2} \\
 \vdots \\
y_{m} \\
\end{bmatrix} = \sum_{i = 1}^{m}{y_{i}B_{i}}$$

Where $B$'s are column vectors and $y$'s are scalars

Let $X^{''}$ be the reconstruction of size k using $B_{O\left( 1 \right)},\ B_{O\left( 1 \right)},\ \ldots\ \ ,\ B_{O\left( k \right)}$ where $O(x)$ is an ordering of $(1,\ldots,m)$

$$X^{''} = \sum_{i = 1}^{k}{y_{O\left( i \right)}B_{O\left( i \right)}}$$

$$\left| \left| X - X^{''} \right| \right| = \left| \left| \sum_{i = 1}^{m}{y_{i}B_{i}} - \sum_{i = 1}^{k}{y_{O\left( i \right)}B_{O\left( i \right)}} \right| \right|^{2}$$

The vectors in $X$ that are not in $X''$ are exactly $B_{O\left( k + 1 \right)},\ B_{O\left( k + 2 \right)},\ \ldots,\ B_{O\left( m \right)}$

$$= \left| \left| \sum_{i = k + 1}^{m}{y_{O\left( i \right)}B_{O\left( i \right)}} \right| \right|^{2}$$

$$= \sum_{i = k + 1}^{m}{\sum_{j = k + 1}^{m}y_{O\left( i \right)}y_{O\left( j \right)}B_{O\left( i \right)}B_{O\left( j \right)}}$$

Because $B$ is orthonormal, $B_{i}^{T}B_{j} = 1$ is $i = j$ and 0 otherwise

$$= \sum_{i = k + 1}^{m}y_{O\left( i \right)}^{2}$$

This reconstruction error is minimized by an ordering that is exactly the one that makes the first k $y_{O\left( i \right)}$'s as large as possible