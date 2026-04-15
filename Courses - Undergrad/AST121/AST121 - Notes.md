---
course: "AST121"
title: "AST121 - Notes"
tags: [undergrad, notes]
---

Rachel Friesen friesen@astro.utoronto.ca
Office hours Wed 1-2pm AB211
TA sess Wed 4-6pm MP 134

Readings: An Introdution to modern astrophysics Carroll and Ostlie

Star: big bright ball of gas
Without internal energy, everything collapses from gravity
Prof researches where and how the stars form, and what characteristics of planets that form nearby

Planet: big dark ball of matter
Massive enough to be rounded by its own gravity
Not massive enough to cause thermonuclear fusion (star)
Has cleared its neighbouring region of planetesimals (rip pluto) needs to sweep up or combine with nearby moon sized objects

New discovery: we aren't special and there are a fuckton of planets in other solar systems

5 assignments (2 weeks each) 40%
Midterm 15% Oct 25 in class
Report 10%
Presentation and participation 5%
Final 30%

AU = Distance between earth and sun
Solar system (Up to Neptune) is about 30 AU
Proxima Centauri is 4.244 light years away (1 ly = 9.46x10^12 km), hosts a planet detected by radial velocity (Star wobbles as planet orbits)
distance to center of Milky Way is about 26k ly
M31 Andromeda galaxy 2.5 million ly away, that and Milky Way are the largest in the local group

1 degree = 60 arcmin
1 arcmin = 60 arcsec
Moon takes up about 0.5 degrees = 30 arcmins

Parallax: Since we rotate about the sun, the stars move in the sky and the closer they are the more they move
d = 1 AU / tan(p) where p is in radians

Parsec is the distance at which 1 AU extends an angle of 1 arcsec = 2.063 x 10^5 AU, this is the basically if earth rotates around 1 au, the point changes 1 arcsecond in the sky.

Flux: energy recieved per second per area
Luminosity: energy emitted per sec
F=L/4pi r^2 is its relationship since we only recieve a small patch of its light
Brightness is log scale, lower is brighter each magnitude dimmers by 2.512 (10^1/5), so 5 magnitudes increases brightness 100 fold. Created by Hipparchus
F2/F1 = 100^(m1 - m2)/5
Apparent magnitudes: a candle at 200m is about 0 magnitudes, on the moon is 30 mag
sun is -26, sirius is -1.46
human eye sees down to +6, hubble is +30
absolute mag is the apparent magnitude if placed at a standard distance of 10 pc. Sun +4.8, Sirus +1.43, Candle very low
Vega is defined as a apparent mag of 0

Gravity (5/7 movie)
Important over most scales
Geocentric fit for everything but the wandering stars (planets)
Copernicus fixed this, the retrograde motion was fixed by having the sun as the center of rotation.
Since earth and other planets go at different angular velocities, the other planets lap earth or vice versa, and creates these retrograde patterns
The reason we have vertical change is since the planets are not all on the same plane.
Copernicus was still expecting the orbits to be circular
Tycho Brahe measured within a few arcmins
Kepler showed data did not fit copernican model

Kepler's 3 laws:
1. Orbits are ellipses, sun is 1 focus
2. Radius vectors of planets sweep out equal areas per unit time
3. Squares of orbital periods are proprtional to cubes of semimajor(larger axis) axis: P^2 = a^3 (P is in earth years and a is AU)

Semiminor axis b, Semimajor axis a, eccentricity e.
b^2 = a^2 * (1-e^2)
Perihelion (closest to star) = a(1-e)
Aphelion (farest from star) = a(1+e)

Orbit shapes are always conic sections: circles, ellipeses, parabolas, hyperbolas
The last 2 are usually visiting objects (comets, etc.)

Size of moon = distance * tan(theta)
at small angles tan(theta) = theta

Oumuamua, famous asteroid, very elongated that came from outside the solar system in 2017, first one we decided

