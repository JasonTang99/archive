---
course: "MAT235"
title: "MAT235 - Notes"
tags: [undergrad, notes]
---

## MAT235

15.3

$$\int_{\alpha}^{\beta}{\int_{a}^{b}{f\left( r\cos\theta,\ r\sin\theta \right)\text{r\ dr\ dθ}}}$$

$$\int_{\alpha}^{\beta}{\int_{h_{1}(\theta)}^{h_{2}(\theta)}{f\left( r\cos\theta,\ r\sin\theta \right)\text{r\ dr\ dθ}}}$$

15.4

$$mass = \lim_{k,l \rightarrow \infty}{\sum_{i = 1}^{k}{\sum_{j = 1}^{l}{\rho\left( x_{\text{ij}}^{*},\ y_{\text{ij}}^{*} \right)\Delta A}}} = \int\int\rho\left( x,y \right)\text{\ dA}$$

$$p\left( x,y \right) = \lim\frac{\Delta m}{\Delta A}$$

Where $\Delta\text{m\ and\ }\Delta A$ are mass and area

X and Y mean

$$\mu_{1} = \int_{- \infty}^{\infty}{\int_{- \infty}^{\infty}{\text{xf}\left( x,y \right)\text{dA}}}$$

$$\mu_{2} = \int_{- \infty}^{\infty}{\int_{- \infty}^{\infty}{\text{yf}\left( x,y \right)\text{dA}}}$$

15.5

$$A\left( S \right) = \int\int\sqrt{f_{x}^{2}\left( x,y \right) + f_{y}^{2}\left( x,y \right) + 1}\text{\ dA} = \int\int\sqrt{\left( \frac{\text{δz}}{\text{δx}} \right)^{2} + \left( \frac{\text{δz}}{\text{δy}} \right)^{2} + 1}\text{\ dA}$$

15.6

$$\int_{}^{}{\int_{}^{}{\int_{}^{}{f\left( x,y,z \right)\text{\ dV}}}} = \lim_{l,m,n \rightarrow \infty}{\sum_{i = 1}^{l}{\sum_{j = 1}^{m}{\sum_{k = 1}^{n}{f\left( x_{i},y_{j},z_{k} \right)\Delta V}}}}$$

15.7

Rectangular to Circular

$$r^{2} = x^{2} + y^{2},\tan\theta = \frac{y}{x},\ z = z$$

15.8

Spherical

> The length from origin $0 \leq \rho$

The angle off of the z axis $0 \leq \phi \leq \pi$

The angle off of the x axis $0 \leq \theta \leq \pi$

$$x = \rho\sin\phi\cos\theta$$

$$y = \rho\sin\phi\sin\theta$$

$$z = \rho\cos\phi$$

$$\rho^{2} = x^{2} + y^{2} + z^{2}$$

Multiply by $\rho^{2}sin\phi$ when triple integrating

15.9

$$\left| \frac{\delta\left( x,y \right)}{\delta\left( u,v \right)} \right| = \frac{\text{δx}}{\text{δu}}\frac{\text{δy}}{\text{δv}} - \frac{\text{δx}}{\text{δv}}\frac{\text{δy}}{\text{δu}}$$

$$dA = \left| \frac{\delta\left( x,y \right)}{\delta\left( u,v \right)} \right|\text{du\ dv}$$

16.1

Let $D$ be a set in $R^{2}$, vector field on $R^{2}$ is a function $F$ that assigns each $\left( x,y \right) \in D$ a vector $F\left( x,y \right)$

Let $E$ be a subset in $R^{3}$, same shit

16.2

Line Integral wrt arc length

$$\int_{C}^{}{f\left( x,y \right)\text{\ ds}} = \int_{a}^{b}{f\left( x\left( t \right),y\left( t \right) \right)\sqrt{\left( \frac{\text{dx}}{\text{dt}} \right)^{2} + \left( \frac{\text{dy}}{\text{dt}} \right)^{2}}\text{dt}}$$

Line integral wrt x

