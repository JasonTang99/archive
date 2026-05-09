---
course: "CSC2529"
title: "CSC2529 - Lecture 03"
tags: [grad, lecture]
---


## Lecture 3

Plenoptic function is over wavelength, angle, time, etc to capture geometric view of light
Could also capture colors sequentially, or with seperate sensors entirely, or vertically

Retial color space (LMS)
Makes a lasso curve? Starts at 0 sensitivity and ends at 0 too, never reaches M axis since green is always overlapped

CIE Color Matching
Human matching of a test light versus a combination of 3 color projectors

These are 2 different views (analytic from cone sensitivity, or synthetic from testing), they are basically related and just a change of basis
Since CIE RGB has negative red light values, use change of basis to CIE XYZ where everything is non-negative
Can use perspective projection from 3D to 2D (chromaticity) with a luminance value
Boundary of the 2D space is pure single wavelength light

Color Gamuts
Ability to reproduce human visible color, can only get a convex combination of gamuts inbetween the 3 primaries
Adobe/ProPhoto RGB expand on this and try to make it a better gamut
Sometimes uses imaginary primary colors (unreproducible in physical world) that is useful for better gamut

Denoise
Average number of similar pixles to reduce noise (either on the neighbor or across different sections of the image)
Could be linear, non-linear (median filter), anisotropic (different shapes), or non-local

Bilateral filtering: filter weights dependent on pixels its filtering, i.e. edges and high illuminosity center pixels are preserved
Filtering based off both distance and similarity in pixel intensity

Can sharpen by blurring and subtracting it from the original image

Non-local means
Many image have repeating textures and patches
Average pixels in similar patches, no matter how far away

Gamma Correction adjusts to our higher sensitivity in lower frequencies of light
JPEG compresses images to save space, compress mostly in color domain since we're less sensitve in that than to luminance