Newtons 3 Laws:
1. Inertia
2. F=ma
3. F_12 = -F_21

Newtons universal law of gravity
F_g = GMm/r^2
G = 6.67*10^-8 cm^3/g/s^2

Central Force law, as long as we are outside the object itself, we can think of them as point masses (but only if spherical)
In space, main force we care about is gravity. In such a situation, momentum, angular momentum, and energy are all conserved

Linear momentum: the sum of all momentum = mass * velocity
Change in linear momentum is mass * acceleration, so a sum of all forces, which should always be 0, i.e. is conserved

Angular momentum: L = radial distance * momentum
Derivative: dL/dt = dr/dt x P + r x dP/dt = velocity x P + r x F, since v and P are parrellel and r and F are parrellel, then it is 0 and is conserved

Energy: E = kinetic + potential = 1/2 mv^2 - GMm/r
Derivative: d kinetic/dt = mv dv/dt = Fv, in 3D = - gradient dr/dt = - d potential / dt, i.e. derivative of energy is 0 and energy is conserved

Deriving Kepler's Laws (2): Equal orbits in Equal time
Utilize that angular momentum is conserved, L = r x mv is constant
Say that the radius changes by dr, over an angle change of dtheta, to distance traveled by planet is r dtheta
dArea = r dtheta dr, calculate the area, dArea = 1/2 r^2 dtheta, and dArea/dt = 1/2 r^2 dtheta/dt

Since velocities are tangential to its orbit, we can decompose this into vr along the radius, and vtheta perpendicular to radius.
v = vr + vtheta
= dr/dt r + r dtheta/dt theta

dA = 1/2 r^2 dtheta
dA/dt = 1/2 r vtheta

and since r vtheta is constant we have that change in area over time is constant

Deriving Kepler's Laws(3)
ra = radius at aphelion = a(1+e)
rp = radius at perihelion = a(1-e)
Then
v_p ^ 2 = GM/a (1+e / 1-e)
v_a ^ 2 = GM/a (1-e / 1+e)

Solve for L, E

Stranded Astronaut Example: increasing semimajor axis increases energy and period.
Firing backwards increases semimajor axis, so the time scale for you increases and the space shuttle gets further and further.
Firing downwards accelerates upwards travel outward, similar to forward.
Firing upwards accelerates you downwards and gives you a longer period overall.
the optimal choice is to fire the canister forwards, and you travel inwards, travel around the earth faster and meet up again.

Borisov, discovered 2019 Aug 30, about 3au from the sun, the closest approach will be 2au

Seasons
Since earth is tilted, some parts of the earth are hotter and colder over the year. Another factor is that the orbit is elliptical, and the earth is in general, closer to the sun at some points compared to others
F = L/4pi r^2 in terms of erg s^-1 cm^-2
What happens if the area hit is not perpendicular to the sun rays? We can think about this in terms of infinitesmal right angles.
The zenith angle is the direction directly perpendicular/overhead of the ground, call theta the angle between the light and the zenith.
and dy/dy' = cos theta, where dy is the area of light, and dy' is the longest ground area.
A = dxdy
A' = dxdy/cos theta
A' = A/cos theta
F = L*cos theta/4pi r^2

On one side, for a latitude of 45 degrees, we get 45-23 = 22 nearest angle from zenith to sun, and 45+23 = 68 degrees
So the change in flux = L(cos theta1 - cos theta2) / 4pi d^2
This is significant but does this matter in terms of closeness of ellipse to the sun
Change in flux = L/4pi * (r_aphelion^2 - r_perihelion^2), which can be simplified by writing aph and peri as ratios of semimajor axis and eccentricity
For earth, this changes the flux by 0.07, which means the inclination is a much larger factor for determining flux

Central Force Problem: m1 >> m2
2 moving bodies where m1 ~ m2

Pluto Charon System, special since m1 ~ m2
There is also Nix and Hydra, 2 other moons in the system