$$\int_{C}^{}{f\left( x,y \right)dx = \int_{a}^{b}{f\left( x\left( t \right),y\left( t \right) \right)x^{'}\left( t \right)\text{dt}}}$$

Same for y

Equation for line segment

$$r\left( t \right) = \left( 1 - t \right)r_{0} + tr_{1}\ for\ 0 \leq t \leq 1$$

16.3

$$\int_{C}^{}{\nabla\text{f\ dr}} = f\left( r\left( b \right) \right) - f\left( r\left( a \right) \right)$$

---

## Lec Sept 11

$$v,w \in \mathbb{R}^{n}$$

$$v = \begin{pmatrix}
v_{1} \\
v_{2} \\
\end{pmatrix}\text{\ \ \ w} = \begin{pmatrix}
w_{1} \\
w_{2} \\
\end{pmatrix}$$

$$v \cdot w = v_{1}w_{1} + v_{2}w_{2} + \ldots + v_{n}w_{n}\mathbb{\in R}$$

$$v \cdot w = \left| v \right|\left| w \right| \cdot cos\theta$$

$$2\ vectors\ v,w\ are\ perpendicular\ iff\ v \cdot w = 0$$

How is this Calc

$$\text{pro}j_{u}\left( v \right) = \left( u \cdot v \right) \cdot u$$

$$We\ know\ that\ v = w + proj_{u}(v)$$

$$Where\ w\ is\ perpendicular\ to\ u,\ and\ proj_{u}\left( v \right) = k \cdot u$$

$$v \cdot u = \left( w + k \cdot u \right) \cdot u$$

$$v \cdot u = w \cdot u + k(u \cdot u)$$

$$v \cdot u = 0 + k\left( 1 \right)$$

$$v \cdot u = k$$

$$\text{in\ }\mathbb{R}^{3}\ only,\ there\ is\ cross\ products$$

$$see\ course\ notes\ \hat{}$$

$$Matrices,\ an\ mxn\ is\ a\ rectangular\ array\ of\ numbers$$

$$\begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & \ddots & \cdots & a_{2n} \\
 \vdots & \vdots & \ddots & \vdots \  \\
a_{m1} & \cdots & \cdots & a_{\text{mn}} \\
\end{bmatrix}$$

$$nx1\ matices\ are\ vectors \in \mathbb{R}^{n}$$

$$\text{Matrix\ Operators}$$

$$Adding/Subtraction\ is\ intuitive$$

$$\text{So\ is\ scalar\ multiplication}$$

$$\text{Matrix\ Multiplication}$$

$$\text{Must\ be\ axb\ multiply\ bxc}$$

$$\text{Rows\ dotted\ with\ columns}$$

$$\begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6 \\
\end{bmatrix}\begin{bmatrix}
1 \\
 - 1 \\
2 \\
\end{bmatrix} = \begin{bmatrix}
1*1 - 2*1 + 3*2 \\
4*1 - 5*1 + 6*2 \\
\end{bmatrix} = \begin{bmatrix}
5 \\
11 \\
\end{bmatrix}$$

$$\text{given\ mxn\ Matrix\ A}$$

$$\text{given\ kxm\ Matrix\ B}$$

$$f_{A}:\mathbb{R}^{n} \rightarrow \mathbb{R}^{m}$$

$$f_{B}:\mathbb{R}^{m} \rightarrow \mathbb{R}^{k}$$

$$f_{\text{BA}}:\mathbb{R}^{n} \rightarrow \mathbb{R}^{k}$$

$$\text{look\ up\ the\ formula}$$

$$f_{A}:\mathbb{R}^{n} \rightarrow \mathbb{R}^{m}$$

$$f_{A}\ must\ be\ a\ linear\ map,\ such\ that:$$

$$f_{A}\left( v + w \right) = f_{A}\left( v \right) + f_{A}\left( w \right)$$

$$f_{A}\left( \text{cv} \right) = c \cdot f_{A}\left( v \right)$$

$$\lbrack\blacksquare()\rbrack$$

---

## Lec Sept 12

$$Multiplying\ Matrices\ A,B$$

$$A:mxn$$

$$B:kxm$$

$$C = BA$$

Row by column

We say square matrix $A$ is invertible iff $f_{A}$ is bijective

There also exists $A^{- 1}$, such that $AA^{- 1} = A^{- 1}A = I$

Null space $N\left( A \right) = 0$, all the vectors in $x \in \mathbb{R}^{n}|Ax = 0$

Columns are linearly independent

Rows are linearly independent

Determinants, only for square matrices, rectangular matrices are for cucks, written as $\det\left( A \right)\text{∈}\mathbb{R}$

$$\begin{bmatrix}
a & b \\
c & d \\
\end{bmatrix}$$

Determinant of 2x2 matrix is $ad - bc$

3x3 or larger, give up

Non zero determinants mean invertible matrix

$$\det\left( \text{AB} \right) = \det\left( A \right)\det\left( B \right)$$

$$\det\left( I_{n} \right) = 1$$

$$\det\left( A \right) \neq 0 \Leftrightarrow A\ is\ invertible$$

$$AA^{- 1} = I$$

$$\det\left( AA^{- 1} \right) = \det\left( I \right)$$

$$\det\left( A \right)\det\left( A^{- 1} \right) = 1$$

Implies that $\det\left( A \right) \neq 0$

Hard Hitting Content

Open and Closed Subsets of $\mathbb{R}^{n}$

Let $x_{0} \in \mathbb{R}^{n}$ and $r \in \mathbb{R}^{+}$

The open ball of radius $r$ centered at $x_{0}$ is $B\left( r,x_{0} \right) = \left\{ x \in \mathbb{R}^{n} \right|\ \left| x - x_{0} \right| < r\}$

Ex 1

$$B\left( 1,\ \begin{pmatrix}
0 \\
0 \\
\end{pmatrix} \right) \subset \mathbb{R}^{2}$$

$\left\{ x \in \mathbb{R}^{2} \right|\ \left| x - \begin{pmatrix}
0 \\
0 \\
\end{pmatrix} \right| < 1\}$

Everything inside a circle of radius 1 centered on the origin

$$B\left( 2,\ \begin{pmatrix}
0 \\
0 \\
0 \\
\end{pmatrix} \right) \subset \mathbb{R}^{3}$$

Everything inside a sphere with radius 2 centered on origin

Sphere $S\left( r,x_{0} \right) = \left\{ x \in \mathbb{R}^{n} \right|\ \left| x - x_{0} \right| = r\}$

A set $S \subset \mathbb{R}^{n}$ is bounded if

$$\exists r > 0\ \ \ s.t.\ \ S \subset B\left( r,\overrightarrow{0} \right)$$

$$	$$

$u^{r}\ g_{e}\text{Y\ }B_{r_{0}}$

Claim: $S$ is bounded

Pf. Take $r > 4$

Wts $S = B\left( 1,\ \begin{pmatrix}
3 \\
0 \\
\end{pmatrix} \right) \subset B\left( r,\ \begin{pmatrix}
0 \\
0 \\
\end{pmatrix} \right)\ $

Take $x \in S,\ WTS\ \left| x \right| < r$

Use triangle inequality

Distance between $\begin{pmatrix}
3 \\
0 \\
\end{pmatrix}\ $and $x$ is less than 1, call it $l$

Distance between $\begin{pmatrix}
0 \\
0 \\
\end{pmatrix}$ and $\begin{pmatrix}
3 \\
0 \\
\end{pmatrix}\ $is 3,

$\left| x \right| \leq 3 + l < 4 < r$

Let $S = \left\{ \begin{pmatrix}
x \\
x \\
\end{pmatrix}|\ x \in \mathbb{R} \right\} \subset \mathbb{R}^{2}$

Show that $S$ is unbounded

It's a line that has no bounds **BOUNDLESS**

Cannot cover the whole set cause it goes to infinite

*DO AS EXERCISE*

If $S \subset \mathbb{R}^{n}$, we denote $S^{c}$ the complement of $S$

Where $S^{c} = \{ x \in \mathbb{R}^{n}|x \notin S\}$

*Show that if* $S$ *is bounded then* $S^{c}$ *is unbounded*

*Give an example of* $S$ *where both* $S$ *and* $S^{c}$ *is unbounded*

---

## Lec Sept 17

Imagine a set $S$ on xy plane, given $x_{0},\ x_{1},\ x_{2}$ which are in $S$, on the boundrary of $S$ and outside of $S$, respectively

Zooming in on $x_{0}$ will eventually give an image of only points in $S$

Zooming in on $x_{1}$will always give an image with points both in and out of $S$, doesn't matter how much you magnify

Zooming in on $x_{2}$ will eventually give an image with only points not in $S$

Can use BALLS $B\left( \epsilon,\ x_{0} \right)$ and $B\left( \epsilon,\ x_{1} \right)$ with $\epsilon \rightarrow 0$

Definition

We say that $x_{0} \in S^{\text{interior}} \Leftrightarrow \exists\epsilon\ s.t.\ B\left( \epsilon,\ x_{0} \right) \in S$

We say that $x_{1} \in \delta S^{\text{boundary}} \Leftrightarrow \forall\epsilon\mathbb{\in R,\ }B\left( \epsilon,x_{1} \right) \cap S \neq \varnothing,\ B\left( \epsilon,x_{1} \right) \cap S^{c} \neq \varnothing\ $

Define closure of $S$:

$$\overline{S} = \left\{ x\mathbb{\in R} \right|B\left( \epsilon,\ x \right) \cap S \neq \varnothing\forall\epsilon > 0\} = Sinterior \cup S\hat{}boundary$$

Theorem

For any set in $\mathbb{R}^{m}$

$$S^{\text{interior}} \subseteq S \subseteq S^{\text{closure}}$$

Every point in $S$ is either in the interior or the boundary

Proof

$S^{\text{interior}} \subseteq S:$

Assume $x \in S^{\text{interior}}$

Choose $\epsilon > 0\ \ s.t.\ \ B\left( \epsilon,x \right) \subset S$

$x$ is in the center of the ball, $x \in B\left( \epsilon,x \right) \subset S$

$S \subseteq S^{\text{closure}}:$

Use $\overline{S} = \left\{ x\mathbb{\in R} \right|B\left( \epsilon,\ x \right) \cap S \neq \varnothing\forall\epsilon > 0\}$

Every point in $S$ is either in the interior or the boundary:

Suppose $x \in S$, but not in interior (cause otherwise we are done)

Since $x \in S$, it will always intersect $S$, meaning that we are on the boundary

Theorem $\delta S = \delta(S^{c})$

Proof:

Write down the definition of boundary for $S^{c}$ and use the fact that $\left( S^{c} \right)^{c} = S$

Find $S^{\text{int}},\ \delta S\ and\ \overline{S}$

Take Open interval $\left( 0,1 \right)$

$$S^{\text{int}} = \left\{ x\mathbb{\in R} \middle| 0 < x < 1 \right\}$$

$\delta S = 0,1$

$\overline{S} = \left\{ x\mathbb{\in R} \middle| 0 \leq x \leq 1 \right\}$

Take $S = \left\{ \left( x,y \right) \in \mathbb{R}^{2} \middle| x > 0,\ x \geq y \right\}$

$\delta S = \left\{ \left( x,x \right) \middle| x \geq 0 \right\} \cup \left\{ \left( 0,y \right) \middle| y < 0 \right\}$

Take $S\mathbb{= Q \subset R}$

$S^{\text{int}} = \varnothing$

Any small ball is an open interval and therefore is not contained in $S$

$\text{δS}\mathbb{= R}$

Definition

$S$ is open if $S = S^{\text{int}}$

$S$ is closed if $S = \overline{S}$

There are sets that are both open and closed

The open ball $B(r,x_{0})$ is open, $\left\{ x \in \mathbb{R} \right|\ \left| x - x_{0} \right| < r\}$

Every point in $S$ is in the interior (definition of open)

Can show $\exists\epsilon$ such that a small ball is contained within $S$ by a triangle inequality,

HINT: use $\epsilon < \ r - |x - x_{0}|$

---

## Lec Sept 18

$$S^{\text{int}} \subseteq S \subseteq \overline{S}$$

A set $S$ in $R^{m}$ is open if $S = S^{\text{int}}$

Closed if $S = \overline{S}$

Theorem

Any open ball $B\left( r,x_{0} \right) \in R^{n}$ is open

Proof

Take $S = B\left( r,x_{0} \right) = \left\{ x \in R^{n} \right|\text{\ \ }\left| x - x_{0} \right| < r\}$

WTS $S = S^{\text{int}}$

We already have $S^{\text{int}} \subseteq S$

So just need to show, $x \in S \Rightarrow x \in S^{\text{int}}$

Other words, $\exists\epsilon > 0\ \ s.t.\ \ B\left( \epsilon,\ x \right) \in S$

Take $\epsilon < r - |x - x_{0}|$

Fix $x$ $\in S$

Choose any $0 < x < r - \left| x - x_{0} \right|$

WTS $B\left( \epsilon,x \right) \in S$

Choose $x_{1} \in B\left( \epsilon,x \right)$

We know

$\left| x - x_{1} \right| < \epsilon$

$\left| x_{0} - x \right| < r$

Triangle inequality

$\left| x_{1} - x_{0} \right| \leq \left| x_{0} - x \right| + \left| x - x_{1} \right|$

$$\left| x_{1} - x_{0} \right| \leq \epsilon + \left| x - x_{1} \right|$$

> By definition

$$\left| x_{1} - x_{0} \right| \leq \epsilon + \left| x - x_{1} \right| < r$$

So $B\left( \epsilon,x \right) \in S$

There are sets that are both open and closed, only 2 of them

1.  $S = \mathbb{R}^{n}$

2.  $S = \varnothing$

Some sets are neither open nor closed

-   Ex. $\left\lbrack 0,1 \right)\mathbb{\in R}$

Theorem

$S$ is open $\Leftrightarrow S^{c}$ is closed

Proof

In the book

Theorem

$S_{1},S_{2}$ is open $\Rightarrow S_{1} \cup S_{2}$ and $S_{1} \cap S_{2}$ are both open

Proof ($S_{1} \cap S_{2})$

Take $x \in S_{1} \cap S_{2}$

WTS $\exists\epsilon > 0\ \ s.t.\ \ B\left( \epsilon,\ x \right) \in S_{1} \cap S_{2}$

You can find a ball of small enough $\epsilon_{1}$ in $S_{1}$ to fit

Same with $\epsilon_{2}$ in $S_{2}$

Take $\epsilon = min\{\epsilon_{1},\epsilon_{2}\}$

Limits of functions of several variables

Let $S \in R^{n}$

Consider function $f:S \rightarrow R^{k}$

We say that

$$\lim_{x \rightarrow a}{f(x)} = L \Leftrightarrow \forall\epsilon > 0,\ \exists\delta > 0,\ \ \ s.t.\ \ \ x \in S \land 0 < \left| x - a \right| < \delta \Rightarrow \left| f\left( x \right) - L \right| < \epsilon$$

(\*) $\forall\delta > 0,\ \exists x \in S\ \ s.t.\ \ 0 < \left| x - a \right| < \delta$

Definition is very similar to that for functions $f:R \rightarrow R$

> Difference is $\left| x - a \right|$ is the distance between vectors in $R^{n}$, also known as the Euclidean length of the vector $x - a \in R^{n}$
>
> Similarly, $\left| f\left( x \right) - L \right|$ is the Euclidean length of $f\left( x \right) - L$ in $R^{k}$

Theorem

Let $f_{1}:S \rightarrow R^{k}$ and $f_{2}:S \rightarrow R^{k}$

$\underset{x \rightarrow a}{l\text{im}}{f_{1}\left( x \right)} = L_{1}$

$\lim_{x \rightarrow a}{f_{2}(x)} = L_{2}$

$$\lim_{x \rightarrow a}{\lbrack f_{1}\left( x \right) + f_{2}(x)\rbrack} = L_{1} + L_{2}$$

$$\lim_{x \rightarrow a}{\lbrack f_{1}\left( x \right)*f_{2}(x)\rbrack} = L_{1}L_{2}$$

Proof for addition

Take $\epsilon > 0$

WTS $\exists\delta > 0$ s.t. $\left| f_{1}\left( x \right) - f\left( x_{2} \right) - L_{1} - L_{2} \right| < \epsilon$

$if\ x \in S \land 0 < \left| x - a \right| < \delta$

Choose $\delta_{1},\delta_{2}\ $s.t. $\ \left| f_{1}\left( x \right) - L_{1} \right| < \frac{\epsilon}{2}\ $and $\left| f_{2}\left( x \right) - L_{2} \right| < \frac{\epsilon}{2}$

Take $\delta = min\{\delta_{1},\delta_{2}\}$

Use triangle inequality

$$\left| f_{1}\left( x \right) - f\left( x_{2} \right) - L_{1} - L_{2} \right| < \left| f_{1}\left( x \right) - L_{1} \right| + \ \left| f_{2}\left( x \right) - L_{2} \right|$$

So the inequality is satisfied

---

## Lec Sept 19

Limits and Continuity

Let $S \in R^{n}$

Consider function $f:S \rightarrow R^{k}$

We say that

$$\lim_{x \rightarrow a}{f(x)} = L \Leftrightarrow \forall\epsilon > 0,\ \exists\delta > 0,\ \ \ s.t.\ \ \ x \in S \land 0 < \left| x - a \right| < \delta \Rightarrow \left| f\left( x \right) - L \right| < \epsilon$$

Where $L \in R^{k}$

Since $S \rightarrow R^{k}$

We can write

$$f\left( x \right) = \begin{bmatrix}
f_{1}\left( x \right) \\
 \vdots \\
f_{k}\left( x \right) \\
\end{bmatrix},\ where\ f_{1},\ldots,f_{k}:S \rightarrow R$$

$f_{1},\ldots,f_{k}$ are known as the component functions of $f$

$$L = \begin{bmatrix}
L_{1} \\
 \vdots \\
L_{k} \\
\end{bmatrix}$$

$$\lim_{x \rightarrow a}{f(x)} = L \Leftrightarrow \lim_{x \rightarrow a}{f_{j}(x)} = L_{j}$$

Show that this limit doesn't exists:

$$\lim_{\left( x,y \right) \rightarrow (0,0)}\frac{\text{xy}}{x^{2} + y^{2}}$$

Consider limits$\left( x,y \right) \rightarrow (0,0)$ where $(x,y)$ lies on a fixed line

Consider points of the form $(x,0)$ as $x \rightarrow 0$

$$f\left( x,0 \right) = \frac{x \cdot 0}{x^{2} + 0} = 0$$

$$\lim_{x \rightarrow 0}{f(x,0)} = \lim_{x \rightarrow 0}0 = 0$$

Consider points of the form $\left( x,x \right)$ as $x \rightarrow 0$

$$f\left( x,x \right) = \frac{x \cdot x}{2x^{2}} = \frac{1}{2}$$

$$\lim_{x \rightarrow 0}{f(x,x)} = \frac{1}{2}$$

Since the limits do not match up, we know that the limit does not exist

If $\lim_{\left( x,y \right) \rightarrow (0,0)}{f(x,y)} = L\ $

Then $\lim_{x \rightarrow 0}{f(x,mx)} = L$ for any choice of $m$

$$f\left( x,y \right) = 1,\ if\ y > x^{2}\ or\ y < - x^{2}$$

$$= 0\ otherwis$$

Limit DNE

Continuity

If $S \subseteq R^{n}$, a function $f:S \rightarrow R^{n}$ is continuous at $a \in S$, if

$$\forall\epsilon > 0,\ \exists\delta > 0,\ \ \ s.t.\ \ \ x \in S\text{\ and\ }\left| x - a \right| < \delta \Rightarrow \left| f\left( x \right) - f(a) \right| < \epsilon$$

If continuous at every $a$, then is continuous function

Continuity + Open/Closed Sets

$f:R^{n} \rightarrow R^{k}$, $f\left( x \right)$ is continuous iff $\forall open\ set\ U \subset R^{k},$ the set of $\{ x \in R^{n}|f\left( x \right) \in U\}$ is open

Iff for every closed set $K \subset R^{k}$ the set $\{ x \in R^{n}|f\left( x \right) \in K\}$ is closed

Can use this to determine quickly if certain sets are open or closed

$$S = \left\{ \left( x,y \right) \in R^{2} \middle| 0 < \sin\left( x^{2} + y^{2} \right) < 1 \right\}$$

Take $f\left( x,y \right) = \sin\left( x^{2} + y^{2} \right)$

Since $f(x,y)$ is continuous, the set $S$ is open, cause $f\left( x,y \right) \subset (0,1)$

---

## Lec Oct 17

$$\frac{x^{2}}{2} - y^{2} - 3z^{2} = - 4$$

$$Cone:\frac{x^{2}}{2} + y^{2} - z^{2} = 0$$

$$Hyperboloid\ of\ one\ sheet:\frac{x^{2}}{2} + y^{2} - z^{2} = 1$$

$$Hyperboloid\ of\ two\ sheets:\frac{x^{2}}{2} + y^{2} - z^{2} = - 1$$

$$\frac{x^{2}}{2} - y^{2} - 3z^{2} = - 4 \Rightarrow y^{2} + 3^{2} - \frac{x^{2}}{2} = 4$$

So hyperboloid of 1 sheet, which looks like a squished cylinder

Chapter 13

Space Curve: function $\mathbb{R \rightarrow}\mathbb{R}^{n}$ set of terminal points of the vectors

Ex.

$$f\left( t \right) = < 1 + t,\  - 1 + 2t,\ 2 + 3t >$$

$$f:\mathbb{R \rightarrow}\mathbb{R}^{n}$$

$f\left( - 1 \right) = < 0, - 3, - 1 >$

$f\left( 0 \right) = < 1, - 1,\ 2 >$

Solution set is the line passing through $f\left( 0 \right)$ and parallel to the slope vector $\left( 1,2,3 \right)$

Ex. Helix

$$\overrightarrow{r}\left( t \right) = < \cos t,\sin t,\ t >$$

$$\overrightarrow{r}\left( 0 \right) = \left( 1,0,0 \right)$$

$$\overrightarrow{r}\left( \frac{\pi}{4} \right) = \left( \frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}},\frac{\pi}{4} \right)\ $$

