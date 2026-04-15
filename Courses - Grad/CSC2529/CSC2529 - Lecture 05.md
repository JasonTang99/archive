---
course: "CSC2529"
title: "CSC2529 - Lecture 05"
tags: [grad, lecture]
---

World has a high dynamic range, and our eyes can adapt to a very large range
Sensors have a lower range, and images have even less
2 problems: world -> sensor, and then sensor -> image

Bunch of different ways to change exposures and then we can bracket the exposures to make the HDR scene
Highlights are broken by clipping, lowlights by noise
Use a gaussian weighting function that calculates the likelihood a pixel being good (not over or underexposed)

Least squares objective in log space
Find the flux values of each pixel depending on the exposure time for each exposure

What if they aren't raws? i.e. a gamma correction has been applied already?
Radiometric Calibration
Same camera exposure, varying scene flux
Same scene flux, varying camera exposure
Could also find out through multiple images of the same image

Absolute flux
Spotmeter finds the absolute flux at one point, such that we can map the image to absolute flux

HDR images are stored in specialized formats which give different ranges or other features
How to display this 12-bit image?
Linear scaling sucks ass, linear scaling to 10% kinda works but clips
Photographic tonemapping: linear turns into asymptote to 1 = I / (1 + I)
Issue is that the colors become washed out

Low-frequency intensity-only tonemapping
High frequency tone mapping is saved and color too

Gradient domain processing
Lots of study in the area

Camera Aperture
Can code the aperature, changes the point spread
Bokeh: out of focus shape
Can mask the aperture with a PSF (point spread function)
Can get extend DOF, or monocular depth detection

Regular Defocus deblurring is difficult, PSF usually not invertible
One way is to sweep through the focal lengths, easy DOF extension
- Everything will be blurry, deconvolve to sharpen
- Captures more light compared to small aperture but takes more time
- Can't do multiple images with this to make sharpened image since that would take too long and a high speed camera
- This one is just one image but sweeped fast

Project idea: maybe we can shorten the focus instead of sweeping? Does the PSF along the scene change only a little?

Or optical element with engineered PSF (Wavefront coding)
- In grayscale it is a little hard to tell if a blur is before or behind
- But adding chromatic info helps with thing
- Designed PSFs make this even better, could change shape depending on depth
- Helps NNs analyze the depth maps

Could also design PSF for motion deblurring
In time domain, the regular shutter is a rect function which is sinc in fourier, i.e. zeroed out frequencies
Flutter shutter: open close fast
Preserves high order frequencies

Can we do the all blurry thing for motion?
Parabolic sweep: laterally move in parabola so everything is the same blur

Project: Could maybe try to do this with hand motion? NN

Neural sensors: could use per pixel sensitivity to recover video from single images