Binary Stars
Optical/Apparent Binary: not gravitationally interacting, just a projection effect. Astrology based, very far apart but seems to us in 2D like it is.
Physical Binaries: Bound by gravity, orbiting a common center of mass.
- Visual or astrometric: Binary is resolved, and orbit is mapped by precise astrometry
- Eclipsing: Orbital Plane close to line of sight, the stars occult each other, generally unresolved.
- Spectroscopic: Unresolved, but 2 line systems are seen in the combined spectrum, with periodic and opposite doppler shifts. i.e. Each star emits spectrograms, and those spectral lines change periodically with opposite doppler shifts.

Both objects orbit about the center of mass, orbits change depending on weight ratios and ellipticity of orbits.

Reducing 2 body problem to 1 fictious body, that still orbits the CM and conserves angular momentum and energy.
Center of mass is found by solving: m1r1 + m2r2 = 0
Total mass = m1+m2
We define the reduced mass as mu = m1m2 / (m1 + m2)
Center of mass is one foci
Equal areas in equal time: dA/dt = 1/2 * L/mu
Period: p^2 = 4pi^2 / (G(m1+m2)) * a^3
Kepler didn't notice this since he only had sun and planet data, where the sun is way too big

Binaries allow us to measure masses:
If you can observe enough about the 2 orbits (distances, velocities, period), you can measure m1 + m2 and m1/m2
Complication: Inclination

3 Bodies and More
No analytic solution, most of the time
Over the entire system, angular momentum and energy is conserved
If you wait long enough, more complex dynamics can occur, chaos theory

Energy exchange between 2 bodies orbiting the sun, we use gravitational slingshot to boost velocity
Escape Velocity: v = \sqrt(2GM/r)

N body problem:
Supermassive blackhole at the center of milky way, we can track the n bodies around the black hole since we cant see it ourselves to measure it.

m1r1=m2r2
m1/m2=r2/r1, at te furthest point = a2/a1 where a's are the semimajor and semiminor axis

Tides
Caused by gravitational pull of moon, bulges on both sides of Earth (one side facing moon, and opposite tide)
2 High Tides a day
Gravitation on closer side of Earth is larger than the other side (GMm/(r-R_E)^2 and GMm/(r-R_E)^2)
Earth Moon orbit is causes centrifugal force, which points away from the moon on Earth F=m ohm^2 r where ohm is angular velocity
Force is the same since angular velocity is the same all over the earth
We know that the Centripetal force is equal to the gravitational pull of the moon at the center of the Earth
The net force is towards the earth perpendicular to Earth -> Moon line, and outwards from Earth along the Earth -> Moon line, i.e. the 2 High tides

At the point closest to Moon (A)
F = GMm(r-RE)^2 - m ohm^2 r
But we know at the center of the earth m ohm r = GMm/r^2
F = GMm(r-RE)^2 - GMm/r^2
approx = GMm/r^2 (1+2RE / r) - GMm/r^2 due to Taylor expansion 1/(1+x) approx 1-x
= GMm/r^2 * 2RE/r
How strong is it in relation to Earth Gravity
F_tide/F_grav = (2RE GM_m/r^3) / (GM_e / Re) = 10^-7, very weak compared to the gravity

We don't see tides in Lakes and Rivers and small bodies of water, the reason we see tides in oceans and seas is due to tangential forces at the low tides (little to no resistance from gravity). So the sum of all the tidal forces is creates tides.

If tidal force ever dominates over the gravity, then things will start to be pulled apart from the force

Sun also has an effect on the tides, to small effect do to the vast distance. The forces of sun and moon interact constructively (Spring Tide) and destructively (Neap Tide)

Orbit of the Earth also varies the tides, causing fortnightly tides and semi annual tides due to orbit about the sun

Earth's Rotation is faster than the Moon's orbit, the friction drags tide bulge ahead of the Moon and torques. Earth's spin is slowed and the Moon is pushed outwards to conserve angular momentum. L = mu sqrt(GMa(1-e)^2)

