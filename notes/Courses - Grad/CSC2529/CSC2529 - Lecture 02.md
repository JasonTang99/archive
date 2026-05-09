---
course: "CSC2529"
title: "CSC2529 - Lecture 02"
tags: [grad, lecture]
---

Focal Length, linearly adjusts the size of image on sensor
Larger Pinhole makes it blurrier, smaller pinhole also makes it blurrier
With geometric optics this makes no sense, but wave optics and diffraction means the smaller pinhole makes a stronger diffraction pattern, i.e. blurrier

Thin Lens Model (Assuming well designed, no aberrations lenses)
1. Rays through center are not affected
2. Parallel rays converge to a point 1 focal point away, with the incident angle changing the location of the focal point on the plane

Ray Tracing, 3 rays, one through center of lens (chief ray), 2 parallel coming from each side
Thin Lens Model
1/f = 1/S1 + 1/S2, where S1 is distance to object (physical) and S2 is distance to Real Images, f is focal length
Magnification M = -S2/S1

S1 < f: Magnification lense
Concave lens: Minification

Thin lens needs no thickness, so we use compound lenses
No lens shape gives no aberrations, we use spherical since ease of fabrication
Oblique aberrations are distortions at extreme angles, i.e. on the edges

Chromatic Aberration: color aberration caused by differences in wavelength
Use doublets (2 compound lenses) to reduce the effect

Circle of confusion maps to depth of field, usually the nearer point is smaller and further one is longer
c = M * D * |S-S_1|/S
D is diameter of lens, S is point we are measuring the focus of
Hyperfocal distance, everything from half that distance to inf is in focus (within some circle of confusion, maybe 5px)

Bokeh: using coded aperatures for art or for postprocessing detection

Diffration Limit: smallest spot size to focus on
d = lambda/2n sin theta = lambda / 2NA =~ lambda N (where N is f-number)

Sensors (CMOS)
Microlenses and filter over each pixel, only part of each is photosensitive, since we need space for computer parts
So microlenses tries to focus things onto that
Photoelectric effect

CCD is the other sensor type

Bayer Pattern: checkboard of twice as many greens as reds and blues
Sampling resolution is quatered, need computational demosaicing post processing

ISO is the gain applied before reading to digital
But it amplifies noise

Photon Noise, sensor noise (fixed), additive noise (gain/ISO), ADC (quantization noise, gaussian)
Noise follows either gaussian or poisson distributions

Gaussian: thermal, read, amplifier - signal independent and additive
Poisson: photon noise - signal dependent

Signal to Noise (SNR) = mean / std (signal / noise)