$$\overrightarrow{r}\left( \frac{\pi}{2} \right) = \left( 0,1,\frac{\pi}{2} \right)$$

Makes a helix looking thingy, since $x,y$ make a circle and $z$ just keeps going up

Ex

Parameterization the intersection of the surface $z = \frac{x^{2}}{2} + \frac{y^{2}}{\ 3}$ and the plane $z = 5$

Like a tall bowl cutting through a plane

$\text{Let\ }$

$$5 = \frac{x^{2}}{2} + \frac{y^{2}}{3} \Rightarrow \left( \frac{x}{\sqrt{10}} \right)^{2} + \left( \frac{y}{\sqrt{15}} \right)^{2} = 1$$

So

$$x = \sqrt{10}\cos\theta$$

$$y = \sqrt{15}\sin\theta$$

$$z = 5$$

Ex.

Parametrize the intersection curve of the surface $z = x + y$ and the plane $x + y = 1$

Bowl intersect plane of $y = 1 - x$ stretched along z-axis, creating a parabola

Let $x = t \Rightarrow y = 1 - t \Rightarrow z = t^{2} + \left( 1 - t \right)^{2} = 2t^{2} - 2t + 1$

Fix $t$ to a value and write the others in terms of it

Ex.

Hyperbolic cosine $\cosh x = \frac{e^{x} + e^{- x}}{2},\ also\sinh x = \ \frac{e^{x} - e^{- x}}{2}$