End State:
Pluto Charon System
Orbital Period = Pluto Spin Period = Charon Spin Period = 6.387 days, ellipticity = 0
Earth Moon System
Orbital Period = 27.32 days
Spin Period = 1 day
Moon Spin period - 27.32 days
and e = 0.05

Tidal Force
G = 2GMmR_E / r^3 = ma
So the force gives a bulge in the planet, lets calculate the height
Gravity on the bulge: g = G(M_E + rho h R_E^2) / R_E^2, where rho is the density of the material
a = 2GMR_E / r^3
g' = GM_E h / R_E^3 = hg / R_E
hg / R_E = 2M_m/M_E (R_E/r)^3 g
h/R_E =2M_m/M_E (R_E/r)^3
In the case of Earth, h = 60cm of bulge

Geosynchronous, comes above the same part of the Earth at the same time.
p^2 = 4pi^2 / G(m1+m2) * a^3
p = 23h 56 minutes
a = 42,163 km
Altitude = 35,785 km

Comms Satellite weights 4.4 metric tons
E = 1/2 E_grav = -1/2 * GM_E m/r
= -20.8 x 10^17 erg = -21 GJ

E = E_kin + E_pot = 1/2 mv^2 + GM_E m/r_i
v = 2piR_E / Period = 463 m/s
Initial energy we need for launch:
E_i = -2.74 x 10^12 erg = -274 GJ

Change in E = E_orbit - E_i = 254 GJ
Kerosene has 4.6 x 10^11 erg/g
So we need about 5,500 kg of it

Hydrostatic Equilibrium
Consider the Sun, how long would gravity take to collapse it?
v_r = dr/dt
dv_r/dt = d^2r/dt^2 = -GM_r/r^2
Define t_ff as the time for a particle to reach the center
v_r = r_0/t_ff
dv_r/dt ~ r_0/t_ff^2 ~ GM_0/r_0^2
t_ff ~ sqrt(r_0^3 / GM_0) ~ sqrt(1/G rho) where rho is the average density

Assume spherically symmetric, rho = M_0 / r_0^3
So freefall only depends on density, no need for mass and volume unless we need to find density

Sun pho ~ 1.4 g/cm^3
t_ff ~ 1 hour

For jupiter
R ~ R_odot / 10
M ~ M_odot / 1000
t_ff ~ \sqrt(1/Grho)

Sun = 1 M_odot / (4/3 pi R_odot^3)
Jupyter = 0.001 M / (4/3 pi (0.1R)^3)
t_j / t_s = \sqrt(rho_s / rho_j) = \sqrt(1) = 1
So t_ff on jupiter is the same as the sun ~ 1 hour

So why doesn't everything collapse?
Since the outwards push of pressure balanced out the inward pull of gravity
Locally we have pressure balance in hydrostatic equilibrium, we need equation of state
Globally we need energy balance, virial theorem
Source of energy: contraction, Nuclear fusion

Temperature is a state of matter, ideal gas partibles move at a dispersion of speeds (Maxwell Boltzmann distribution) arbound a certain median
1/2 mv^2 - 3/2 k_B T
E = <1/2 mv^2> = 3/2 k_B T

Pressure is P=nk_B T, where n is number density, k_B is Boltzmann constant, T is gas temperature
Using mass density rho
P = (rho/(mu m_H)) k_B T, where mu is the mean molecular weight: average mass of the molecules in the gas, in units of hydrogen atomic mass (m_H)
PV=NRT

mu for neutral hydrogen is 1m_H, pure helium is 4m_H, ionized hydrogen (0.5m_H + 0.5m_e) = 0.5m_H

Plasma of stars is well described as an ideal gas: no correlation between particles, all particles are the same energy
P= P(n,T)

