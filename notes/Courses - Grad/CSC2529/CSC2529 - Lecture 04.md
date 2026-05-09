---
course: "CSC2529"
title: "CSC2529 - Lecture 04"
tags: [grad, lecture]
---

Fourier Transform
Phase patterns are more important than amplitude for the human vision system
Convolution theorem: x conv g = F^{-1} ( F(x) * F(g) )

Sampling in primal domain is also equal to multiplying by a delta function, which is equivalent to convolving by the delta function in the fourier domain (each is f_S distance apart)
Makes the fourier domain periodic, needs at least double the frequency of highest frequency to prevent aliasing
Similarly, periodic functions in primal map to sampled versions in fourier

Discrete Fourier Transform: need both to be discrete for signal processing
Assume input to DFT is sampled AND periodic, such that fourier domain is also sampled AND periodic

Always use FFT in practical (n^2 -> nlgn)

Thin Lens Formula: imperfections
In the real world, points map to a non-zero area circle in the sensor, even if they are in focus
Basically just a blurring filter applied to the image
Airy pattern: since its like a blur kernel but with a halo

Aperature in 1D is a rect
FFTs into a point spread of sinc(x)
square it and we have incoherent point spread: airy pattern
Can also get the same thing by getting a autocreelation and then fourier transforming

Makes sense since squaring is like multiplication with itself, which is like convolving in the primal domain, i.e. autocorrelation
Basically a low pass filter

If we increase the aperature, increases support in autocorrelation, i.e. high frequencies aren't as zeroed out
Also the point spread filter gets thinner (optimal point spread is dirac function)

Need Shift invariant convolution if we have different focus planes and angles

Discrete Image
Can try to integrate over pixels using a 2D rect function of pixel sizes
Can also discrete sample from this
Pixel rate has its own frequency, and is sinc since its a rectangle
Worst case: entire periods of image frequency within each pixel (0 indulation), i.e. when an integer #n number of periods fit within a pixel

The blur kernel

Filters: usually like gaussians
If we use hard cutoffs it introduces ringings (like a airy disc) called a jinc function
Can sharpen by subtracting low pass filtered images
Bandpassing is edge filtering

Can also do all this filtering optically

Down/upsampling
Subsampling is not great due to aliasing (cut to less than 2x the highest image frequency)
First need to low pass, i.e. lower the sample rate of the image
Some library implementations dont antialias well

Temporal antialiasing: wagon wheel - high frequency things get sampled at a low rate and appears to be a lower frequency than it is
PSF must be at least 2x the pixel size

Deconvolution
i conv k = b
If we know k and b we can divide in fourier domain
i_estimate = F^-1 (F(b) / F(k))
Issues: zero division, noise added, so high frequency noise is amplified

Wiener Deconvolution
Inverse Kernel but add a noise dependent damping factor (SNR)
Solution to MLE assuming we have gaussian noise

Derivation
b = k conv i + n
FFT
B = K * I + N
Find function to minimize expected error in Fourier: min E[ ||I - HB||^2 ]
min ||(1-HK)I - HN||^2
bunch of shit but there is a E[IN] = E[I]E[N] term since noise is zero so middle term dies
gradient and set to 0, solve for H
gives us the Wiener Filter

Quick and applicable, but noisy

Aliasing is difficult to remove digitally


Linear Algebra