$$\left( \cosh x \right)^{2} - \left( \sinh x \right)^{2} = 1$$

Parameterize

$$x^{2} - y^{2} = 1$$

$$Let\ y = t \Rightarrow x^{2} = 1 + t^{2} \Rightarrow x = \pm \sqrt{1 + t^{2}}$$

Let $x = \left( \cosh\theta \right)^{2}$ and $y = \left( \sinh\theta \right)^{2}$

Then the equation works out

Ex.

Parametrize the intersection curve of the surface $z = x^{2} - y^{2}$ and the plane $z = 2$

Let $2 = x^{2} - y^{2}$

Take $y = \sqrt{2}\sinh t$

Take $x = \sqrt{2}\cosh t$

---

## Lec Oct 24

$$\int_{a}^{b}{\left| r^{'}\left( t \right) \right|\text{dt}}$$

$$dS = \left| r^{'}\left( t \right) \right|\text{dt}$$

$$r\left( t \right) = \left( \cos t,\sin t,\ t \right)$$

Reparametrize $r(t)$ by arc length parameter

$$S\left( t \right) = \int_{0}^{t}\left| r^{'}\left( z \right) \right|\text{dz\ }$$

$$r^{'}\left( t \right) = \left( - \sin t,\cos t,\ 1 \right)$$

$$\left| r^{'}\left( t \right) \right| = \sqrt{\sin^{2}t + \cos^{2}t + 1} = \sqrt{2}$$

$$S\left( t \right) = \int_{0}^{t}{\sqrt{2}\text{dz}} = \sqrt{2}t$$

$$S = \sqrt{2}t$$

$$r\left( t \right) = r\left( \frac{S}{\sqrt{2}} \right)$$

Motion, velocity and acceleration in Space

Let $r\left( t \right)$ be a position vector of a particle

$v\left( t \right) = r'(t)$

$a\left( t \right) = r''(t)$

Let $a\left( t \right) = \left( 2,6t,12t^{2} \right)$

$v\left( 0 \right) = \left( 1,0,0 \right)$

$r\left( 0 \right) = \left( 0,1, - 1 \right)$

$v\left( t \right) = \int\left( 2,6t,12t^{2} \right)dt + C = \left( 2t + 1,3t^{2},4t^{3} \right)$

$r\left( t \right) = \left( t^{2} + t,\ t^{3} + 1,t^{4} - 1 \right)$

Baseball hit 3ft above, initial speed $80\sqrt{2}$ and angle $\theta = \frac{\pi}{4}$, neglect forces aside from gravity

Find position and velocity vectors between time hit and first touches ground

Acceleration vector $a\left( t \right) = (0, - 32)$

Velocity vector $v\left( t \right) = (c_{1},\  - 32t + c_{2})$

$$v\left( 0 \right) = (80,\ 80)$$

$$v\left( t \right) = \left( 80,80 - 32t \right)$$

$$r\left( t \right) = \left( 80t + c_{1},\  - 16t^{2} + 80t + c_{2} \right)$$

$$r\left( 0 \right) = \left( 0,3 \right)$$

$$r\left( t \right) = \left( 80t,\  - 16t^{2} + 80t + 3 \right)$$

Find time when $y = 0$

$$- 16t^{2} + 80t + 3 = 0$$

$$t = \frac{5}{2} + \frac{\sqrt{103}}{4}$$

How far do ball go

$$r\left( \frac{5}{2} + \frac{\sqrt{103}}{4} \right)$$

How fast do ball go

$$v\left( \frac{5}{2} + \frac{\sqrt{103}}{4} \right)$$

Wow

Max Height, solve $v_{y} = 0$