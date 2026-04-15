---
course: "MAT223"
title: "MAT223 - Notes"
tags: [undergrad, notes]
---

## Lec Jan 8

$$x_{1} + 3x_{2} + x_{3} = 2$$

$$x_{1} + 4x_{2} + 3x_{3} = 1$$

$$x_{1} + x_{2} = 6$$

$$\begin{bmatrix}
1 & 3 & 1 \\
1 & 4 & 3 \\
1 & 1 & 0 \\
\end{bmatrix}$$

This a a 3x3 matrix

Known as the coefficient matrix

$\left\lbrack \begin{matrix}
1 & 3 & 1 \\
1 & 4 & 3 \\
1 & 1 & 0 \\
\end{matrix}\text{\ \ }\begin{matrix}
: \\
: \\
: \\
\end{matrix}\text{\ \ }\begin{matrix}
2 \\
1 \\
6 \\
\end{matrix} \right\rbrack$

This is a 3x4 matrix

An $n*m$ matrix is a grid of numbers organized into n rows and m columns

$$\left\lbrack \begin{matrix}
1 & 1 & 1 \\
0 & 1 & 1 \\
0 & 0 & 7 \\
\end{matrix}\text{\ \ }\begin{matrix}
: \\
: \\
: \\
\end{matrix}\ \begin{matrix}
5 \\
9 \\
155 \\
\end{matrix} \right\rbrack$$

Want to row reduce this system:

$$\begin{bmatrix}
1 & 3 & 1 & 2 \\
1 & 4 & 3 & 1 \\
1 & 1 & 0 & 6 \\
\end{bmatrix}\text{\ \ \ \ \ }\begin{matrix}
(1) \\
(2) \\
(3) \\
\end{matrix}$$

Step 1 remove $x_{1}$ from (2) and (3)

$$R2 - R1$$

$$R3 - R1$$

$$\begin{bmatrix}
1 & 3 & 1 & 2 \\
0 & 1 & 2 & - 1 \\
0 & - 2 & - 1 & 4 \\
\end{bmatrix}\text{\ \ \ \ \ }\begin{matrix}
(1) \\
(2) \\
(3) \\
\end{matrix}$$

$$R1 - 3R2$$

$$R3 + 2R2$$

$$\begin{bmatrix}
1 & 0 & - 5 & 5 \\
0 & 1 & 2 & - 1 \\
0 & 0 & 3 & 2 \\
\end{bmatrix}\text{\ \ \ \ \ }\begin{matrix}
(1) \\
(2) \\
(3) \\
\end{matrix}$$

$$Rearrage\ (3)$$

$$\begin{bmatrix}
1 & 0 & - 5 & 5 \\
0 & 1 & 2 & - 1 \\
0 & 0 & 1 & 2/3 \\
\end{bmatrix}\text{\ \ \ \ \ }\begin{matrix}
(1) \\
(2) \\
(3) \\
\end{matrix}$$

$$R1 + 5R3$$

$$R2 - 2R3$$

$$\begin{bmatrix}
1 & 0 & 0 & \frac{15}{3} + \frac{2*5}{3} \\
0 & 1 & 0 & - \frac{3}{3} - \frac{2*2}{3} \\
0 & 0 & 1 & 2/3 \\
\end{bmatrix}\text{\ \ \ \ \ }\begin{matrix}
(1) \\
(2) \\
(3) \\
\end{matrix}$$

$$\begin{bmatrix}
1 & 0 & 0 & \frac{25}{3} \\
0 & 1 & 0 & - \frac{7}{3} \\
0 & 0 & 1 & \frac{2}{3} \\
\end{bmatrix}\text{\ \ \ \ \ }\begin{matrix}
(1) \\
(2) \\
(3) \\
\end{matrix}$$

> If matrices $A,\ B$ have augmented matrixes for the system of linear equation (1) and (2), the if either matrix can be transformed into each other by only using steps of form 1,2,3 then (1) and (2) have the same set of solutions

The following matrix

$$\begin{bmatrix}
0 & 0 & 1 & 2 & 3 \\
1 & 2 & 4 & 1 & 1 \\
1 & 2 & 1 & 0 & 0 \\
\end{bmatrix}$$

Step 1:

Get a 1 in the top of the left column and get 0 for the rest of the column

$$Swap\ R1,\ R3$$

$$\begin{bmatrix}
1 & 2 & 1 & 0 & 0 \\
1 & 2 & 4 & 1 & 1 \\
0 & 0 & 1 & 2 & 3 \\
\end{bmatrix}$$

$$R2 - R1$$