Non ideal gas: correlation between particles, partibles are also waves, correlate if wavelengths overlaps:
- Fermion gas; electrons, protons, neutrons, quarks (degenerative gas)
- Boson gas: photons, gravitons, strong weak gauge bosons

Hydrostatic Equilibrium
Pressure = Force / Area
Consider a small cylinder in the sun. So balance of forces:
rho dr dA g = P_bottom dA - P_top dA
where dr is the height of the cylinder and g = GM(r) / r^2
P_top = P_bot + dP/dr dr
dP/dr = -rho g
So the change in pressure must be equal to change in gravitational pressure, i.e. pressure has to increase inwards
g also changes as radius gets smaller due to M(r)

So what is the pressure at the center of the sun?
dP / dr = -g rho = -GMrho/r^2
dP / dr = (P_surface - P_center) / (R_surface - 0) = - P_center / R_surface
P_center ~ 2.7 x 10^14 N/m^2
100x too small

it is better to integrate
integral_Psurface^Pcenter of -GMrho / r^2
P_center ~ 10^16 N/m^2
1 atm is about 10^N/m^2
So P_center = 2.3x10^11 atm

the integral has no analytical solution so people use computer simulations to calculate it
int_Psurface^Pcenter rho M(r) * -G/r^2 dr

Virial Theorem
In a bound gravitational system, long term average of KE is 1/2 PE
Hydrostatic Equilibrium implies virial equilibrium
Time for Sun to radiate away its gravitational energy is only 10 Million Years

dP/dr = - rho g
1atm = rho g h = 0.001 x 1000 x 10km, which is density of air x gravity x height of atmosphere above sea level = 10^6 dyne/cm^2
P_whale = rho g h = 1 x 1000 x 3km = 3*10^8 dynes/cm^2 ~ 300 atm

In the case of binary orbits, E_total = E_grav / 2
Energy < 0 means closed orbit, = 0 means parabolic, >1 means hyperbolic

Virial Theorem: E_total = E_grav / 2, and since E_total = E_kin + E_grav
So -2E_kin = E_grav
Orbital KE - bulk motion of objects
Thermal KE - random motions of particles (Hydrostatic Equilibrium)

Only Orbital KE: Earth-Sun, Earth-Moon, Spiral Galaxies
Only Thermal KE: Stars, Gaseous Planets, globular clusters of stars (compact collections of up to millions of stars, very random orbits, don't collapse due to pressure)
Both: Elliptical galaxies, super clusters of galaxies

dP/dr = -rho g = -GM(r)rho(r) / r^2
E_grav = -GMm/r
dF = GM_r dm_i / r^2
dE_grav = -GM_r dm_i / r
dm = 4pi r^2 dr rho
dm = sum dm_i
E_grav = -4pi G int_0^R M_r rho_r dr
rho = avg rho = m / (4/3 pi R^3)
E_grav = -3/5 GM^2 / R

M_r and rho_r are functions of r
Where 3/5 if f, and if density increases towards center: f > 3/5

E_kin = int 3/2 k_B Tn dV, if its an ideal gas
= 3/2 int_0^R P 4pi r^2 dr


What happens if the sun loses energy and contracts?
Assume sun is made of ideal gas
-2E_kin = E_grav
-3/2 k_B T = -GMm / 2R
T ~ 4x10^6 K

How long would the sun shine with no internal fuel (Kelvin Helmholtz Time)
Time to radiate E_grav given Luminosity
t_KH = fGM^2 / R_0L ~ 10Myrs

Calculating the mean free path
l_mfp [cm] length of mean free path
n [cm^3], number density of obstacles
sigma [cm^2] cross section of obstacles

To get cm:
1/n sigma
sigma^2/n
n^1/3

Try the physical argument:
Wall with balloons
Wall has area A
Darts * crosssection of area
N = nl_mfp A
So l_mfp = 1/n sigma

Time to travel distance d
t = diffusion time
t = d/c if l_mfp > d
t = d^2 / l_mfp c if l_mfp < d