$$\begin{bmatrix}
1 & 2 & 1 & 0 & 0 \\
0 & 0 & 3 & 1 & 1 \\
0 & 0 & 1 & 2 & 3 \\
\end{bmatrix}$$

$$Swap\ R2,\ R3$$

$$\begin{bmatrix}
1 & 2 & 1 & 0 & 0 \\
0 & 0 & 1 & 2 & 3 \\
0 & 0 & 3 & 1 & 1 \\
\end{bmatrix}$$

$$R3 - 3R2$$

$$\begin{bmatrix}
1 & 2 & 1 & 0 & 0 \\
0 & 0 & 1 & 2 & 3 \\
0 & 0 & 0 & - 5 & - 8 \\
\end{bmatrix}$$

$$x_{4} = 8/5$$

$$x_{3} = - 1/5\ $$

$$x_{1} + {2x}_{2} = 1/5$$

$$x_{2} = free$$

$$x_{1} = \frac{1}{5} - 2x_{2}$$

---

## Lec Jan 10

$$A_{\text{echelon}} = \begin{bmatrix}
0 & \blacksquare & x & x & c \\
0 & 0 & \blacksquare & x & c \\
0 & 0 & 0 & \blacksquare & c \\
\end{bmatrix}$$

A matrix is in echelon form if

All non zero rows are above any rows of all zeroes

Each leading entry $\blacksquare$ is in a column to the right of any leading entries above it

Every entry below a leading entry is zero

(Point 2 implies point 3)

$$A_{\text{reduced\ }\text{echelon}} = \begin{bmatrix}
0 & 1 & 0 & 0 & c \\
0 & 0 & 1 & 0 & c \\
0 & 0 & 0 & 1 & c \\
\end{bmatrix}$$

Reduced echelon form if it is in echelon form

Every leading entry is a 1

Every leading entry is in a column of zeroes aside from itself

Every matrix is row equivalent to a unique reduced echelon matrix

Put this bitch into its place

$$\begin{bmatrix}
1 & 1 & 5 & 1 \\
1 & 2 & 7 & 0 \\
2 & - 1 & 4 & 1 \\
\end{bmatrix}$$

$$R2 - R1$$

$$R3 - 2R1$$

$$\begin{bmatrix}
1 & 1 & 5 & 1 \\
0 & 1 & 2 & - 1 \\
0 & - 3 & - 6 & - 1 \\
\end{bmatrix}$$

$$R1 - R2$$

$$R3 + 3R2$$

$$\begin{bmatrix}
1 & 1 & 5 & 1 \\
0 & 1 & 2 & - 1 \\
0 & 0 & 0 & - 4 \\
\end{bmatrix}$$

Is the augmented matrix for a linear system consistent?

No cause $0 + 0 + 0 \neq - 4$

$$\begin{bmatrix}
1 & 1 & 5 & 1 \\
0 & 1 & 2 & - 1 \\
0 & 0 & 0 & - 4 \\
\end{bmatrix}$$

$$R3 = - \frac{1}{4}R3$$

$$\begin{bmatrix}
1 & 1 & 5 & 1 \\
0 & 1 & 2 & - 1 \\
0 & 0 & 0 & 1 \\
\end{bmatrix}$$

$$R2 + R3$$

$$R1 - R3$$

$$\begin{bmatrix}
1 & 1 & 5 & 0 \\
0 & 1 & 2 & 0 \\
0 & 0 & 0 & 1 \\
\end{bmatrix}$$

$$R1 - R2$$

$$\begin{bmatrix}
1 & 0 & 3 & 0 \\
0 & 1 & 2 & 0 \\
0 & 0 & 0 & 1 \\
\end{bmatrix}$$

Definition:

> A pivot position in matrix A is a location in A corresponding to a leading 1 in the reduced echelon form of A
>
> A pivot column is a column in A that contains a pivot position
>
> A pivot is a nonzero entry in a pivot position that is used to create zeroes in other positions via row reduction

---

## Lec Jan 12

$$B^{'} = \begin{bmatrix}
1 & x & x & x & x \\
0 & 0 & 2 & x & x \\
0 & 0 & 0 & 3 & x \\
\end{bmatrix}$$

Let B be the coefficient matrix of a linear system L and that B has a pivot point on each row, Is L consistent?

Yes, the augmented matrix will also have pivot points in every row, but no pivot position in the last column so an echelon form of the augmented matrix have a WW of the form

$$\lbrack 0\ldots x\ldots.0\ \ b\rbrack$$

$$\begin{bmatrix}
1 & 2 & 3 & 4 \\
0 & 1 & 1 & 2 \\
1 & 0 & - 1 & 1 \\
1 & 1 & 2 & 0 \\
\end{bmatrix}$$

$$R3 - R1$$

$$R4 - R1$$

$$\begin{bmatrix}
1 & 2 & 3 & 4 \\
0 & 1 & 1 & 2 \\
0 & - 2 & - 4 & - 3 \\
0 & - 1 & - 1 & - 4 \\
\end{bmatrix}$$

$$R3 + 2R2$$

$$R4 + R2$$

$$\begin{bmatrix}
1 & 2 & 3 & 4 \\
0 & 1 & 1 & 2 \\
0 & 0 & - 2 & 1 \\
0 & 0 & 0 & - 2 \\
\end{bmatrix}$$

This is echelon form

Corresponds to augmented matrix with inconsistent matrix

$$\begin{bmatrix}
1 & 2 & 3 & 4 \\
0 & 1 & 1 & 2 \\
0 & 0 & - 2 & 1 \\
0 & 0 & 0 & - 2 \\
\end{bmatrix}$$

We have 4 pivot positions here

Reduced echelon has to have a 1 in each pivot position and 0 in the rest of that pivot column

$$\begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1 \\
\end{bmatrix}$$

Theorem

A linear system inconsistent iff the last column of the augmented matrix is a pivot column

Proof

Idea: Linear system is inconsistent iff Last column of augmented matrix is a pivot column

We know that the linear system is inconsistent iff $\exists$ row of the echelon form of the augmented matrix of the form $\lbrack 0\ldots 0\ \ b\rbrack$

Let L be a linear system with augmented matrix A. Let B be the reduced echelon form of A

WTS Linear system is inconsistent $\Rightarrow$ Last column of augmented matrix is a pivot column

Assume that L is inconsistent

Then any echelon form of A has a row of the form $\lbrack 0\ldots 0\ \ b\rbrack$

Therefore B has a row of $\lbrack 0\ldots 0\ \ 1\rbrack$

Therefore the last column of B has a leading 1

Therefore the last column of B is a pivot column

Therefore the last column of A is a pivot column

WTS Linear system is inconsistent $\Leftarrow$ Last column of augmented matrix is a pivot column

Assume Last column of augmented matrix is a pivot column

Then the last column of B is a pivot column

Since B is a reduced row echelon matrix, this last column has a leading 1.

Therefore B has a row of the form $\lbrack 0\ldots 0\ \ 1\rbrack$ and by theorem, L is inconsistent

Vectors

Matrixes with only 1 column

$\overline{v} = \begin{bmatrix}
1 \\
2 \\
3 \\
\end{bmatrix}$

$\mathbb{R}^{2}$ is the space of $2x1$ matrices or 2 element vectors

$\mathbb{R}^{2} = \left\{ \begin{bmatrix}
w_{1} \\
w_{2} \\
\end{bmatrix}:w_{1},w_{2}\mathbb{\in R} \right\}\ $

Generally, we can write $\mathbb{R}^{n} = \left\{ \begin{bmatrix}
w_{1} \\
w_{2} \\
 \vdots \\
w_{n} \\
\end{bmatrix}:w_{1},w_{2}\ldots w_{n}\mathbb{\in R} \right\}$

Operations

Vector addition

> $w = \begin{bmatrix}
> w_{1} \\
> w_{2} \\
> \end{bmatrix},\ \ v = \begin{bmatrix}
> v_{1} \\
> v_{2} \\
> \end{bmatrix}$

$w + v = \begin{bmatrix}
w_{1} + v_{1} \\
w_{2} + v_{2} \\
\end{bmatrix}$

Scalar multiplication

$c \in \mathbb{R,\ }w = \begin{bmatrix}
w_{1} \\
w_{2} \\
\end{bmatrix}$

$cw = \begin{bmatrix}
cw_{1} \\
{cw}_{2} \\
\end{bmatrix}$

---

## Lec Jan 15

$$\overrightarrow{v} = \begin{bmatrix}
v_{1} \\
v_{2} \\
 \vdots \\
v_{n} \\
\end{bmatrix}\text{\ \ \ }\overrightarrow{w} = \begin{bmatrix}
w_{1} \\
w_{2} \\
 \vdots \\
w_{n} \\
\end{bmatrix}$$

Vector Addition

$$\overrightarrow{v}\  + \ \overrightarrow{w} = \begin{bmatrix}
v_{1} + w_{1} \\
v_{2} + w_{2} \\
 \vdots \\
v_{n} + w_{n} \\
\end{bmatrix}$$

Scalar multiplication

$$c\overrightarrow{v} = \begin{bmatrix}
{cv}_{1} \\
{cv}_{2} \\
 \vdots \\
{cv}_{n} \\
\end{bmatrix}$$

Linear combination of vectors

Given $v_{1},v_{2}\ldots v_{p}$ and real numbers $c_{1},c_{2}\ldots c_{p}$

Linear combination:

$c_{1}v_{1},c_{2}v_{2}\ldots c_{p}v_{p}$

Zero vector is filled with zeroes obviously

$$\overrightarrow{0} = \begin{bmatrix}
0 \\
0 \\
 \vdots \\
0 \\
\end{bmatrix}\ $$

Determine linear combination of

$$\overrightarrow{a_{1}} = \begin{bmatrix}
1 \\
 - 2 \\
0 \\
\end{bmatrix}\text{\ \ \ }\overrightarrow{a_{2}} = \begin{bmatrix}
0 \\
5 \\
5 \\
\end{bmatrix}\text{\ \ \ }\overrightarrow{a_{3}} = \begin{bmatrix}
2 \\
0 \\
8 \\
\end{bmatrix}\text{\ \ \ }\overrightarrow{b} = \begin{bmatrix}
2 \\
 - 1 \\
6 \\
\end{bmatrix}$$

WTS $\exists x_{1},x_{2},x_{3}\mathbb{\in R}$

$$x_{1}\begin{bmatrix}
1 \\
 - 2 \\
0 \\
\end{bmatrix} + x_{2}\begin{bmatrix}
0 \\
5 \\
5 \\
\end{bmatrix} + x_{3}\begin{bmatrix}
2 \\
0 \\
8 \\
\end{bmatrix} = \begin{bmatrix}
2 \\
 - 1 \\
6 \\
\end{bmatrix}$$

$$\begin{bmatrix}
x_{1} + 2x_{3} \\
 - 2x_{1} + 5x_{2} \\
5x_{2} + 8x_{3} \\
\end{bmatrix} = \begin{bmatrix}
2 \\
 - 1 \\
6 \\
\end{bmatrix}$$

Vector equation has a solution iff its components is equate

$$\begin{bmatrix}
1 & 0 & 2 & 2 \\
 - 2 & 5 & 0 & - 1 \\
0 & 5 & 8 & 6 \\
\end{bmatrix}$$

$$R2 + 2R1$$

$$\begin{bmatrix}
1 & 0 & 2 & 2 \\
0 & 5 & 4 & 3 \\
0 & 5 & 8 & 6 \\
\end{bmatrix}$$

$$R3 - R2$$

$$R2 = R2/5$$

$$\begin{bmatrix}
1 & 0 & 2 & 2 \\
0 & 1 & 4/5 & 3/5 \\
0 & 0 & 4 & 3 \\
\end{bmatrix}$$

$$R3 = R3/4$$

$$\begin{bmatrix}
1 & 0 & 2 & 2 \\
0 & 1 & 4/5 & 3/5 \\
0 & 0 & 1 & 3/4 \\
\end{bmatrix}$$

$$R2 - R3*4/5$$

$$R1 - 2R3$$

$$\begin{bmatrix}
1 & 0 & 0 & 2 - \frac{3}{2} \\
0 & 1 & 0 & \frac{3}{5} - \frac{3}{4}*\frac{4}{5} \\
0 & 0 & 1 & \frac{3}{4} \\
\end{bmatrix}$$

$$\begin{bmatrix}
1 & 0 & 0 & 1/2 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & \frac{3}{4} \\
\end{bmatrix}$$

Spans of vectors

Given $v_{1},v_{2}\ldots v_{p} \in \mathbb{R}^{n}$

The span of Given $v_{1},v_{2}\ldots v_{p}$ is the set of all vectors in $\mathbb{R}^{n}$ that can be within

Span $\left\{ \overrightarrow{v_{1}},\overrightarrow{v_{2}}\ldots\overrightarrow{v_{p}} \right\} = \{\overrightarrow{w} \in \mathbb{R}^{n}|$

> Span of zero vector still returns the zero vector, every other vector gives a infinite result

Geometry of Vectors in $\mathbb{R}^{n}$

In $\mathbb{R}^{2}$

We define the length of a vector $\overrightarrow{v} = \begin{bmatrix}
{\overrightarrow{v}}_{1} \\
{\overrightarrow{v}}_{2} \\
\end{bmatrix}$ by

$\left| \left| \overrightarrow{v} \right| \right| = \sqrt{{\overrightarrow{v}}_{1} + {\overrightarrow{v}}_{2}}$

> The length of a vector as we've defined it is the length of the corresponding arrow in the geometric picture (just calculate the length of the line using Pythagorean)

---

## Lec Feb 6

Linear Transformations

Super position principle

$$T:\mathbb{R}^{n} \rightarrow \ \mathbb{R}^{m}$$

Is linear, then the superposition principle is satisfied

$$T\left( c_{1}x_{1} + \ldots + c_{k}x_{k} \right) = c_{1}T\left( x_{1} \right) + \ldots + c_{k}T(x_{k})$$

$$T\left( \text{lin\ combo} \right) = a\ linear\ combo$$

$$T\left( x \right) = T\left( \text{Ix} \right) = T\left( \left\lbrack e_{1}\ldots e_{n} \right\rbrack\begin{bmatrix}
x_{1} \\
 \vdots \\
x_{n} \\
\end{bmatrix} \right)$$

$$= T\left( x_{1}e_{1}\ldots x_{n}e_{n} \right)$$

$$= x_{1}T\left( e_{1} \right) + \ldots + x_{n}T(e_{n})$$

$$= \left\lbrack T\left( e_{1} \right) + \ldots T\left( e_{n} \right) \right\rbrack\begin{bmatrix}
x_{1} \\
 \vdots \\
x_{n} \\
\end{bmatrix}$$

A transformation $T:\mathbb{R}^{n} \rightarrow \ \mathbb{R}^{m}\ $is linear iff its induced by an mxn matrix A, in which case:

$$A = \left\lbrack T\left( e_{1} \right) + \ldots T\left( e_{n} \right) \right\rbrack$$

$$T\left( \begin{bmatrix}
x_{1} \\
x_{2} \\
x_{3} \\
\end{bmatrix} \right) = \lbrack x_{3}\rbrack$$

$$\begin{bmatrix}
0 \\
0 \\
1 \\
\end{bmatrix}$$

$$T\left( \begin{bmatrix}
x_{1} \\
x_{2} \\
x_{3} \\
\end{bmatrix} \right) = \begin{bmatrix}
0 \\
0 \\
\end{bmatrix}\ $$

$$A = \begin{bmatrix}
0 & 0 & 0 \\
0 & 0 & 0 \\
\end{bmatrix}$$

Since A must be of m x n, where m is the output, n is input

So m=2, n=3

$$T\left( \begin{bmatrix}
x_{1} \\
x_{2} \\
\end{bmatrix} \right) = \begin{bmatrix}
x_{1} \\
1 \\
\end{bmatrix}$$

$$T\left( 0 \right) = \begin{bmatrix}
0 \\
1 \\
\end{bmatrix}$$

So not linear

We want the output to be outputting values of degree 1 polynomials with no constants, otherwise its not linear

$$x \in \mathbb{R}^{2},,\ T\left( x \right) = R_{\theta}(x)$$

Rotation by $\theta$ ccw

$$R_{\theta}\left( e_{1} \right) = \begin{bmatrix}
\cos\left( \theta \right) \\
\sin\left( \theta \right) \\
\end{bmatrix}$$

Where $e_{1}$ is on the x axis

Just simple trig

$$R_{\theta}\left( \overrightarrow{x} \right) = \begin{bmatrix}
\cos\left( \theta \right) & - \sin\left( \theta \right) \\
\sin\left( \theta \right) & \cos\left( \theta \right) \\
\end{bmatrix}$$

Find matrix of transformation $Q_{m}$ reflects about the line $y = mx$

Find easy special cases:

$$m = 0$$

Easy since just reflection over x-axis

$Q_{m}$ made up of few pieces

Rotate the mx line to the x-axis and then do the simple shit, then do the rotate back

So rotate by $- \theta$

$$R_{- \theta}$$

Do the transformation $T$ that flips over the x-axis

$$T$$

Unrotate everything

$$R_{\theta}$$

$$Q_{m}\left( x \right) = R_{\theta}\left( T\left( R_{- \theta}\left( x \right) \right) \right)$$

$$Q_{m}\left( x \right) = R_{\theta}\left( T\left( \begin{bmatrix}
\cos\left( \theta \right) & \sin\left( \theta \right) \\
 - \sin\left( \theta \right) & \cos\left( \theta \right) \\
\end{bmatrix}\begin{bmatrix}
x_{1} \\
x_{2} \\
\end{bmatrix} \right)\  \right)\ $$

$$Q_{m}\left( x \right) = R_{\theta}\left( T\left( \begin{bmatrix}
x_{1}\cos\left( \theta \right) + x_{2}\sin\left( \theta \right) \\
 - x_{1}\sin\left( \theta \right) + x_{2}\cos\left( \theta \right) \\
\end{bmatrix} \right)\  \right)$$

$$T\left( x \right) = \begin{bmatrix}
1 & 0 \\
0 & - 1\  \\
\end{bmatrix}\begin{bmatrix}
x_{1} \\
x_{2} \\
\end{bmatrix}$$

$$Q_{m}\left( x \right) = R_{\theta}\left( \begin{bmatrix}
1 & 0 \\
0 & - 1\  \\
\end{bmatrix}\begin{bmatrix}
x_{1}\cos\left( \theta \right) + x_{2}\sin\left( \theta \right) \\
 - x_{1}\sin\left( \theta \right) + x_{2}\cos\left( \theta \right) \\
\end{bmatrix}\  \right)$$

$$Q_{m}\left( x \right) = R_{\theta}\left( \begin{bmatrix}
x_{1}\cos\left( \theta \right) + x_{2}\sin\left( \theta \right) \\
x_{1}\sin\left( \theta \right) - x_{2}\cos\left( \theta \right) \\
\end{bmatrix}\  \right)$$

$$Q_{m}\left( x \right) = \begin{bmatrix}
\cos\left( \theta \right) & - \sin\left( \theta \right) \\
\sin\left( \theta \right) & \cos\left( \theta \right) \\
\end{bmatrix}\begin{bmatrix}
x_{1}\cos\left( \theta \right) + x_{2}\sin\left( \theta \right) \\
x_{1}\sin\left( \theta \right) - x_{2}\cos\left( \theta \right) \\
\end{bmatrix}$$

$$Q_{m}\left( x \right) = \begin{bmatrix}
x_{1}\cos^{2}\left( \theta \right) + x_{2}\cos\left( \theta \right)\sin\left( \theta \right) - x_{1}\sin^{2}\left( \theta \right) + x_{2}\cos\left( \theta \right)\sin\left( \theta \right) \\
x_{1}\sin\left( \theta \right)\cos\left( \theta \right) + x_{2}\sin^{2}{(\theta)} + x_{1}cos(\theta)\sin\left( \theta \right) - x_{2}\cos^{2}\left( \theta \right) \\
\end{bmatrix}$$

$$Q_{m}\left( x \right) = \begin{bmatrix}
x_{1}\left( \cos^{2}\left( \theta \right) - \sin^{2}\left( \theta \right) \right) + 2x_{2}\cos\left( \theta \right)\sin\left( \theta \right) \\
x_{2}\left( \sin^{2}\left( \theta \right) - \cos^{2}\left( \theta \right) \right) + 2x_{1}\cos\left( \theta \right)\sin\left( \theta \right) \\
\end{bmatrix}$$

$$Q_{m} = \begin{bmatrix}
\cos^{2}\left( \theta \right) - \sin^{2}\left( \theta \right) & 2\cos\left( \theta \right)\sin\left( \theta \right) \\
2\cos\left( \theta \right)\sin\left( \theta \right) & \sin^{2}\left( \theta \right) - \cos^{2}\left( \theta \right) \\
\end{bmatrix}\begin{bmatrix}
x_{1} \\
x_{2} \\
\end{bmatrix}$$

$$\cos\left( \theta \right) = \frac{1}{\sqrt{1 + m^{2}}}$$

$$\sin\left( \theta \right) = \frac{m}{\sqrt{1 + m^{2}}}$$

$$Q_{m} = \frac{1}{1 + m^{2}}\begin{bmatrix}
1 - m^{2} & 2m \\
2m & m^{2} - 1 \\
\end{bmatrix}\begin{bmatrix}
x_{1} \\
x_{2} \\
\end{bmatrix}$$

Onto and One to One

$T:\mathbb{R}^{n} \rightarrow \ \mathbb{R}^{m}$ is onto if $\forall b \in \mathbb{R}^{m},\ \exists x \in \mathbb{R}^{n}\text{\ s.t.\ \ T}\left( x \right) = b$

We want the range of $T$ to be equal to the codomain

$T:\mathbb{R}^{n} \rightarrow \ \mathbb{R}^{m}$ is one to one if $\forall b \in \mathbb{R}^{m}\ $is an image of at most 1 $x \in \mathbb{R}^{n}$

Alternatively,

One to one iff $x_{1} \neq x_{2} \Rightarrow T\left( x_{1} \right) \neq T\left( x_{2} \right)$

Theorem

Let $T:\mathbb{R}^{n} \rightarrow \ \mathbb{R}^{m}$ be linear

Then $T$ is one to one iff

$$T\left( x \right) = 0 \Rightarrow x = 0$$

Assume T is one to one

This means that $T\left( x \right) = 0$ must have at most 1 output

We already know that it has a solution, $x = 0$, therefore $x = 0$ is the only solution

Assume T is not one to one

Then

$$\exists b \in \mathbb{R}^{m},\ s.t.\ \ b = T\left( x_{1} \right)and\ b = T\left( x_{2} \right)\text{and\ }x_{1} \neq x_{2}$$

$$0 = b - b = T\left( x_{1} \right) - T\left( x_{2} \right) = T(x_{1} - x_{2})$$

Since $x_{1} - x_{2} \neq 0$, therefore there must exist at least one more solution

Another Theorem

Let $T:\mathbb{R}^{n} \rightarrow \ \mathbb{R}^{m}$ be linear

Let $A$ be its standard matrix

(1) $T:\mathbb{R}^{n} \rightarrow \ \mathbb{R}^{m}$ is onto iff columns of A span $\mathbb{R}^{m}$

(2) $T:\mathbb{R}^{n} \rightarrow \ \mathbb{R}^{m}$ is one to one iff columns of A are independent

\(1\)

$T$ is onto iff $\forall b \in \mathbb{R}^{m},\ \exists x \in \mathbb{R}^{n}\text{\ s.t.\ T}\left( x \right) = b$

This is iff $Ax = b$ is solvable

This is iff columns of $A$ span $\mathbb{R}^{m}$

\(2\)

$T$ is one to one iff $T\left( x \right) = 0 \Rightarrow x = 0$

This is iff $Ax = 0 \Rightarrow x = 0$

This is iff $Ax = 0$ only has the trivial solution

This is iff columns of $A$ are independent

$$T\left( \begin{bmatrix}
x_{1} \\
x_{2} \\
\end{bmatrix} \right) = \begin{bmatrix}
3x_{1} + x_{2} \\
5x_{1} + 7x_{2} \\
x_{1} + 3x_{2} \\
\end{bmatrix}$$

$$A = \begin{bmatrix}
3 & 1 \\
5 & 7 \\
1 & 3 \\
\end{bmatrix}$$

Need a pivot in every row, so number of columns must be geq to number of rows, so it doesn't span $\mathbb{R}^{m}$ and is not onto

$$A = \begin{bmatrix}
1 & 0 \\
0 & 1 \\
0 & 0 \\
\end{bmatrix}$$

A is not homogenous since no free variables so only the trivial solution exists

Therefore T is one to one

Matrix Stuff Chapter 2

$$A = \begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
 \vdots & \vdots & \ddots & \vdots \\
a_{m1} & a_{m2} & \cdots & a_{mn} \\
\end{bmatrix}$$

$$A = \lbrack a_{\text{ij}}\rbrack$$

$$1 \leq i \leq m$$

$$1 \leq j \leq n$$

This is of the size m x n

Matrix is diagonal if $a_{\text{ij}} = 0$ for $i \neq j$

So everything off the main diagonal line is 0

So $\lbrack\pi\ \ 0\rbrack$ is diagonal

$$A = \left\lbrack a_{\text{ij}} \right\rbrack,\ \text{\ \ a}_{\text{ij}} = 2^{i - j}$$

$$1 \leq i \leq 3$$

$$1 \leq j \leq 2$$

Size of 3 by 2

$$A = \begin{bmatrix}
1 & \frac{1}{2} \\
2 & 1 \\
4 & 2 \\
\end{bmatrix}$$

$$A = \left\lbrack a_{\text{ij}} \right\rbrack,\ \text{\ \ a}_{\text{ij}} = \pi^{i^{j}}$$

$$A = \begin{bmatrix}
\pi & \pi \\
\pi^{2} & \pi^{4} \\
\end{bmatrix}$$

Matrix Equality

$A = B$ iff $\forall i,j,\ \ \ a_{\text{ij}} = b_{\text{ij}}$

$$A = \left\lbrack a_{\text{ij}} \right\rbrack$$

$$B = \left\lbrack b_{\text{ij}} \right\rbrack$$

Must be of the same size

$$\begin{bmatrix}
1 & 1 \\
0 & 1 \\
\end{bmatrix} \neq \begin{bmatrix}
1 & 0 \\
0 & 1 \\
\end{bmatrix}$$

These are equivalent (REF and RREF)

But they are not EQUAL

Equal does not equal equivalent

$$\lbrack\blacksquare()\rbrack$$

$$\lbrack\blacksquare()\rbrack$$

$$\lbrack\blacksquare()\rbrack$$

---

## Lec Feb 26

$$A = LU$$

L is the lower triangle

$$L = \begin{bmatrix}
1 & 0 & 0 & \cdots & 0 \\
x & 1 & 0 & \cdots & 0 \\
x & x & 1 & \cdots & 0 \\
 \vdots & \vdots & \vdots & \ddots & \vdots \\
x & x & x & \cdots & 1 \\
\end{bmatrix}$$

I have $L$ and $U$ such that $LU = A$

$$Ax = b$$

$$\left( \text{LU} \right)x = b$$

$$L\left( \text{Ux} \right) = b$$

So we have

$$Ly = b$$

$$Ux = y$$

Which is equivalent but easily to solve

$$Ax = b$$

$$A = \begin{bmatrix}
3 & - 7 & - 2 & 2 \\
 - 3 & 5 & 1 & 0 \\
6 & - 4 & 0 & - 5 \\
 - 9 & 5 & 5 & 12 \\
\end{bmatrix} = LU = \begin{bmatrix}
1 & 0 & 0 & 0 \\
 - 1 & 1 & 0 & 0 \\
2 & - 5 & 1 & 0 \\
 - 3 & 8 & 3 & 1 \\
\end{bmatrix}\begin{bmatrix}
3 & - 7 & - 2 & 2 \\
0 & - 2 & - 1 & 2 \\
0 & 0 & - 1 & 1 \\
0 & 0 & 0 & - 1 \\
\end{bmatrix}$$

$$Ly = b$$

$$\begin{bmatrix}
1 & 0 & 0 & 0 \\
 - 1 & 1 & 0 & 0 \\
2 & - 5 & 1 & 0 \\
 - 3 & 8 & 3 & 1 \\
\end{bmatrix}\begin{bmatrix}
y_{1} \\
y_{2} \\
y_{3} \\
y_{4} \\
\end{bmatrix} = \begin{bmatrix}
 - 9 \\
5 \\
7 \\
11 \\
\end{bmatrix}$$

$$y_{1} = - 9$$

$$9 + y_{2} = 5$$

Blah blah blah same shit

This is known as forward substitution, no row reduction

$$Ux = y$$

$$\begin{bmatrix}
3 & - 7 & - 2 & 2 \\
0 & - 2 & - 1 & 2 \\
0 & 0 & - 1 & 1 \\
0 & 0 & 0 & - 1 \\
\end{bmatrix}\begin{bmatrix}
x_{1} \\
x_{2} \\
x_{3} \\
x_{4} \\
\end{bmatrix} = \begin{bmatrix}
 - 9 \\
 - 4 \\
5 \\
1 \\
\end{bmatrix}$$

$$x_{4} = \  - 1$$

$$- x_{3} - 1 = 5$$

$$x_{3} = - 6$$

$$- 2x_{2} + 6 + 2\left( - 1 \right) = - 4$$

$$x_{2} = 4$$

$$3x_{1} - 7\left( 4 \right) - 2\left( - 6 \right) + 2\left( - 1 \right) = - 9$$

$$x_{1} = 3$$

AKA back substitution

$$\begin{bmatrix}
k & i & l & l \\
m & e & & \\
n & o & w & \\
\end{bmatrix}$$

How to find $L$ and $U$

Assume $A$ can be reduced without doing interchanges

Ie. We take rows of $A$ moving from leftmost to clear rows beneath

So $E_{k}\ \ldots\ E_{2}E_{1}A = U$

All of the $E_{n}$ must be lower triangles

$$A = E_{1}^{- 1}E_{2}^{- 1}\ldots E_{k}^{- 1}U$$

Since the inverse of matrixes retain their type, these are still lower triangles

Lower triangle \* Another lower triangle = Lower triangles

So the $E_{1}^{- 1}E_{2}^{- 1}\ldots E_{k}^{- 1}$must be the $L$

$$A = E_{1}^{- 1}E_{2}^{- 1}\ldots E_{k}^{- 1}U = LU$$

$$L = \left( E_{1}E_{2}\ldots E_{k} \right)^{- 1}$$

$$E_{1}E_{2}\ldots E_{k}L = I$$

$$A = \begin{bmatrix}
\begin{matrix}
2 & 4 & - 1 & 5 & - 2 \\
 - 4 & 5 & 3 & - 8 & 1 \\
2 & - 5 & - 4 & 1 & 8 \\
 - 6 & 0 & 7 & - 3 & 1 \\
\end{matrix} \\
\end{bmatrix}$$

$$\text{REF}\left( A \right) = \begin{bmatrix}
\begin{matrix}
2 & 4 & - 1 & 5 & - 2 \\
0 & 5 & 3 & - 8 & 1 \\
0 & - 5 & - 4 & 1 & 8 \\
0 & 0 & 7 & - 3 & 1 \\
\end{matrix} \\
\end{bmatrix}$$

$$L = \begin{bmatrix}
1 & 0 & 0 & 0 \\
 - 2 & 1 & 0 & 0 \\
1 & - 3 & 1 & 0 \\
 - 3 & 4 & 2 & 1 \\
\end{bmatrix}$$