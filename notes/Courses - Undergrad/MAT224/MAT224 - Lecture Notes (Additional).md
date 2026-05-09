---
course: "MAT224"
title: "MAT224 - Lecture Notes (Additional)"
tags: [undergrad, lecture]
---

## Lec Sept 11

MAT224

Coordinate invariance: things should not depend on how they are viewed, a piece of chalk thrown is the viewed from multiple coordinate planes should match up if we were about to switch between the coordinate systems

$\exists!$ Means there exists unique

Vector Spaces

A vector is (to a first approximation) a geometric object represented as an arrow

Parallelogram rule for planar vectors (tail to tip)

Fix origin $O(0,0)$

Associativity

$$\left( x + y \right) + z = x + \left( y + z \right)$$

Commutativity

$$x + y = y + x$$

Existence of an additive identity

$$\exists 0\ s.t.\ 0 + x = x$$

Existence of additive inverse

$$\forall x,\ \exists - x,\ x + \left( - x \right) = 0$$

Distribution of scalar Multiplication over addition

$$\forall c\mathbb{\in R,\ }c\left( x + y \right) = cx + cy$$

Distribution of addition over scalar multiplication

$$\forall c,d\mathbb{\in R,\ }\left( c + d \right)x = cx + dx$$

$$\forall c,d\mathbb{\in R,\ }c\left( \text{dx} \right) = \left( \text{cd} \right)x$$

$$\forall x,\ 1 \cdot x = x$$

The properties of planar vectors capture what planar vectors are like

Consider $F\left( \mathbb{R} \right) = \left\{ \text{functions\ in}\mathbb{\text{\ R\ }} \right\}$

$$+ \left( f,g \right) = \left( f + g \right)\left( x \right) = f\left( x \right) + g\left( x \right)$$

$$x\left( c,f \right) = \left( \text{cf} \right)\left( x \right) = cf(x)$$

In this way, function space acts like planar vectors, in the sense that the properties hold

**Real Vector Spaces (RVS):** Set $V$ with operations

$$+ :V + V \rightarrow V$$

$$x\mathbb{:R}xV \rightarrow V$$

Satisfying:

$$\forall x,y,z \in V,\ x + \left( y + z \right) = \left( x + y \right) + z$$

$$\forall x,y \in V,\ x + y = y + x$$

$$\exists 0 \in V,\ 0 + x = x\ \ \ \forall x \in V$$

$$\forall x \in V,\ \exists - x,\ \ \left( - x \right) + x = 0$$

$$\forall x,y \in V,\ \forall c\mathbb{\in R,\ }c\left( x + y \right) = cx + cy$$

$$\left( c + d \right)x = cx + dx\ \ \forall x \in V,\ \forall c,d\mathbb{\in R}$$

$$\forall x \in V,\ \forall c,d\mathbb{\in R,\ }c\left( \text{dx} \right) = \left( \text{cd} \right)x$$

$$1x = x\ \ \forall x \in V$$

$$\mathbb{R}^{n} = \{ x_{1},\ \ldots,\ x_{n}|x_{i}\mathbb{\in R\}}$$

Is $\mathbb{R}$ a vector space ($\mathbb{R}^{1}$)? Yes

Is $\mathbb{Q}$ a vector space? No, $1 \cdot \pi = \pi\mathbb{\notin Q}$

Is $P_{n}\left( \mathbb{R} \right) = \left\{ a_{0} + a_{1}x + \ldots + a_{n}x^{n} \middle| a\mathbb{\in R} \right\}$ polynomials of max degree $n$? Yes

$\mathbb{R}_{+}^{n} = \{\left( x_{1},\ldots,\ x_{n} \right)|x_{i} \geq 0\}$? No, $- x \notin \mathbb{R}_{+}^{n}$

$\mathbb{R}_{+} = \left\{ x\mathbb{\in R} \middle| x > 0 \right\}$ where $x + y = xy,\ cx = x^{c}$?

$$x + \left( y + z \right) = x + \left( \text{yz} \right) = x\left( \text{yz} \right) = \left( \text{xy} \right)z = \left( x + y \right) + z$$

$$x + y = xy = yx = y + x$$

$$1 + x = 1x = x$$

$$x + \frac{1}{x} = x \cdot \frac{1}{x} = 1(Same\ as\ above)$$

$$c\left( x + y \right) = c\left( \text{xy} \right) = \left( \text{xy} \right)^{c} = x^{c}y^{c} = x^{c} + y^{c} = cx + cy$$

$$\left( c + d \right)x = x^{c + d} = x^{c}x^{d} = x^{c} + x^{d} = cx + dx$$

$$c\left( \text{dx} \right) = cx^{d} = \left( x^{d} \right)^{c} = x^{\text{dc}} = x^{\text{cd}} = \left( \text{cd} \right)x$$

$$1x = x^{1} = x$$

Some of the properties are rigid

Let $V$ be a RVS,

1.  0 vector is unique

2.  $\forall x \in V,\ 0x = 0$

3.  Additive Inverse ($- x$) is unique

4.  $\forall x \in V,\ c\mathbb{\in R,\ \ \ }\left( - c \right)x = - cx$

```{=html}
<!-- -->
```
(1) Suppose $x + 0 = x + 0\sim = x\ \forall x \in V$

$$0 = 0 + 0\sim = 0\sim + 0 = 0\sim$$

(2) $0x = \left( 0 + 0 \right)x = 0x + 0x$

$$0x + \left( - 0x \right) = 0x + 0x + \left( - 0x \right)$$

$$0 = 0x$$

(3) Suppose $\forall x \in V,\ x + \left( - x \right) = \left( - x\sim \right) + x = 0$

$$- x = - x + 0 = - x + \left( x + \left( - x\sim \right) \right) = \left( - x + x \right) + \left( - x\sim \right) = 0 + \left( - x\sim \right) = - x\sim$$

(4) $0 = 0x = \left( c - c \right)x = cx + \left( - c \right)x$

Definitions: Let $V$ be a RVS, and $W \subseteq V$

Then $W$ is a vector subspace of $V$ if its a vector space using the same operations as $V$

$$\text{Define\ }C^{k}\left( \mathbb{R} \right) = \left\{ \text{functions\ on}\mathbb{\text{\ R\ }}\text{whose\ kth\ derivative\ is\ continuous} \right\}$$

$$C\left( \mathbb{R} \right) = C^{0}\left( \mathbb{R} \right)$$

$$C^{k}\left( \mathbb{R} \right) \subset C^{l}\left( \mathbb{R} \right),\ k > l$$

$$C^{\infty}\left( \mathbb{R} \right) = \cap_{k}^{\infty}\mathbb{(R)}$$

These are smooth functions

$$P_{n}\left( \mathbb{R} \right) \subset C^{\infty}\left( \mathbb{R} \right)$$

Theorem

$V$ is a RVS, $W \subset V$ is nonempty, then $W$ is a subspace iff $x + cy \in W,\ \forall x,y \in W,\ c\mathbb{\in R}$

If $\text{W\ }$is a subspace then if $x,y \in W$ and $c\mathbb{\in R}$, then $cy \in W \rightarrow x + cy \in W$

If $x + cy \in W$, set $c = 0$ so closed under addition, set $x = 0$ so closed under multiplication, set$c = - 1,\ y = x,\ $so that $x - x = 0 \in W$

We get the other axioms automatically, $W$ is subspace

$$W = \left\{ f \in C\left( \mathbb{R} \right) \middle| f\left( \pi \right) = 0 \right\}$$

$$Given\ f,g \in W,\ f\left( \pi \right) = g\left( \pi \right) = 0$$

$$W = \left\{ f \in C\left( \mathbb{R} \right) \middle| f\left( e \right) = e \right\}$$

$$\left( f + cg \right)\left( e \right) = f\left( e \right) + c \cdot g\left( e \right) = e + c \cdot e = let\ c = 1 = 2e \neq e$$

$$W = \left\{ x \in \mathbb{R}^{n} \middle| x_{1} \geq 0,\ \ldots,\ x_{n} \geq 0 \right\}$$

$$W = \left\{ x_{1},\ldots,x_{n} \in \mathbb{R}^{n} \middle| a_{1}x_{1} + \ldots + a_{n}x_{n} = 0 \right\}$$

Let $V$ be a RVS, and let $V_{1},V_{2}$ be nonempty subspaces of $V$, then $W = \cap_{k = 1}^{\infty}V_{k}$ is also a subspace

Suppose $x,y \in W\ and\ c\mathbb{\in R}$

Then $x,y \in V_{i}\ \ \ \forall i$

Then $x + cy \in V_{i}\ \ \ \forall i\ $since $V_{i}$ are subspaces

Then $x + cy \in W$

$$\text{Q.E.D.}$$

$$V = \{\left( x_{1},\ldots,x_{n} \right)|a_{1}x_{1} + \ldots + a_{n}x_{n} = 0\}$$

$\text{Mat}\left( m,n\mathbb{,R} \right) = M\left( m,n\mathbb{,R} \right) = \mathbb{R}^{m,n} = \mathbb{R}^{\text{mxn}} = \{$matrices of size mxn with $\mathbb{R}$ entries}

$S$ is a subset of rvs $V$

A linear combination of vectors of $S_{1},\ \ldots,\ S_{n} \in S$

$$a_{1}s_{1} + \ldots + a_{n}s_{n}\ \forall a_{i}\mathbb{\in R}$$

If $S \neq \varnothing$ then the set of all linear combos of $S$ is $\text{span}\left\{ S \right\}$

If $W = span\left\{ S \right\}$, we say $W$ is generated by $S$

All spans are subspaces

If $V$ is a vector space, $S$ is a non empty subset

Then $W = span\{ S\}$ is a subspace

Let $x,y \in W$

$$x = a_{1}s_{1} + \ldots + a_{n}s_{n}$$

$$y = b_{1}s_{1} + \ldots + b_{n}s_{n}$$

$$x + cy = a_{1}s_{1} + \ldots + a_{n}s_{n} + c\left( b_{1}s_{1} + \ldots + b_{n}s_{n} \right)$$

$$x + cy = \left( a_{1} + cb_{1} \right)\left( s_{1} + \ldots + s_{n} \right)$$

Therefore $x + cy \in span\{ S\}$

$S = \{ 1,x,x^{2},\ldots,\ x^{n}\}$ then $\text{span}\left\{ S \right\} = P_{n}\left( \mathbb{R} \right)$

Definition Let $W_{1},\ W_{2}$ be subspaces of vector space $V$

$$W_{1} + W_{2} = \left\{ w_{1} + w_{2} \middle| w_{1} \in W_{1},\ w_{2} \in W_{2} \right\}$$

$$W_{1} = span\left\{ 1,e^{x} \right\}$$

$$W_{2} = span\{ x^{2},\ cosx\}$$

$$W_{1} + W_{2} = \ span\{ 1,e^{x},\ x^{2},\ cosx\}$$

Let $W_{1} = span\left\{ S_{1} \right\},\ W_{2} = span\{ S_{2}\}$, for $S_{1},S_{2} \in V$

Then $W_{1} + W_{2} = span\{ S_{1} \cup S_{2}\}$

Pf.

$$W_{1} + W_{2} \supset span\{ S_{1} \cup S_{2}\}$$

If $x \in span\{ S_{1} \cup S_{2}\}$

Then $x = a_{1}s_{1} + \ldots + a_{n}s_{n} + b_{1}t_{1} + \ldots + b_{m}t_{m}$

So $x$ is made of 2 things, one from $W_{1}$ and one from $W_{2}$

Therefore $x \in W_{1} + W_{2}$

And $W_{1} + W_{2} \supset span\{ S_{1} \cup S_{2}\}$

$$W_{1} + W_{2} \subset span\{ S_{1} \cup S_{2}\}$$

If $x \in W_{1} + W_{2}$

$$then\ x = a_{1}s_{1} + \ldots + a_{n}s_{n} + b_{1}t_{1} + \ldots + b_{m}t_{m}$$

Then x is in the $span\{ S_{1} \cup S_{2}\}$

$W_{1} \cup W_{2}$ is a subspace when one is contained in another

---

## Lec Sept 18

Definition (Subspaces)

$$W_{1} + W_{2} = \left\{ w_{1} + w_{2} \right|\ w_{1} \in W_{1},\ w_{2} \in W_{2}\}$$

Cannot subtract

Theorem

$W_{1},W_{2}$ are subspaces of $V$ and $W \subset V$ is a subspace

Such that $W_{1} \cup W_{2} \subset W$

Then $W_{1} + W_{2} \subset W$

So $W_{1} + W_{2}$ is smallest subspace containing $W_{1} \cup W_{2}$

Since IF you contain union, you must contain the plus

Let $W_{1} = span\left\{ e_{1} \right\},\ W_{2} = span\{ e_{2}\}$

The union is just the 2 lines (x and y axis)

$R^{3}$ contains this, but its not the smallest subspace

$R^{2}$ contains it and no other subspace smaller can contain $W_{1} \cup W_{2}$

And $R^{2} = W_{1} + W_{2}$

Proof

$w_{1} \in W_{1},w_{2} \in W_{2}$

Meaning

$w_{1},w_{2} \in W_{1} \cup W_{2} \subset W$

i.e. $w_{1},w_{2} \in W$

But $W$ is a subspace

So $w_{1} + w_{2} \in W$

But $w_{1},w_{2}$ are arbitrary elements of $W_{1},W_{2}$

Holds for all in $W_{1},W_{2}$

i.e. $W_{1} + W_{2} \subset W$

Theorem

$W_{1} + W_{2}$ is a subspace when both are

Proof

Let $v,w \in W_{1} + W_{2}$

$w = w_{1} + w_{2},\ v = v_{1} + v_{2}$

$w_{1},v_{1} \in W_{1}$

$w_{2},v_{2} \in W_{2}$

$aw + bv = a\left( w_{1} + w_{2} \right) + b\left( v_{1} + v_{2} \right)$

$= \left( aw_{1} + bv_{1} \right) + \left( aw_{2} + bv_{2} \right) \in W_{1} + W_{2}$

Independence Basis, Dimension

Suppose $S \subset V$, $S = \left\{ x_{i} \right\}_{i = 1}^{n}$

With $a_{1}x_{1} + \ldots + a_{n}x_{n} = 0$

If this is true with $a_{i}$ not ALL zero, then $S$ is linearly dependent, else is independent

If $a_{1}x_{1} + \ldots + a_{n}x_{n} = 0$

Means $a_{1} = \ldots = a_{n} = 0$

$\left\{ x_{i} \right\}_{i = 1}^{n}$ is linearly independent

Suppose $S = \left\{ x_{i} \right\}_{i = 1}^{n}$ is dependent

$a_{1}x_{1} + \ldots + a_{n}x_{n} = 0$

Say that $a_{n} \neq 0$

$$x_{n} = - \sum_{i = 1}^{n - 1}{\frac{a_{i}}{a_{n}}x_{i}}\ $$

So then any combination

$$v = b_{1}x_{1} + \ldots + b_{n}x_{n} = b_{1}x_{1} + \ldots + b_{n - 1}x_{n - 1} + b_{n}\left( - \sum_{i = 1}^{n - 1}{\frac{a_{i}}{a_{n}}x_{i}}\  \right)$$

$$= \left( b_{1} - \frac{b_{n}a_{i}}{a_{n}} \right)x_{1} + \ldots + \left( b_{n - 1} - \frac{b_{n}a_{n - 1}}{a_{n}} \right)x_{n - 1}$$

Big thing can be split into all of them

If $x_{i}$ are dependent, then the combinations are reducible

If $0 \in S$, then $S$ cannot be independent, since $\pi 0 + 0s_{1} + \ldots + 0s_{n} = 0$

$$\{ e^{t},\ e^{2t}\}$$

$$ae^{t} + be^{2t} = 0$$

$$- \frac{a}{b} \neq e^{t}$$

Meaning that $b = 0$

Which in turn means $a = 0$

$$\left\{ sinx,\ cosx \right\}$$

$$asinx + bcosx = 0$$

Assume $\text{cosx} \neq 0$

$$atanx + b = 0$$

$$tanx = - \frac{b}{a}$$

Tan is a function so it only holds for certain x's

Meaning $a = 0$

Then it follows that $b = 0$

Basis

A set $\beta \subset W,$ where $W$ is a subspace of $V$ is a basis for $W$ if its an independent spanning set

Ie. $\text{span}\left\{ \beta \right\} = W$, $\beta$ is independent

Examples

$V = P_{n}\mathbb{(R)}$ and $S = \{ 1,x,\ldots,x^{n}\}$

$\text{span}\left\{ S \right\} = P_{n}\mathbb{(R)}$

To show independence, $\left( * \right)\ a_{0}1 + a_{1}x + a_{2}x^{2} + \ldots + a_{n}x^{n} = 0$

$$\frac{d^{n}}{dx^{n}}\left( * \right) = n!a_{n} = 0$$

Therefore $a_{n} = 0$

$$\left( * \right)\ a_{0}1 + a_{1}x + a_{2}x^{2} + \ldots + a_{n - 1}x^{n - 1} = 0$$

$$\frac{d^{n - 1}}{dx^{n - 1}}\left( * \right) = (n - 1)!a_{n - 1} = 0$$

Therefore $a_{n - 1} = 0$

...

$$\left( * \right)\ 1a_{0} = 0$$

Therefore $a_{0} = 0$

Therefore

$$a_{0} = a_{1} = \ldots = a_{n} = 0$$

So $S$ is independent and is Basis for $P_{n}\left( \mathbb{R} \right)$

Basis is a language for a vector space

If $V$ is a vector space and $S$ is nonempty, $S \subset V$

> $S$ is a basis iff $\forall v \in V$ has unique representation (linear combination) in terms of the vectors of $S$

Proof

If $S$ is a basis then $\text{span}\left\{ S \right\} = V$

$$v = a_{1}s_{1} + \ldots + a_{n}s_{n}$$

We only care about if the representation is unique

$$v = a_{1}s_{1} + \ldots + a_{n}s_{n} = b_{1}s_{1} + \ldots + b_{n}s_{n}$$

$$\left( a_{1} - b_{1} \right)s_{1} + \ldots + \left( a_{n} - b_{n} \right)s_{n} = 0$$

$$a_{1} = b_{1},\ a_{n} = b_{n}$$

$
$

$$v = a_{1}s_{1} + \ldots + a_{n}s_{n}$$

The numbers $a_{i}$ are known as the "coordinates of $v$ in $S$ basis"

**Spanning Sets**

Theorem

Vector Spaces admitting finite spanning sets have bases

Proof

Trust Hoell

Definition:

Finite spanning set is a set that has finite elements and is used to span

Ex.

$\mathbb{R}^{3} = span\{ e_{1},e_{2},e_{3}\}$

$S = \{ e_{1},e_{2},e_{3}\}$ is a finite spanning set

Theorem:

Let $S$ be a spanning set for $V$ with $\# S = m$

No independent set in $V$ can have more than $m$ elements

\# of independent vectors \< \# spanning vectors

Proof

Let $S = \left\{ y_{i} \right\}_{i = 1}^{m}$ and $\overline{S} = \left\{ s_{i} \right\}_{i = 1}^{n}$

Where $n > m$ and $S$ is the spanning set

Since $V = span\{ S\}$ then $x_{i} = \sum_{j = 1}^{m}{b_{\text{ij}}y_{j}}$

$a_{1}x_{1} + \ldots + a_{n}x_{n} = 0$

$a_{1}\sum_{j = 1}^{m}{b_{1j}y_{j}} + \ldots + a_{n}\sum_{j = 1}^{m}{b_{\text{nj}}y_{j}} = 0$

Everything is defined using the y's

Turns to a homogenous system

$a_{1}b_{1} + \ldots + a_{1}b_{n} = 0$

...

$a_{m}x_{1} + \ldots + a_{m}x_{n} = 0$

So more unknowns than equations

So infinitely many nontrivial solutions, and to $a_{1}x_{1} + \ldots + a_{n}x_{n} = 0$

So the x's are dependent

So the new set with more elements is dependent

Theorem

If $\beta$ and $\overline{\beta}$ are 2 bases for $W \subset V$ then $\#\beta = \#\overline{\beta}$

Proof

$\text{span}\left\{ \beta \right\} = W$, $\overline{\beta}$ is independent, so $\#\overline{\beta} \leq \#\beta$

$\text{span}\left\{ \overline{\beta} \right\} = W$, $\beta$ is independent, so $\#\beta \leq \#\overline{\beta}$

So $\#\beta = \#\overline{\beta}$

Dimension

> If $V$ has a finite basis, we say dimension of $V$, $\dim\left\{ V \right\} = \#\beta$, we call it finite dimensional vector spaces

If $V = \left\{ 0 \right\},\dim\left\{ V \right\} = 0$

Else $V$ is infinite dimensional

Theorem

If $W$ is a solution space to a system of homogenous linear equations

Then $\dim\left\{ W \right\} =$ \# of free variables in REF of the system

Proof

Ask a 223 student

$$\begin{bmatrix}
1 & 2 & 0 & 1 & 0 \\
1 & 0 & 1 & 0 & 1 \\
0 & 1 & 1 & 1 & - 1 \\
\end{bmatrix} = \begin{bmatrix}
0 \\
0 \\
0 \\
\end{bmatrix}$$

$x_{4},x_{5}$ are free so the dimension of the solution space is 2

> Basis can be retrieved by setting $x_{4},\ x_{5} = 0,1$ and flipping them around, giving us 2 independent vectors

Inclusion Exclusion Principle

$\# A \cup B = \# A + \# B - \# A \cap B$

Theorem

> $W_{1},W_{2}$ are finite dimensional subspaces, then $\dim\left\{ W_{1} + W_{2} \right\} = \dim\left\{ W_{1} \right\} + \dim\left\{ W_{2} \right\} - \dim\left\{ W_{1} \cup W_{2} \right\}$

Proof

Trivial if $W_{1}$ or $W_{2} = \{ 0\}$

Assume both are nonzero, so both have basis

$W_{1} \cap W_{2}$ has a basis called $S$

$\exists T_{1},T_{2}$ such that $T_{1} \cap S = T_{2} \cap S = \varnothing$

$S \cup T_{1}$ is a basis for $W_{1}$

$S \cup T_{2}$ is a basis for $W_{2}$

If $A \supset B$, $A = \left( A \cap B \right) \cup \left( A\backslash B \right)$

$T_{1}$ is the stuff in $W_{1}$ and not in $W_{2}$,$\ T_{2}$ is the stuff in $W_{2}$ and not in $W_{1}$

Set $\overline{S} = S \cup T_{1} \cup T_{2}$ should be a basis for $W_{1} + W_{2}$

$\text{span}\left\{ \overline{S} \right\} = span\left\{ S \cup T_{1} \cup T_{2} \right\} = W_{1} + W_{2}$

Now WTS independence

$s + w_{1} + w_{2} = 0$, where $s \in span\left\{ S \right\},\ w_{1} \in {\{ T}_{1}\},\ w_{2} \in \{ T_{2}\}$

Assume $w_{2} \neq 0$

$w_{2} = - s - w_{1} \in W_{1}$

Implies $w_{2} \in W_{1} \cap W_{2}$

But $w_{2} \in T_{2}$

So $w_{2} = 0$

Same logic to $w_{1}$

Now all we have left is $s = 0$

So its independent

$\dim\left\{ W_{1} + W_{2} \right\} = \#\overline{S} = \#\left\{ S \cup T_{1} \cup T_{2} \right\} = \# S + \# T_{1} + \# T_{2}$

$= \dim\left( W_{1} \cap W_{2} \right) + \dim\left\{ \text{span}\left\{ T_{1} \right\} \right\} + \dim\left\{ \text{span}\left\{ T_{2} \right\} \right\}$

$= \dim\left( W_{1} \cap W_{2} \right) + \dim\left( W_{1} \right) - \dim\left( W_{1} \cap W_{2} \right) + \dim\left( W_{2} \right) - \dim\left( W_{1} \cap W_{2} \right)$

$= \dim\left( W_{1} \right) + \dim\left( W_{2} \right) - \dim\left( W_{1} \cap W_{2} \right)$

> You can split up W into T and S since S itself has a basis, so remove whatever that intersects with in W

Linear Transformations

One way to understand vector spaces is to look at maps(functions) between them

One way to know about $\mathbb{R}$ is by looking at functions on $\mathbb{R}$

> Want to study maps $T:V \rightarrow W$ , where $V$ is the domain and $W$ is the codomain/target that play nice with algebraic structure ("homomorphism")
>
> i.e. want $T\left( av_{1} + bv_{2} \right) = aT\left( v_{1} \right) + bT\left( v_{2} \right)\ \forall a,b \in \mathbb{R,\ \forall}v_{1},v_{2} \in V$
>
> If this holds, $T$ is said to be linear transformation

---

## Lec Sept 24

How many ways are there to divide 20 books among 5 different bins if each bin must have at least 1 book?

Reallocate 5 book per bin

15 books left, so

$$19C4$$

The 19 comes from the 15 "smarties" and 4 "pretzels"

Conditional Probability

Notation $P(A|B)$ denotes the probability of event A occurring given B

$$P\left( A \middle| B \right) = \frac{n(A \cap B)}{n(B)} = \frac{P(A \cap B)}{P(B)}$$

Above can be finessed into

$$P\left( A \cap B \right) = P\left( A \middle| B \right) \cdot P\left( B \right)$$

$$P\left( A \cap B \right) = P\left( B \middle| A \right) \cdot P(A)$$

Meaning, how likely A is to occur if B occurs scaled by the likelihood of B occurring

And vice versa for the second equation

Sensitivity vs Specificity

Sensitivity: How likely a test will test positive for a diseased patient

Specificity: How likely a test will test negative if someone is healthy

Family has 2 kids, one is boy, chance other is boy?

$\left\{ BB,BG,GG \right\}$ is not of the same probability

$\left\{ BB,BG,GB,\text{GG} \right\}$ is of the same probability

But we know one is a boy so the only possibilities are $\left\{ BB,BG,\text{GB} \right\}$

So $\frac{1}{3} = 33\%$

Consider HIV test

Good test but there are false positives, healthy but test says you are diseased

$$P\left( + \right) = 13\%$$

$$P\left( + \cap HIV \right) = 8\%$$

$$P\left( \text{HIV} \middle| + \right) = \frac{P\left( + \cap HIV \right)}{P\left( + \right)} = \frac{8}{13} = 61.54\%$$

$$P\left( \text{Depart} \right) = 0.83$$

$$P\left( \text{Arrive} \right) = 0.82$$

$$P\left( Depart \cap Arrive \right) = 0.78$$

$$P\left( A \middle| D \right) = \frac{P\left( A \cap D \right)}{P\left( D \right)} = \frac{78}{83}$$

$$P\left( A \middle| D^{c} \right) = \frac{P\left( A \cap D^{c} \right)}{P(D^{c})} = \frac{P\left( A \right) - P(A \cap D)}{1 - P(D)} = \frac{0.04}{0.17} = 23.53\%$$

72% Train, 28% Bus

Train is late 38% of the time

Bus is late 10% of the time

$$P\left( Bus \cap Late \right) = 0.10*0.28 = 2.8\%$$

$$P\left( \text{Late} \right) = P\left( Bus \cap Late \right) + P\left( Train \cap Late \right) = 0.10*0.28 + 0.72*0.38 = 30.16\%$$

Two decimal places

Independent Events:

2 events A and B are independent if:

$$P\left( A \middle| B \right) = P\left( A \right)$$

$$P\left( B \middle| A \right) = P\left( B \right)$$

Equivalently,

$$P\left( A \cap B \right) = P\left( A \right) \cdot P(B)$$

> Basically that the 2 events occur at the same rate no matter if one event has already occurred or not.
>
> If they aren't independent, they are dependent (independentn't)

Given

$$P\left( C \right) = 0.4$$

$$P\left( D \right) = 0.3$$

$$P\left( C \cup D \right) = 0.5$$

Find

$$P\left( C \cap D \right) = P\left( C \right) + P\left( D \right) - P\left( C \cup D \right) = 0.4 + 0.3 - 0.5 = 0.2$$

$$P\left( C^{'} \cap D^{'} \right) = P\left( \left( C \cup D \right)^{'} \right) = 1 - P\left( C \cup D \right) = 0.5$$

$$P\left( C \middle| D^{'} \right) = \frac{P\left( C \cap D^{'} \right)}{P\left( D^{'} \right)} = \frac{0.2}{0.7} = 28.57\%$$

Dependent cause $P\left( C \cap D \right)\  \neq \text{\ \ }P\left( C \right) \cdot P(D)$

$$P\left( C_{1} \right) = 0.9$$

$$P\left( C_{2} \right) = 0.95$$

$$P\left( C_{3} \right) = 0.99$$

1.50%

Indirect, Signal not blocked = $P(\left( C_{1} \cup C_{2} \right) \cap C_{3})$

Law of Total Probability

Suppose we have sample space that consists of $A,B_{1},B_{2},\ldots,B_{n}$

Where all the Bs are disjoint and combine together to form the sample space, then:

$$P\left( A \right) = P\left( A \cap B_{1} \right) \cdot P\left( B_{1} \right) + \ldots P\left( A \cap B_{n} \right) \cdot P(B_{n})$$

---

## Lec Sept 25

Test on Chapter 1, Chapter 2.1

Linear Transformations

$T:V \rightarrow W$ linear transformation if $T\left( au + bv \right) = aT\left( u \right) + bT(v)$

$L\left( V,W \right) = \{ linear\ transformations\ from\ V \rightarrow W\}$

Linear transformations preserve additive identity $T:0_{V} \rightarrow 0_{W}$

Eg

$\frac{d}{\text{dx}}:C^{k}\left( \mathbb{R} \right) \rightarrow C^{k - 1}\left( \mathbb{R} \right),\ k > 0$

$\frac{d}{\text{dx}} \in L\left( C^{k}\left( \mathbb{R} \right),\ C^{k - 1}\left( \mathbb{R} \right) \right)$

$T:C\left( \left\lbrack a,b \right\rbrack \right)\mathbb{\rightarrow R}$

$f \in C\left( \left\lbrack a,b \right\rbrack \right) \rightarrow \int_{a}^{b}{f\left( x \right)\text{dx}}$

$T\left( cf + dg \right) = \int_{a}^{b}{\left( cf + dg \right)\text{dx}} = c\int_{a}^{b}{f\left( x \right)\text{dx}} + d\int_{a}^{b}{g\left( x \right)\text{dx}}$

$T:C^{k}\left( \lbrack a,b\lbrack \right) \rightarrow C^{k + 1}\left( \left\lbrack a,b \right\rbrack \right)$

$\left( \text{Tf} \right)\left( x \right) = \int_{a}^{x}{f\left( t \right)\text{dt}}$

$L(V,W)$ with usual + and \* is a vector space

The set of linear transformations from a vector space to vector space is a vector space

Given $s,t \in L(V,W)$

$$\left( s + t \right)\left( av_{1} + bv_{2} \right) = s\left( av_{1} + bv_{2} \right) + t\left( av_{1} + bv_{2} \right)$$

$$= a \cdot s\left( v_{1} \right) + b \cdot s\left( v_{2} \right) + \ a \cdot t\left( v_{1} \right) + b \cdot t(v_{2})$$

$$= a\left( s\left( v_{1} \right) + t\left( v_{1} \right) \right) + b\left( s\left( v_{2} \right) + t\left( v_{2} \right) \right)\ $$

$$= a\left( s + t \right)\left( v_{1} \right) + b\left( s + t \right)\left( v_{2} \right)$$

So $s + t \in L(V,W)$

Shows closure, rest of it is a chore

Projections

$d \neq 0 \in \mathbb{R}^{n}$

$T_{d} = proj_{d} = \frac{dd^{T}}{d^{T}d}$

$T_{d}\left( cu + dv \right) = \frac{dd^{T}}{d^{T}d}\left( cu + dv \right)$

Works out to be linear

Every linear transformation on finite dimensional vector spaces is uniquely determined by its action on a basis

Say $T,S \in L\left( V,W \right)\text{\ s.t.\ \ S}\left( v_{1} \right) = T\left( v_{1} \right)\text{\ where\ }v_{1} \in V$

Where $\{ v_{1},\ldots,\ v_{n}\}$ is a basis of $V$

Let $v \in V$ then $v = \sum_{i}^{}{a_{i}v_{i}}$

$$S\left( v \right) = S\left( \sum_{i}^{}{a_{i}v_{i}} \right) = due\ to\ linearity = \sum_{i}^{}{a_{i}S\left( v_{i} \right)} = \sum_{i}^{}{a_{i}T\left( v_{i} \right)} = T\left( \sum_{i}^{}{a_{i}v_{i}} \right) = T\left( v \right)$$

$$S\left( v \right) = T\left( v \right),\ \forall v \in V \Rightarrow S = T$$

Ex.

$$V = W = P_{n}\left( \mathbb{R} \right)$$

$$\beta = \left\{ 1,x,x^{2},\ldots,x^{n} \right\}$$

$$1 = v_{1},\ x = v_{2},\ldots,x^{n} = v_{n + 1\ }$$

$$T\left( v_{1} \right) = 0$$

$$T\left( v_{2} \right) = 1 = v_{1}$$

$$T\left( v_{3} \right) = 2v_{2}$$

$$\ldots$$

$$T\left( v_{n + 1} \right) = nv_{n}$$

$$T = \frac{d}{\text{dx}}$$

Finite Dimensional Spaces and their transformations

Let $T \in L\left( V,W \right),\ dimV = k,\ dimW = l$

With respective bases $\alpha = \left\{ v_{1},\ \ldots,v_{k} \right\},\ \ \beta = \left\{ w_{1},\ \ldots,w_{k} \right\}$

Then $T$ is fully determined by the $\text{lk}$ numbers, expressing

$T\left( v_{j} \right)$ in the $\beta$ basis, $1 \leq j \leq k$

i.e. $T\left( v_{j} \right) = \sum_{i = 1}^{l}{a_{\text{ij}}w_{i}}$

ex.

$V = W = P_{2}\mathbb{(R)}$

$\alpha = \beta = \{ 1,x,x^{2}\}$

Define $T:V \rightarrow W$ by $T = x\frac{d}{\text{dx}}$

$T\left( v_{1} \right) = T\left( 1 \right) = 0 = \sum_{i = 1}^{3}{a_{i1}v_{i}},$ meaning that $a_{i1} = 0,\ \ i = 1,2,3$

$T\left( v_{2} \right) = v_{2} \rightarrow a_{22} = 1$

$T\left( v_{3} \right) = 2v_{3} \rightarrow a_{33} = 2$

$a_{\text{ij}} = 1\ if\ i = j = 2$

$a_{\text{ij}} = 2\ if\ i = j = 3\ $

$a_{\text{ij}} = 0\ else$

Ex

$V = span\left\{ \begin{bmatrix}
2 \\
2 \\
3 \\
\end{bmatrix},\ \begin{bmatrix}
2 \\
2 \\
4 \\
\end{bmatrix} \right\} \subset \mathbb{R}^{3}$

Not multiples of each other so independent

Define $T:V \rightarrow \mathbb{R}^{3}$ linearly

Via

$$T\left( v_{1} \right) = e_{1} + e_{2}$$

$$T\left( v_{2} \right) = e_{1}$$

$a_{11} = 1,\ a_{21} = 1,\ a_{12} = 1,\ a_{22} = 0,\ a_{32} = 0,\ a_{31} = 0$

Let $T:V \rightarrow W$

With respective bases $\alpha = \left\{ v_{1},\ \ldots,v_{k} \right\},\ \ \beta = \left\{ w_{1},\ \ldots,w_{l} \right\}$

Then $a_{\text{ij}}$ where $1 \leq i \leq l,\ 1 \leq j \leq k$

Determined $T$ with respect to bases $\alpha,\beta$

$\lbrack a_{\text{ij}}\rbrack$ denotes the matrix of the linear transformation

$\left\lbrack a_{\text{ij}} \right\rbrack = \left\lbrack T \right\rbrack_{\alpha}^{\beta}\ $, called the matrix of $T$ with respect to $\alpha,\beta$

$$T\left( v_{j} \right) = \sum_{i = 1}^{l}{a_{\text{ij}}w_{i}}$$

$T(v_{j})$ is the $j$th column of matrix representation

Order of basis elements matters

Ex

$T = I$ on $V$, where $I\left( v \right) = v,\forall v \in V$

With respect to any basis $\alpha$ for $V$

$\left\lbrack I \right\rbrack_{\alpha}^{\alpha} = I_{n}$ which is independent of basis

$V = P_{n}\left( \mathbb{R} \right)$

$W = P_{n - 1}\mathbb{(R)}$

$T = \frac{d}{\text{dx}}$

$\alpha = \left\{ 1,x,\ldots,x^{n} \right\}$

$\beta = \{ 1,x,\ldots,x^{n - 1}\}$

Size of transformation is of size $n$ by $n + 1$

$T\left( v_{1} \right) = 0 \rightarrow a_{i1} = 0,\ 1 \leq i \leq n$

$T\left( v_{2} \right) = w_{1} \rightarrow a_{12} = 1,\ a_{i2} = 0,\ i \neq 1$

$T\left( v_{3} \right) = 2w_{2} \rightarrow a_{23} = 2$

$\ldots$

$T\left( v_{n + 1} \right) = nw_{n} \rightarrow a_{n\left( n + 1 \right)} = n$

$T\left( v_{\text{column}} \right) = cw_{\text{row}} \rightarrow a_{\text{row\ column}} = c$

CCW Rotation in $\mathbb{R}^{2}$ by angle $\theta$

$T\left( e_{1} \right) = \cos\theta e_{1} + \sin\theta e_{2}$

$T\left( e_{2} \right) = \cos\theta e_{2} - \sin\theta e_{1}$

$a_{11} = \cos\theta$

$a_{12} = \sin\theta$

$a_{21} = - \sin\theta$

$a_{22} = \cos\theta$

Ex

Let $T:V \rightarrow W$

With respective bases $\alpha = \left\{ v_{1},\ \ldots,v_{k} \right\},\ \ \beta = \left\{ w_{1},\ \ldots,w_{l} \right\}$

$v = a_{1}v_{1} + \ldots + a_{k}v_{k}$

$w = b_{1}w_{1} + \ldots + b_{l}w_{l}$

The coefficients are the coordinates of $V$ in the $\alpha$ basis, same with $W$ and $b$

$\left\lbrack V \right\rbrack_{\alpha} = \left\{ v_{1},\ \ldots,v_{k} \right\},\ \ \left\lbrack W \right\rbrack_{\beta} = \left\{ w_{1},\ \ldots,w_{l} \right\}$

These are the coordinate vectors

$\left\lbrack 5 + \pi x^{2} + 17x^{4} \right\rbrack_{\left\{ 1,x,x^{2},x^{3},x^{4} \right\}} = \begin{bmatrix}
5 \\
0 \\
\pi \\
0 \\
17 \\
\end{bmatrix}$

Let $T:V \rightarrow W$

With respective bases $\alpha = \left\{ v_{1},\ \ldots,v_{k} \right\},\ \ \beta = \left\{ w_{1},\ \ldots,w_{l} \right\}$

$\left\lbrack T\left( v \right) \right\rbrack_{\beta} = \left\lbrack T \right\rbrack_{\alpha}^{\beta}\left\lbrack v \right\rbrack_{\alpha}\ $

Proof

Set $v = \sum_{i = 1}^{k}{a_{i}v_{i}}$

$T\left( v_{j} \right) = \sum_{i = 1}^{l}{a_{\text{ij}}w_{i}}$

So $T\left( v \right) = T\left( \sum_{i = 1}^{k}{a_{i}v_{i}} \right) = \sum_{i = 1}^{k}{a_{i}T\left( v_{i} \right)} = \sum_{j = 1}^{k}{a_{j}T\left( v_{j} \right)} = \sum_{j = 1}^{k}{a_{j}\sum_{i = 1}^{l}{a_{\text{ij}}w_{i}}} = \sum_{j = 1}^{}{a_{j}a_{\text{ij}}w_{i}} = \sum_{i = 1}^{l}{\left( \sum_{j = 1}^{k}{a_{j}a_{\text{ij}}} \right)w_{i}} = \sum_{i = 1}^{l}{\left( \sum_{j = 1}^{k}{a_{j}a_{\text{ij}}} \right)w_{i}} = \sum a_{\text{ij}}\left( \left\lbrack v \right\rbrack_{\alpha} \right)_{j}w_{i}$

So $\left\lbrack T\left( v \right) \right\rbrack_{\beta} = \left\lbrack T \right\rbrack_{\alpha}^{\beta}\left\lbrack v \right\rbrack_{\alpha} = \lbrack\sum_{j}^{k}{a_{1j}a_{j}},\ \ \sum_{j}^{k}{a_{2j}a_{j}},\ \ldots,\sum_{j}^{k}{a_{lj}a_{j}}\rbrack$

Ex

$\left\lbrack v_{j} \right\rbrack_{\alpha} = e_{j}$

$\left\lbrack T \right\rbrack_{\alpha}^{\beta}\left\lbrack v \right\rbrack_{\alpha} = \begin{bmatrix}
a_{11} & \ldots & a_{1k} \\
 \vdots & \ddots & \vdots \\
a_{l1} & \ldots & a_{\text{lk}} \\
\end{bmatrix}\begin{bmatrix}
0 \\
 \vdots \\
1 \\
 \vdots \\
0 \\
\end{bmatrix} = \begin{bmatrix}
a_{1j} \\
a_{2j} \\
 \vdots \\
a_{\text{lj}} \\
\end{bmatrix}$

Which is just the j-th column of $\left\lbrack T \right\rbrack_{\alpha}^{\beta}$

$T:p \rightarrow x\frac{\text{dp}}{\text{dx}}$

On $P_{2}\mathbb{(R)}$ with basis $\alpha = \beta = \left\{ 1,x,x^{2} \right\}$

$\left\lbrack T \right\rbrack_{\alpha}^{\beta} = \begin{bmatrix}
0 & 0 & 0 \\
0 & 1 & 0 \\
0 & 0 & 2 \\
\end{bmatrix}$

$\begin{bmatrix}
0 & 0 & 0 \\
0 & 1 & 0 \\
0 & 0 & 2 \\
\end{bmatrix}\begin{bmatrix}
6 \\
\pi \\
3 \\
\end{bmatrix} = \begin{bmatrix}
0 \\
\pi \\
6 \\
\end{bmatrix}$

$T\left( 6 + \pi x + 3x^{2} \right) = x\left( 6 + \pi x + 3x^{2} \right)^{'} = \pi x + 6x^{2}$

$\left\lbrack 6 + \pi x + 3x^{2} \right\rbrack_{\alpha} = \begin{bmatrix}
6 \\
\pi \\
3 \\
\end{bmatrix}$

$\left\lbrack T\left( 6 + \pi x + 3x^{2} \right) \right\rbrack_{\alpha} = \begin{bmatrix}
0 \\
\pi \\
6 \\
\end{bmatrix} = \left\lbrack T \right\rbrack_{\alpha}^{\beta}\left\lbrack 6 + \pi x + 3x^{2} \right\rbrack_{\alpha}$

---

## Lec Oct 2

Given $A = lxk$

Then $T:\mathbb{R}^{k} \rightarrow \mathbb{R}^{l}$

$$T\left( x \right) = Ax$$

$$\text{T\ is\ linear}$$

Define

$$\left\lbrack T\left( x \right) \right\rbrack_{\alpha} = A\left\lbrack x \right\rbrack_{\alpha}$$

Proposition

Let $\alpha = \left\{ v_{1},\ldots,v_{k} \right\},\beta = \left\{ w_{1},\ldots,w_{l} \right\}$ be the bases for $\text{V\ and\ W}$

Let $v = \sum_{i = 1}^{k}{x_{i}v_{i}}\ $

1.  For $A = lxk$, $T\left( v \right) = w$ via $\left\lbrack w \right\rbrack_{\beta} = A\left\lbrack v \right\rbrack_{\alpha}$ define a linear transformation

2.  If $A = \left\lbrack S \right\rbrack_{\alpha}^{\beta}\ $is matrix for $S:V \rightarrow W$, then the transformation induced by $A$ is $S$

3.  If $T$ is the transformation in $A$, then $\left\lbrack T \right\rbrack_{\alpha}^{\beta} = A$

Proof

Part 1

If $w = T(au + bv)$

$\left\lbrack w \right\rbrack_{\beta} = A\left( a\left\lbrack u \right\rbrack_{\alpha} + b\left\lbrack v \right\rbrack_{\alpha} \right) = aT\left( u \right) + bT\left( v \right),\ \forall a,b\mathbb{\in R}$

Part 2

$\left\lbrack T\left( v \right) \right\rbrack_{\beta} = A\left\lbrack v \right\rbrack_{\alpha} = \left\lbrack S \right\rbrack_{\alpha}^{\beta}\ \left\lbrack v \right\rbrack_{\alpha} = \left\lbrack S(v) \right\rbrack_{\beta}\forall v \in V \Rightarrow S = T$

Part 3

$T\left( v_{j} \right) = A\left\lbrack v_{j} \right\rbrack_{\alpha} = Ae_{j}$ (Since $v_{j}$ is just a element of the bases, the jth one)

$T\left( v_{j} \right)$ is just the jth column of $A$

So $A = \left\lbrack T \right\rbrack_{\alpha}^{\beta}$

Kernel

Let $T \in L\left( V,W \right)$

Define $ker\{ T\}$ as the set of all vectors that $T$ takes to 0

$$\ker\left\{ T \right\} = \{ v \in V|T\left( v \right) = 0\}$$

Claim: $\ker\left\{ T \right\}$ is a subspace of $V$

Example

$$V = W = P_{3}\mathbb{(R)}$$

Define

$$T\left( p \right) = x\frac{\text{dp}}{\text{dx}}$$

$$\ker\left\{ T \right\} = \left\{ p \in P_{3}\left( \mathbb{R} \right) \middle| x\frac{\text{dp}}{\text{dx}} = 0 \right\} = \left\{ p \in P_{3}\left( \mathbb{R} \right) \middle| p' = 0 \right\}\mathbb{= R}$$

Let $V = W = \mathbb{R}^{2}$

$$T = R_{\theta} = rotation\ CCW\ from\ \left\lbrack 0,2\pi \right)$$

Claim: $\ker\left\{ T \right\} = 0$

Rotation preserves length

$T\left( v \right) = 0$

$\left\lbrack T \right\rbrack = \begin{bmatrix}
\cos\left( \theta \right) & - \sin\left( \theta \right) \\
\sin\left( \theta \right) & \cos\left( \theta \right) \\
\end{bmatrix}$

$T\left( v \right) = 0 \rightarrow \begin{bmatrix}
\cos\left( \theta \right) & - \sin\left( \theta \right) \\
\sin\left( \theta \right) & \cos\left( \theta \right) \\
\end{bmatrix}\begin{bmatrix}
v_{1} \\
v_{2} \\
\end{bmatrix} = \begin{bmatrix}
0 \\
0 \\
\end{bmatrix}$

Solve it

$T:V \rightarrow W$ finte dimensional with bases $\alpha$ and $\text{β\ }$

$x \in \ker\left\{ T \right\}$ then $\left\lbrack x \right\rbrack_{\alpha}$ satisfies

$$a_{11}x_{1} + \ldots + a_{1k}x_{k} = 0$$

$$\vdots$$

$$a_{l1}x_{1} + \ldots + a_{\text{lk}}x_{k} = 0$$

$$\left\lbrack a_{\text{ij}} \right\rbrack = \left\lbrack T \right\rbrack_{\alpha}^{\beta}$$

Claim: Let $V$ be finite dimensional with basis $\alpha = \{ v_{1},\ldots,v_{k}\}$

Then $\left\{ x_{1},\ldots,x_{m} \right\} \subset V$ are independent $\Leftrightarrow \left\lbrack x_{1} \right\rbrack_{\alpha},\ldots.,\left\lbrack x_{m} \right\rbrack_{\alpha}$ is independent

Where $V$ is $k$ dimensional and $x's$ is just a subset of $V$

Also $\left\lbrack x_{1} \right\rbrack_{\alpha},\ldots.,\left\lbrack x_{m} \right\rbrack_{\alpha}$ is in $\mathbb{R}^{k}$

Linear Independence is Basis Independent

Proof:

Assume $\left\{ x_{j} \right\}_{j = 1}^{m}$ are independent

$x_{j} = \sum_{i}^{}{a_{\text{ij}}v_{i}},\ j = 1,\ldots,m$

Consider $0 = \sum_{q = 1}^{m}{b_{q}\left\lbrack x_{q} \right\rbrack_{\alpha}} = \sum_{q = 1}^{m}{b_{q}\begin{bmatrix}
a_{1q} \\
 \vdots \\
a_{\text{kq}} \\
\end{bmatrix}} = \begin{bmatrix}
\sum_{q}^{}{a_{1q}b_{q}} \\
 \vdots \\
\sum_{q}^{}{a_{\text{kq}}b_{q}} \\
\end{bmatrix}$

So all of those must be 0

$v_{1}\sum_{q}^{}{a_{1q}b_{q}} + \ldots + v_{k}\sum_{q}^{}{a_{\text{kq}}b_{q}} = 0 = \sum_{j = 1}^{k}{\sum_{q}^{}{a_{\text{jq}}b_{q}}}v_{j}$

$= b_{1}\sum_{j}^{}{a_{j1}v_{j}} + b_{2}\sum_{j}^{}{a_{j2}v_{j}} + \ldots + b_{m}\sum_{j}^{}{a_{\text{jm}}v_{j}}$

$= b_{1}x_{1} + \ldots + b_{m}x_{m} = 0$

$\Rightarrow b_{1} = b_{2} = \ldots = b_{m} = 0$

Since $x_{j}$ are independent, therefore the $\left\lbrack x_{j} \right\rbrack_{\alpha}$ are independent

Proof Part 2 (Other direction)

Assume $\left\{ x_{1},\ldots,x_{m} \right\}$are dependent

$\exists$ nontrivial sum

$$\sum_{q = 1}^{m}{b_{q}x_{q}} = 0$$

$$0 = \sum_{q = 1}^{m}{b_{q}x_{q}} = \sum_{q = 1}^{m}{b_{q}\sum_{i = 1}^{k}{a_{\text{iq}}v_{i}}} = \sum_{q = 1}^{m}{\sum_{i = 1}^{k}{a_{\text{iq}}v_{i}}b_{q}}$$

$$b_{1}\begin{bmatrix}
a_{11} \\
 \vdots \\
a_{k1} \\
\end{bmatrix} + \ldots + b_{m}\begin{bmatrix}
a_{1m} \\
 \vdots \\
a_{\text{km}} \\
\end{bmatrix} = 0$$

$$b_{1}\left\lbrack x_{1} \right\rbrack_{\alpha} + \ldots + b_{m}\left\lbrack x_{m} \right\rbrack_{\alpha} = 0$$

But not all b's are 0

$\Rightarrow \left\lbrack x_{j} \right\rbrack_{\alpha}$ are dependent

Definition

Let $T \in L\left( V,W \right)$

Subset of all vectors output $T$, is the image of $T$, $\text{Im}\left( T \right) = \left\{ w \in W \middle| \exists v \in V,T\left( v \right) = w \right\}$

$\text{Im}\left( T \right) = col\left( A \right)$

Claim: If $\{ v_{1},\ldots,v_{k}\}$ spans $V$, then $\{ T\left( v_{1} \right),\ldots,T(v_{k})\}$ spans $Im(T)$

Proof

If $w \in Im\left( T \right) \rightarrow \exists v \in V\ T\left( v \right) = w$

But $v = \sum a_{i}v_{i} \rightarrow w = T\left( \sum a_{i}v_{i} \right) = \sum a_{i}T(v_{i})$

So $w = span\left\{ T\left( v_{1} \right),\ldots,T\left( v_{k} \right) \right\}$

So $\text{Im}\left( T \right) \subset span\ \{ T\left( v_{1} \right),\ldots,T(v_{k})\}$

If we $\text{span}\left\{ T\left( v_{1} \right),\ldots,T\left( v_{k} \right) \right\}$

$\rightarrow w = \sum a_{j}T\left( v_{j} \right) = T\left( \sum a_{j}v_{j} \right) \in V$

So $w \in Im\left( T \right)$

So $\text{span}\left\{ T\left( v_{1} \right),\ldots,T\left( v_{k} \right) \right\} \subset Im\left( T \right)$

So $\text{span}\left\{ T\left( v_{1} \right),\ldots,T\left( v_{k} \right) \right\} = Im\left( T \right)$

$$\text{col}\left( \left\lbrack T \right\rbrack_{\alpha}^{\beta} \right) = Im\left( T \right)$$

For $T \in L(V,W)$, where those are finite dimensional

Book shows $\text{col}\left( \left\lbrack T \right\rbrack_{\alpha}^{\beta} \right)$ has basis given by the pivot columns of $\left\lbrack T \right\rbrack_{\alpha}^{\beta}$

$$\text{rank}\left\lbrack T \right\rbrack_{\alpha}^{\beta} = \dim\left\{ \text{Im}\left( T \right) \right\} = \#\ of\ independent\ columns\ of\ \left\lbrack T \right\rbrack_{\alpha}^{\beta} = \#\ of\ independent\ rows\ of\ \left\lbrack T \right\rbrack_{\alpha}^{\beta}$$

Rank Nullity

If $\dim\left\{ V \right\}$ is finite, and $T:V \rightarrow W$

$$\dim\left\{ \text{kerT} \right\} + \dim\left\{ \text{ImT} \right\} = \dim\left\{ V \right\}$$

Proof

Let $q = \dim\left( \ker\left( T \right) \right)\ $

Pick basis $\{ v_{1},\ldots,v_{q}\}$ of $\ker\left( T \right)$

Extend to a basis of $V$ by adding in $v_{q + 1},\ldots v_{k}$

Claim: $\left\{ T\left( v_{1} \right),\ldots,T\left( v_{k} \right) \right\}$ is a basis for $Im(T)$

If true then we are done

1.  $\left\{ v_{q + 1},\ldots v_{k} \right\}$ is a basis for stuff $T$ doesn't send to 0

> The $v_{j}$'s are independent and we get

$$0 = \sum_{j = 1}^{k - q}{b_{j}T\left( v_{\text{qj}} \right)} = T\left( \sum_{j = 1}^{k - q}{b_{j}v_{\text{qj}}} \right)$$

$$\text{So\ }\sum_{j = 1}^{k - q}{b_{j}v_{\text{qj}}} \in \ker\left( T \right)$$

> Since $v_{1},\ldots,v_{q}$ is basis for $\ker\left( T \right) \Rightarrow \sum_{j = 1}^{k - q}{b_{j}v_{\text{qj}}} = \sum_{i = 1}^{q}{a_{i}v_{i}}$
>
> So

$$\sum_{j = 1}^{k - q}{b_{j}v_{\text{qj}}} - \sum_{i = 1}^{q}{a_{i}v_{i}} = 0$$

$$b_{1} = \ldots = b_{k - q} = a_{1} = \ldots = a_{q} = 0$$

> So its independent

To prove Spanning, if $w \in Im\left( T \right)$

$\exists v \in V,\ T\left( v \right) = w$

So $T\left( \sum_{i = 1}^{k}{a_{i}v_{i}} \right) = w$

i.e.

$$T\left( \sum_{i = 1}^{q}{a_{i}v_{i}} + \sum_{i = q + 1\ }^{k}{a_{i}v_{i}} \right) = w$$

$$T\left( \sum_{i = 1}^{q}{a_{i}v_{i}} \right) + T\left( \sum_{i = q + 1\ }^{k}{a_{i}v_{i}} \right) = w$$

$$T\left( \sum_{i = q + 1\ }^{k}{a_{i}v_{i}} \right) = w$$

So $\text{Im}\left( T \right) = span\left\{ \ T\left( v_{1} \right),\ldots,T\left( v_{k} \right) \right\}\ $

Terminology

Injective: One to One, $p_{1} \neq p_{2} \Rightarrow f(p_{1}) \neq f(p_{2})$

Surjective: Onto, $\forall q \in target\ space,\ \exists p \in domain\ \ \ s.t.\ \ \ f\left( p \right) = q$

Bijective: Both injective and surjective

$$T \in L\left( V,W \right)\text{\ is\ injective} \Leftrightarrow \dim\left( \ker\left( T \right) \right) = 0$$

Proof

If injective, $T\left( v \right) = 0$ has at most 1 solution

But it does have the solution $v = 0$

So the $\ker\left( T \right) = \left\{ 0 \right\}$

Therefore $\dim\left( \ker\left( T \right) \right) = 0$

Other Way

If $\dim\left( \ker\left( T \right) \right) = 0 \Rightarrow \ker\left( T \right) = \left\{ 0 \right\}$

Now suppose, $T\left( v_{1} \right) = T\left( v_{2} \right) \Rightarrow T\left( v_{1} - v_{2} \right) = 0 \Rightarrow v_{1} - v_{2} = 0 \Rightarrow v_{1} = v_{2}$

So $T$ must be injective

Corollary

$T \in L(V,W)$ is injective $\Leftrightarrow dimV = \dim\left( \text{Im}\left( T \right) \right)$ follows from Rank Nullity

---

## Lec Oct 9

Dimension Theorem

$T \in L(V,W)$ where $\dim\left( V \right),\dim\left( W \right)$ are finite

$\dim\left( \text{Im}\left( T \right) \right) + \dim\left( \text{Ker}\left( T \right) \right) = \dim V$

In 223:

$\text{rank}\left( \left\lbrack T \right\rbrack_{\alpha}^{\beta} \right) + Nul\left( \left\lbrack T \right\rbrack_{\alpha}^{\beta} \right) = n$

For $\left\lbrack T \right\rbrack_{\alpha}^{\beta}$ that is $\text{mxn}$

$T$ is injective iff $\dim\left( \ker\left( T \right) \right) = 0$ (Different inputs map to different outputs)

Corollary:

If $\dim\left( V \right) > \dim{(W)}$ then no injective linear map from $V \rightarrow W$ exists

Proof:

$\text{Im}\left( T \right) \subset W \Rightarrow \dim\left( \text{Im}\left( T \right) \right) \leq \dim\left( W \right) < \dim\left( V \right)$

$\text{so\ }\dim\left( \text{Ker}\left( T \right) \right) = \dim V - \dim\left( \text{Im}\left( T \right) \right) > 0$

Q.E.D.

Example

$T\left( x_{1},x_{2},x_{3},x_{4},x_{5} \right) = \left( x_{1} + x_{5},x_{2} - x_{3},x_{4} + x_{1} + x_{2},x_{3} - x_{4} \right)$

Not injective cause $\dim\left( V \right) > \dim\left( W \right)$

$T \in L\left( \mathbb{R}^{5},\mathbb{R}^{4} \right)$

$\frac{d}{\text{dx}}\text{\ on\ }P_{n}\mathbb{(R)}$ is not injective since all constants map to 0 $\dim\left( \ker\left( T \right) \right) = \dim\mathbb{R} = 1$

Surjective

Iff onto iff $W = Im\left( T \right)$

$\dim\left( W \right)! > \dim\left( V \right)$

Proof

Assume $\dim\left( W \right) > \dim\left( V \right)\ $

$$\dim\left( \text{Im}\left( T \right) \right) = \dim V - \dim\left( \text{Ker}\left( T \right) \right) \leq \dim\left( V \right) < \dim\left( W \right)$$

So impossible for $\dim\left( W \right) = \dim\left( \text{Im}\left( T \right) \right)$

Theorem

Let $T \in L(V,W)$ with $\dim\left( W \right) = \dim\left( V \right) < \infty$

Then $T$ injective iff $T$ surjective

Proof

If $T$ is injective, $\dim\left( \text{Ker}\left( T \right) \right) = 0$

$\text{Dim}\left( \text{Im}\left( T \right) \right) = \dim\left( V \right) - \dim\left( \ker\left( T \right) \right) = \dim\left( V \right) = \dim\left( W \right)$

$V,W$ are isomorphic if $\exists$ bijective $T \in L(V,W)$

Ex. $P_{n}\mathbb{(R)}$ is isomorphic to $\mathbb{R}^{n + 1}$

Definition

Preimage under $T$ of $w$

$$T^{- 1}\left( w \right) = \left\{ v \in V \middle| T\left( v \right) = w \right\}$$

$T^{- 1}\left( w \right)$ is a subspace of $V$ iff $w = 0$

Proof

If $W = 0$, then $T^{- 1}\left( w \right) = \ker\left( T \right)$ which we know is a subspace

If $T^{- 1}\left( w \right)$ is a subspace, 0 is in it, i.e. $T\left( 0 \right) = w \Rightarrow w = 0$

Theorem

Let $T \in L\left( V,W \right)$, $w \in Im\left( T \right)$ with $T\left( v \right) = w$

If $v_{2} \in T^{- 1}(w)$

Then $v_{1} = v_{2} + u$

Where $u \in \ker\left( T \right)$ is unique

Proof

$T\left( v_{1} \right) = T\left( v_{2} \right) = w$

Then $T\left( v_{1} - v_{2} \right) = 0 \Rightarrow v_{1} - v_{2} \in \ker\left( T \right)$ i.e. $v_{1} - v_{2} = u$

If $v_{1} = v_{2} + u = v_{2} + u^{'}$(Cause its in the ker)$\Rightarrow u = u'$ so unique

$T:V \rightarrow W$ linear $V,W\ $are finite

Let $w \in W,\ \exists$ unique $v \in V,\ T\left( v \right) = w$

Iff

$$w \in Im\left( T \right),\dim\left( \ker\left( T \right) \right) = 0$$

$Ax = b$ in 223 is solving $T_{A}^{- 1}(b)$

Solution set to $Ax = b$ is a subspace iff $b = 0$ i.e. homogenous system

\# of free variable in $Ax = 0$ is equal to $\dim\left( \ker\left( T \right) \right)$

\# of basic variable in $Ax = 0$ is equal to $\dim\left( \text{Im}\left( T \right) \right)$

Any solution to $Ax = b,\ b \neq 0$ is called a particular solution

$\text{If\ }x_{p}$ is a particular solution to $Ax = b$, then elements of the solution set are of the form $x = x_{p} + v_{h}$, where it's the particular solution + homogenous solution ($Av_{h} = 0$)

And $v_{h}$ is unique given $x,x_{p}$

Composite Transformations

$U,V,W$ are vector spaces

$S:U \rightarrow V$

$T:V \rightarrow W$

By definition, $\left( \text{TS} \right)\left( v \right) = T(S\left( v \right))$

$TS \in L(U,W)$

Commutator

Commutator of $A$ and $B$ = $\left\lbrack A,B \right\rbrack = AB - BA$

So for transformations Rotation CCW and CW ($R_{\theta},R_{\phi})$

$$R_{\theta}R_{\phi} = R_{\theta + \phi} = R_{\phi + \theta} = R_{\phi}R_{\theta}$$

$$\left\lbrack R_{\theta},R_{\phi} \right\rbrack = 0$$

So $R_{\theta},R_{\phi}$ commute

Let $U = P_{n}\left( \mathbb{R} \right),\ V = P_{n - 1}\left( \mathbb{R} \right),W = P_{n - 3}\left( \mathbb{R} \right),\ n > 2$

$$T = \frac{d^{2}}{dx^{2}},\ S = \frac{d}{\text{dx}}$$

$$TS:P_{n} \rightarrow P_{n - 3},\ TS = \frac{d^{3}}{dx^{3}}$$

Let $U = V = W = \mathbb{R}^{2}$

$$S = R_{\frac{\pi}{2}},\ T = proj_{\left( 1,0 \right)}$$

$\text{TS}$ Rotates then projects

$$\left( \text{TS} \right)\left( x,0 \right) = \left( 0,0 \right)$$

$$\left( \text{TS} \right)^{- 1}\left( 0,0 \right) = span\{ e_{1}\}$$

$$\text{Im}\left( \text{TS} \right) = span\{ e_{1}\}$$

$$T \in L\left( V,V \right),\ T^{k} = \{ TTT\ldots T\ if\ k > 0,\ \ I\ if\ k = 0\}$$

$T^{k}$ is power of operator $T$

i.e. $T = \frac{d}{\text{dx}},\ T^{k} = \frac{d^{k}}{dx^{k}}$

$$T\left( \text{SR} \right) = \left( \text{TS} \right)R$$

$$T\left( R + S \right) = TR + TS$$

$$\left( T + S \right)R = TR + SR$$

$$TI_{v} = I_{w}T$$

$$c\left( \text{TS} \right) = \left( \text{cT} \right)S = T\left( \text{cS} \right)$$

Theorem

$$S:U \rightarrow V,T:V \rightarrow W$$

$$\ker\left( S \right) \subset \ker\left( \text{TS} \right)$$

$$\text{Im}\left( \text{TS} \right) \subset Im\left( T \right)$$

Proof

If $s \in \ker\left( S \right) \Rightarrow S\left( s \right) = 0 \Rightarrow T\left( S\left( s \right) \right) = T\left( 0 \right) = 0 \Rightarrow s \in \ker\left( \text{TS} \right)$

If $q \in Im\left( \text{TS} \right) \Rightarrow \left( \text{TS} \right)\left( u \right) = q,\ u \in U \Rightarrow T\left( S\left( u \right) \right) = q \Rightarrow q \in Im\left( T \right)$

Let $U,V,W = \mathbb{R}^{2}$

Let $S = R_{\theta},\ T = proj_{a},\ a \in \mathbb{R}^{2}$

$$\dim\left( \ker\left( S \right) \right) = 0,\dim\left( \ker\left( \text{TS} \right) \right) = 1$$

Everything that is offset by $\theta$ to the perpendicular line to $span\{ a\}$ goes to 0

$$\dim\left( \text{Im}\left( T \right) \right) = 1,\dim\left( \text{Im}\left( TS \right) \right) = 1\ $$

$$\dim\left( \text{Im}\left( T \right) \right) = 2,\dim\left( \text{Im}\left( \text{ST} \right) \right) = 2\ $$

Let $\alpha$ be a basis for $U$

Let $\beta$ be a basis for $V$

Let $\gamma$ be a basis for $W$

$S:U \rightarrow V,\ T:V \rightarrow W\ $

$\left\lbrack S \right\rbrack_{\alpha}^{\beta}$ has entries $a_{\text{ij}}$ where $1 \leq i \leq \dim V,\ 1 \leq j \leq \dim U$

$\left\lbrack T \right\rbrack_{\beta}^{\gamma}$ has entries $b_{\text{ij}}$ where $1 \leq i \leq \dim W,\ 1 \leq j \leq \dim V$

Want $\left\lbrack \text{TS} \right\rbrack_{\alpha}^{\gamma}$

$$u_{j} \in \alpha$$

$$\left\lbrack \left( \text{TS} \right)\left( u_{j} \right) \right\rbrack_{\gamma} = \left\lbrack T\left( S\left( u_{j} \right) \right) \right\rbrack_{\gamma} = \left\lbrack T \right\rbrack_{\beta}^{\gamma}\left\lbrack S\left( u_{j} \right) \right\rbrack_{\beta}$$

But $\left\lbrack S\left( u_{j} \right) \right\rbrack_{\beta}\ $is the j-th column of $\left\lbrack S \right\rbrack_{\alpha}^{\beta}$

$$= \left\lbrack T \right\rbrack_{\beta}^{\gamma}\begin{bmatrix}
a_{1j} \\
 \vdots \\
a_{\text{nj}} \\
\end{bmatrix},\dim V = n$$

$$= \begin{bmatrix}
b_{11} & \ldots & b_{1n} \\
 \vdots & \ddots & \vdots \\
b_{p1} & \ldots & b_{\text{pn}} \\
\end{bmatrix}\begin{bmatrix}
a_{1j} \\
 \vdots \\
a_{\text{nj}} \\
\end{bmatrix}$$

$$= \begin{bmatrix}
\sum_{i}^{}{b_{11}a_{\text{ij}}} \\
 \vdots \\
\sum_{i}^{}{b_{p1}a_{\text{ij}}} \\
\end{bmatrix} = jth\ column\ of\ BA$$

So we have a general formula

$$\left\lbrack \text{TS} \right\rbrack_{\alpha}^{\gamma} = \left\lbrack T \right\rbrack_{\beta}^{\gamma}\left\lbrack S \right\rbrack_{\alpha}^{\beta}$$

Can now talk about inverses

$f:S_{1} \rightarrow S_{2},\ f^{- 1}$ is a function taking $S_{2} \rightarrow S_{1}$, when it exists, such that $y = f\left( x \right) \Leftrightarrow x = f^{- 1}(y)$

$f^{- 1}$ exists$\Leftrightarrow$ $f$ must be bijective

Injective?

Suppose $f\left( x_{1} \right) = f(x_{2})$, $x_{1} = f^{- 1}\left( f\left( x_{1} \right) \right) = f^{- 1}\left( f\left( x_{2} \right) \right) = x_{2}$

Surjective?

If $y \in S_{2}$, then set $x = f^{- 1}\left( y \right) \Rightarrow f\left( x \right) = y$

If $T \in L(V,W)$ is a bijection, then the inverse of $T$, $T^{- 1} \in L(W,V)$

If $w_{1},w_{2} \in W$, $T^{- 1}\left( aw_{1} + bw_{2} \right) = v$

Then $T\left( v \right) = aw_{1} + bw_{2} = aT\left( v_{1} \right) + bT\left( v_{2} \right)$

$T^{- 1}\left( aw_{1} + bw_{2} \right) =$ the vector that $T$ takes to $\text{aT}\left( v_{1} \right) + bT\left( v_{2} \right)$

$$T^{- 1}\left( aw_{1} + bw_{2} \right) = av_{1} + bv_{2}$$

---

## Lec Oct 16

If $T \in L(V,W)$ is bijective, then $T^{- 1} \in L(W,V)$

Proof

If $S = T^{- 1}$, WTS $S\left( aw_{1} + bw_{2} \right) = v$

$\Rightarrow S\left( aw_{1} + bw_{2} \right) = aS\left( w_{1} \right) + bS(w_{2})$

$T\left( v \right) = aw_{1} + bw_{2} = aT\left( v_{1} \right) + bT\left( v_{2} \right)$ by surjectivity

$S\left( aw_{1} + bw_{2} \right) = the\ vector\ T\ takes\ to\ \text{aT}\left( v_{1} \right) + bT\left( v_{2} \right) = av_{1} + bv_{2}$ by injectivity and

$= aT^{- 1}\left( v_{1} \right) + bT^{- 1}\left( v_{2} \right) = aS\left( w_{1} \right) + bS(w_{2})$

$T$ is invertible $\Leftrightarrow$ $T$ is bijective

$V\& W$ isomorphism $\Leftrightarrow \exists$ bijective linear $T:V \rightarrow W$

Bijective Linear $T =$ isomorphism

Notate as $V \approx = W$

$$\left( T^{- 1}T \right)\left( v \right) = v\ so\ T^{- 1}T = I_{v}$$

$$\left( TT^{- 1} \right)\left( w \right) = w\ so\ TT^{- 1} = I_{w}$$

Ex.

$I_{v} \in L(V,V)$ is an isomorphism

$R_{\theta} \in L(\mathbb{R}^{2},\mathbb{R}^{2})$ is an isomorphism

Let $V,W$ be finite dimensional, $V$ isomorphism $W$ iff $\dim V = \dim W$

Proof

If $V$ isomorphism $W$, $\exists$ isomorphism $T \in L\left( V,W \right)$

$\dim{\ker T\ } = 0\ $injectivity

$\dim\text{Im\ T} = \dim W$ surjectivity

$\text{Dim}V\text{\ is}\dim{\ker T} + \dim\text{Im\ T} = \dim W$

For other direction suppose $\dim V = \dim W$

$\alpha = v_{i},\ \beta = w_{i}$ basis for $V,W$ respectively

Define $T\left( v_{i} \right) = w_{i}$

$T\left( v \right) = T\left( \sum a_{i}v_{i} \right) = \sum a_{i}T(v_{i})$

Clearly $T$ is bijective

Ex.

$V,W \subset \mathbb{R}^{4}$ defined by

$V = \left\{ \left( x_{1},x_{2},x_{3},x_{4} \right) \middle| x_{1} + x_{2} - x_{3} - x_{4} = 0 \right\}$

$W = \left\{ \left( x_{1},x_{2},x_{3},x_{4} \right) \middle| 2x_{1} - 3x_{2} + x_{3} - x_{4} = 0 \right\}$

$\dim V = \dim W = 3$

So $V$ isomorphism $W$

$\alpha = \left\{ \begin{bmatrix}
 - 1 \\
1 \\
0 \\
0 \\
\end{bmatrix},\begin{bmatrix}
1 \\
0 \\
1 \\
0 \\
\end{bmatrix},\ \begin{bmatrix}
1 \\
0 \\
0 \\
1 \\
\end{bmatrix}\text{\ \ } \right\}$

$\beta = \left\{ \begin{bmatrix}
3 \\
2 \\
0 \\
0 \\
\end{bmatrix},\begin{bmatrix}
 - 1 \\
0 \\
2 \\
0 \\
\end{bmatrix},\begin{bmatrix}
1 \\
0 \\
0 \\
2 \\
\end{bmatrix} \right\}$

$T\begin{bmatrix}
 - 1 \\
1 \\
0 \\
0 \\
\end{bmatrix} = \begin{bmatrix}
3 \\
2 \\
0 \\
0 \\
\end{bmatrix},\ T\begin{bmatrix}
1 \\
0 \\
1 \\
0 \\
\end{bmatrix} = \begin{bmatrix}
 - 1 \\
0 \\
2 \\
0 \\
\end{bmatrix},\ T\begin{bmatrix}
1 \\
0 \\
0 \\
1 \\
\end{bmatrix} = \begin{bmatrix}
1 \\
0 \\
0 \\
2 \\
\end{bmatrix}$

$T\left( v \right) = T\left( av_{1} + a_{2}v_{2} + a_{3}v_{3} \right) = a_{1}\begin{bmatrix}
3 \\
2 \\
0 \\
0 \\
\end{bmatrix} + a_{2}\begin{bmatrix}
 - 1 \\
0 \\
2 \\
0 \\
\end{bmatrix} + a_{3}\begin{bmatrix}
1 \\
0 \\
0 \\
2 \\
\end{bmatrix}$

$\mathbb{R}^{n} \approx P_{n - 1}\mathbb{(R)}$

$T\left( e_{1} \right) = 1,\ T\left( e_{2} \right) = x,\ \ldots,\ T\left( e_{n} \right) = x^{n - 1}$

$E_{\text{kl}} \in M_{\text{mxn}}\mathbb{(R)}$

$E_{\text{kl}} = \left\lbrack a_{\text{ij}} \right\rbrack = 1\ if\ i = k,j = l,\ 0\ otherwise$

So it's a matrix with only $\text{kl}$ index as 1 with 0 everywhere else

$\mathbb{R}^{\text{mn}} \approx M_{\text{mxn}}\mathbb{(R)}$, by reading the columns

$E_{21} = \begin{bmatrix}
0 & 0 \\
1 & 0 \\
\end{bmatrix} \rightarrow e_{2} = \begin{bmatrix}
0 \\
1 \\
0 \\
0 \\
\end{bmatrix} \in \mathbb{R}^{4}$

If $T \in L\left( V,W \right),\ \alpha,\ \beta$ as the basis

$\left\lbrack T^{- 1} \right\rbrack_{\beta}^{\alpha} = \left( \left\lbrack T \right\rbrack_{\alpha}^{\beta} \right)^{- 1}$

Proof

$\left\lbrack T^{- 1}T \right\rbrack_{\alpha}^{\alpha} = \left\lbrack I \right\rbrack_{\alpha}^{\alpha}\ $

Then

$\left\lbrack I \right\rbrack_{\alpha}^{\alpha} = \left\lbrack T^{- 1}T \right\rbrack_{\alpha}^{\alpha} = \left\lbrack T^{- 1} \right\rbrack_{\beta}^{\alpha}\left\lbrack T \right\rbrack_{\alpha}^{\beta}$

$\left\lbrack T^{- 1} \right\rbrack_{\beta}^{\alpha} = \left( \left\lbrack T \right\rbrack_{\alpha}^{\beta} \right)^{- 1}$ since that matrix is square ($\left\lbrack T^{- 1} \right\rbrack_{\beta}^{\alpha}$)

Changing Basis

$T \in L(V,W)$

$a,b$ are basis so are $\overline{a},\overline{b}$

$\left\lbrack T \right\rbrack_{\overline{a}}^{\overline{b}}$ versus $\left\lbrack T \right\rbrack_{a}^{b}$

i.e. Metric versus Imperial

$\text{in\ }\mathbb{R}^{2}\ \ a = \left\{ \left( 1,1 \right),\left( 1, - 1 \right) \right\},\ b = \left\{ \left( 1,2 \right),\left( - 2,1 \right) \right\}$

Call them $u_{1},u_{2},\overline{u_{1}},\ \overline{u_{2}}$

Since $u_{1} \in \mathbb{R}^{2}$ and $b$ is spanning set for $\mathbb{R}^{2}$

We should be able to express $u_{1}$ in terms of $\overline{u_{1}},\ \overline{u_{2}}$

$u_{1} = \left( 1,1 \right) = \frac{3}{5}\left( 1,2 \right) - \frac{1}{5}\left( - 2,1 \right) = \frac{3}{5}\overline{u_{1}} - \frac{1}{5}\overline{u_{2}}$

$u_{2} = \left( 1, - 1 \right) = - \frac{1}{5}\left( 1,2 \right) - \frac{3}{5}\left( - 2,1 \right) = - \frac{1}{5}\overline{u_{1}} - \frac{3}{5}\overline{u_{2}}$

$u_{1}$ with respect to $b$ basis is $\left( \frac{3}{5}, - \frac{1}{5} \right)$

$u_{2}$ with respect to $b$ basis is $\left( - \frac{1}{5}, - \frac{3}{5} \right)$

$x = x_{1}u_{1} + x_{2}u_{2}$ for $a$ basis

$x = x_{1}\left( \frac{3}{5}\overline{u_{1}} - \frac{1}{5}\overline{u_{2}} \right) + x_{2}( - \frac{1}{5}\overline{u_{1}} - \frac{3}{5}\overline{u_{2}})$

$x = \left( \frac{3}{5}x_{1} - \frac{1}{5}x_{2} \right)\overline{u_{1}} + \left( - \frac{1}{5}x_{1} - \frac{3}{5}x_{2} \right)\overline{u_{2}}$

So $x$ can be represented in $b$ basis

$$\begin{bmatrix}
\overline{x_{1}} \\
\overline{x_{2}} \\
\end{bmatrix} = \begin{bmatrix}
\frac{3}{5} & - \frac{1}{5} \\
 - \frac{1}{5} & - \frac{3}{5} \\
\end{bmatrix}\begin{bmatrix}
x_{1} \\
x_{2} \\
\end{bmatrix}\ $$

This is called the change of basis matrix $\left\lbrack I \right\rbrack_{a}^{b}$

If $V$ is finite dimensional and $a,b$ are basis

$$\left\lbrack v \right\rbrack_{b} = \left\lbrack I \right\rbrack_{a}^{b}\left\lbrack v \right\rbrack_{a}$$

Proof follows from $I\left( v \right) = v$

$$\left\lbrack I \right\rbrack_{b}^{a}\left\lbrack v \right\rbrack_{b} = \left\lbrack v \right\rbrack_{a} \Rightarrow \left\lbrack I \right\rbrack_{a}^{b}\left\lbrack I \right\rbrack_{b}^{a}\left\lbrack v \right\rbrack_{b} = \left\lbrack I \right\rbrack_{a}^{b}\left\lbrack v \right\rbrack_{a} = \left\lbrack v \right\rbrack_{b}$$

So

$$\left\lbrack I \right\rbrack_{a}^{b}\left\lbrack I \right\rbrack_{b}^{a} = \left\lbrack I \right\rbrack_{b}^{b}$$

$$\left\lbrack I \right\rbrack_{a}^{b} = \left( \left\lbrack I \right\rbrack_{b}^{a} \right)^{- 1}\ $$

To invert change of basis matrix, change $a,b$

$$V = \mathbb{R}^{n},\ a = \left\{ u_{j} \right\},\ b = \left\{ e_{j} \right\}$$

$$u_{j} = \left( a_{1j},\ldots,a_{\text{nj}} \right)$$

$$\left\lbrack I \right\rbrack_{a}^{b} = \begin{bmatrix}
a_{11} & \ldots & a_{1n} \\
\ldots & \ldots & \ldots \\
a_{n1} & \ldots & a_{\text{nn}} \\
\end{bmatrix}$$

$$T \in L\left( V,W \right)$$

$$\left\lbrack T \right\rbrack_{\overline{a}}^{\overline{b}} = \left\lbrack I_{w} \right\rbrack_{b}^{\overline{b}}\left\lbrack T \right\rbrack_{a}^{b}\left\lbrack I_{v} \right\rbrack_{\overline{a}}^{a}$$

Proof

$\left\lbrack T \right\rbrack_{\overline{a}}^{\overline{b}} = \left\lbrack I_{w}TI_{v} \right\rbrack_{\overline{a}}^{\overline{b}} = \left\lbrack I_{w} \right\rbrack_{b}^{\overline{b}}\left\lbrack TI_{v} \right\rbrack_{\overline{a}}^{b} = \left\lbrack I_{w} \right\rbrack_{b}^{\overline{b}}\left\lbrack T \right\rbrack_{a}^{b}\left\lbrack I_{v} \right\rbrack_{\overline{a}}^{a}$

> Coordinatization of composition is equal to the matrix multiplication of the individual coordinatizations (Not very deep)

Definition

Let $A\& B$ be nxn matrixes

$A,B$ are similar if $\exists nxn\ invertible\ Q$

Such that $B = Q^{- 1}\text{AQ}$

Properties

$A$ is similar to itself (Let $Q = I$) (Reflexivity)

$A$ similar to $B \Leftrightarrow B$ similar to $A$ (Symmetric)

$A$ similar to $B$ and $A$ similar to $C \Leftrightarrow B$ similar to $C$ (Transitive)

These 3 properties are "equivalence relation"

Equivalence Relations induce partitions

$\left\lbrack A \right\rbrack_{S} = \left\{ B \in M_{\text{nxn}}\left( \mathbb{R} \right) \right|B\ similar\ to\ A\}$

"Conjugacy class" is the $\left\lbrack A \right\rbrack_{S}$

$\left\lbrack I \right\rbrack_{\overline{a}}^{\overline{b}}\text{\ is\ always\ similar\ to\ }\left\lbrack I \right\rbrack_{a}^{b}$

Representations of $T$ fall into one and only one conjugacy class

$$V = \mathbb{R}^{3},\ W = \mathbb{R}^{2}$$

$a = \left\{ \left( 3,0,1 \right),\left( 3,1,1 \right),\left( 2,1,1 \right) \right\}$

$\overline{a} = \left\{ \left( 1,1,1 \right),\left( 1,1,0 \right),\left( 1,0,0 \right) \right\}$

$b = \left\{ \left( 1,1 \right),\left( 1, - 1 \right) \right\}$

$\overline{b} = \{\left( 1,2 \right),( - 2,1)\}$

$E = \{ e_{1},e_{2},e_{3}\}$

Define $T:V \rightarrow W$

$\left\lbrack T \right\rbrack_{a}^{b} = \begin{bmatrix}
1 & 2 & - 1 \\
0 & 1 & - 1 \\
\end{bmatrix}$ we want to find $\left\lbrack T \right\rbrack_{\overline{a}}^{\overline{b}}$

$\left\lbrack T \right\rbrack_{\overline{a}}^{\overline{b}} = \left\lbrack I \right\rbrack_{b}^{\overline{b}}\left\lbrack T \right\rbrack_{a}^{b}\left\lbrack I \right\rbrack_{\overline{a}}^{a}$

We know $\left\lbrack I \right\rbrack_{b}^{\overline{b}},\ \left\lbrack T \right\rbrack_{a}^{b}$ so just find $\left\lbrack I \right\rbrack_{\overline{a}}^{a}$

$\left\lbrack I \right\rbrack_{\overline{a}}^{a} = \left\lbrack I \right\rbrack_{E}^{a}\left\lbrack I \right\rbrack_{\overline{a}}^{E} = \left( \left\lbrack I \right\rbrack_{a}^{E} \right)^{- 1}\left\lbrack I \right\rbrack_{\overline{a}}^{E} = \begin{bmatrix}
3 & 3 & 2 \\
0 & 1 & 1 \\
1 & 1 & 1 \\
\end{bmatrix}^{- 1}\begin{bmatrix}
1 & 1 & 1 \\
1 & 1 & 0 \\
1 & 0 & 0 \\
\end{bmatrix} = \begin{bmatrix}
0 & - 1 & 1 \\
1 & 1 & - 3 \\
 - 1 & 0 & 3 \\
\end{bmatrix}\begin{bmatrix}
1 & 1 & 1 \\
1 & 1 & 0 \\
1 & 0 & 0 \\
\end{bmatrix} = \begin{bmatrix}
0 & - 1 & 0 \\
 - 1 & 2 & 1 \\
2 & - 1 & - 1 \\
\end{bmatrix}$

Rest of the math comes easily

Suppose $\left\lbrack T \right\rbrack_{a}^{a} = \begin{bmatrix}
1 & 0 & 0 \\
1 & 1 & 0 \\
0 & 1 & 1 \\
\end{bmatrix}$ and we want $\left\lbrack T \right\rbrack_{\overline{a}}^{\overline{a}}\ $

$$\left\lbrack T \right\rbrack_{\overline{a}}^{\overline{a}} = \left\lbrack I \right\rbrack_{a}^{\overline{a}}\ \left\lbrack T \right\rbrack_{a}^{a}\ \left\lbrack I \right\rbrack_{\overline{a}}^{a}\ $$

From earlier we know that

$$\left\lbrack I \right\rbrack_{a}^{\overline{a}} = \begin{bmatrix}
0 & - 1 & 0 \\
 - 1 & 2 & 1 \\
2 & - 1 & - 1 \\
\end{bmatrix}$$

Find inverse and then just do mindless chore

Eigen Problems

*Fuck my ass*

In general, linear transformation do stretching and rotating

Degenerate ellipse are lines and they need to be gunned down in the street

Generic $T:$ circles $\rightarrow$ ellipses

> Might be the case that some vectors only get stretched, i.e. $T\left( x \right) = \lambda x$, $x \neq 0,$ then $x$ is an eigen vector of $T$, and with an eigenvalue $\lambda$
>
> For matrix $A_{\text{nxn}}$, $x \neq 0\ Ax = \lambda x \rightarrow \left( A - \lambda I \right)x = 0$
>
> Want non trivial solutions to null space of $\left( A - \lambda I \right)$
>
> In more general terms, want nontrivial elements of $\ker{(T - \lambda)}$

$$A = \begin{bmatrix}
1 & 1 \\
4 & 1 \\
\end{bmatrix}$$

$$\det\left( \begin{bmatrix}
1 & 1 \\
4 & 1 \\
\end{bmatrix} - \lambda\begin{bmatrix}
1 & 0 \\
1 & 0 \\
\end{bmatrix} \right) = \det\left( \begin{bmatrix}
1 - \lambda & 1 \\
4 & 1 - \lambda \\
\end{bmatrix} \right) = 0$$

> =0 since determinant being zero makes it in the nullspace
>
> Think about Transformations which don't have determinants

---

## Lec Oct 23

$$\left( A - \lambda I \right)x = 0 \Leftrightarrow \left( A - \lambda I \right)\text{\ not\ inveritble}$$

$$\Leftrightarrow \det\left( A - \lambda I \right) = 0$$

Matrices are never injective, surjective or bijective, only transformations are

Memorize the equivalent definitions of invertibility

Characteristic polynomial

$$P_{A}\left( \lambda \right) = \det\left( A - \lambda I \right)$$

Roots of it are eigenvalues

$$\det\left( \begin{bmatrix}
1 & 1 \\
4 & 1 \\
\end{bmatrix} - \begin{bmatrix}
\lambda & 0 \\
0 & \lambda \\
\end{bmatrix} \right) = \left( 1 - \lambda \right)^{2} - 4 = \left( \lambda - 3 \right)\left( \lambda + 1 \right)$$

Eigenvalues are $3\ and - 1$

Plug in to find eigenvectors

$$A - \lambda I = \begin{bmatrix}
 - 2 & 1 \\
4 & - 2 \\
\end{bmatrix} = \begin{bmatrix}
 - 2 & 1 \\
0 & 0 \\
\end{bmatrix} \Rightarrow - 2x_{1} + x_{2} = 0$$

$\begin{bmatrix}
1 \\
2 \\
\end{bmatrix}$ works

$$A - \lambda I = \begin{bmatrix}
2 & 1 \\
4 & 2 \\
\end{bmatrix} = 2x_{1} + x_{2} = 0 \Rightarrow \begin{bmatrix}
 - 1 \\
2 \\
\end{bmatrix}$$

Plug and chug to check

$$T_{A}\left( x \right) = \begin{bmatrix}
1 & 1 \\
4 & 1 \\
\end{bmatrix}x$$

$$T_{A}:span\left\{ \begin{bmatrix}
1 \\
2 \\
\end{bmatrix} \right\} \rightarrow span\left\{ \begin{bmatrix}
1 \\
2 \\
\end{bmatrix} \right\}$$

$$T_{A}:span\left\{ \begin{bmatrix}
 - 1 \\
2 \\
\end{bmatrix} \right\} \rightarrow span\left\{ \begin{bmatrix}
 - 1 \\
2 \\
\end{bmatrix} \right\}$$

These are the lines that are not rotated in $T_{A}$, also know as invariant subspaces

In General, eigenspaces $E_{\lambda} = \{ x \in \mathbb{R}^{n},\ Ax = \lambda x\}$ is eigenspace of $A$

This eigenspace is equivalent to $Nul(A - \lambda I)$

Consider $T:V \rightarrow V$

$$E_{\lambda} = \left\{ x \in V \middle| T\left( x \right) = \lambda x \right\}$$

$$= \ker{(T - \lambda I)}$$

**Not every element in Eigenspaces are eigenvectors, only 0 is not**

Eigen vectors are the nonzero values of eigenspaces

$$Ax = \lambda x \rightarrow Acx = cAx = c\lambda x = \lambda\left( \text{cx} \right)$$

$$\forall c \neq 0,\ cx\ is\ also\ eigenvectos\ of\ A\ with\ value\ \lambda$$

$$\ker T = E_{0}$$

Ex

$$T = \frac{d}{\text{dx}},\ V = C^{\infty}\left( \mathbb{R} \right)$$

Find the eigenstuff of $T$

$$E_{\lambda} = \left\{ x \in V \middle| T\left( x \right) = \lambda x \right\}$$

$$E_{1} = e^{x}$$

$$\frac{d}{\text{dx}}f = \lambda f,\ f \neq 0$$

$$f\left( x \right) = ce^{\text{λx}},\ c \neq 0$$

$$\text{λ\ can\ be\ zero}$$

Ex.

$$T = \frac{d^{2}}{dx^{2}}\ V = C^{\infty}\left( \mathbb{R} \right)$$

$$\frac{d^{2}}{dx^{2}}f = \lambda f$$

$$f\left( x \right) = \frac{c}{\lambda}e^{\text{λx}}$$

$$f\left( x \right) = c_{1}e^{\sqrt{\lambda}x} + c_{2}e^{\sqrt{\lambda}x} = a\cosh{\sqrt{\lambda}x} + b\sinh{\sqrt{\lambda}x},\ for\ \lambda > 0$$

Some other shit for other things

Ex.

$$T = proj_{\begin{bmatrix}
1 \\
1 \\
\end{bmatrix}}\ \ V = \mathbb{R}^{2}$$

$$E_{\lambda} = \left\{ x \in V \middle| T\left( x \right) = \lambda x \right\}$$

$$E_{0} = span\ \{(1, - 1)\}$$

Calculate, where $\epsilon$ is the standard basis

$$\left\lbrack \text{pro}j_{\left\lbrack 1,1 \right\rbrack} \right\rbrack_{\epsilon}^{\epsilon}$$

$$\text{pro}j_{\left\lbrack 1,1 \right\rbrack} = \frac{dd^{T}}{d^{T}d} = \frac{\left\lbrack 1,1 \right\rbrack\begin{bmatrix}
1 \\
1 \\
\end{bmatrix}}{\begin{bmatrix}
1 \\
1 \\
\end{bmatrix}\left\lbrack 1,1 \right\rbrack} = \begin{bmatrix}
\frac{1}{2} & \frac{1}{2} \\
\frac{1}{2} & \frac{1}{2} \\
\end{bmatrix}$$

$$\left\lbrack \left\lbrack \text{pro}j_{\begin{bmatrix}
1 \\
1 \\
\end{bmatrix}}e_{1} \right\rbrack_{\epsilon}\left\lbrack \text{pro}j_{\begin{bmatrix}
1 \\
1 \\
\end{bmatrix}}e_{2} \right\rbrack_{\epsilon} \right\rbrack = \left\lbrack \frac{e_{1} \cdot \begin{bmatrix}
1 \\
1 \\
\end{bmatrix}\begin{bmatrix}
1 \\
1 \\
\end{bmatrix}}{2}\frac{e_{2} \cdot \begin{bmatrix}
1 \\
1 \\
\end{bmatrix}\begin{bmatrix}
1 \\
1 \\
\end{bmatrix}}{2}\  \right\rbrack = \begin{bmatrix}
\frac{1}{2} & \frac{1}{2} \\
\frac{1}{2} & \frac{1}{2} \\
\end{bmatrix}$$

Ex.

$$T:P_{2} \rightarrow P_{2}$$

$$where\ T:f \rightarrow f\left( x \right) + \left( x + 1 \right)f^{'}\left( x \right)$$

$$b = \{ 1,x,x^{2}\}$$

$$\left\lbrack T \right\rbrack_{b}^{b} = \begin{bmatrix}
1 & 1 & 0 \\
0 & 2 & 2 \\
0 & 0 & 3 \\
\end{bmatrix}$$

Find the eigenthings, since it's a triangular (upper or lower) matrix, the eigen values are the diagonal

$$p\left( \lambda \right) = - \left( \lambda - 1 \right)\left( \lambda - 2 \right)\left( \lambda - 3 \right)$$

For $\lambda = 1$:

$$x_{1} + x_{2} = x_{1}$$

$$2x_{2} + 2x_{3} = x_{2}$$

$$3x_{3} = x_{3}$$

$$x_{2} = x_{3} = 0,\ x_{1} = anything \Rightarrow \begin{bmatrix}
1 \\
0 \\
0 \\
\end{bmatrix}$$

Corresponds to $1$

For $\lambda = 2:$

$$x_{1} + x_{2} = 2x_{1}$$

$$2x_{2} + 2x_{3} = 2x_{2}$$

$$3x_{3} = 2x_{3}$$

$$x_{3} = 0 \Rightarrow x_{2} = x_{1} \Rightarrow \begin{bmatrix}
1 \\
1 \\
0 \\
\end{bmatrix}$$

Corresponds to $1 + x$

For $\lambda = 3:$

$$x_{1} + x_{2} = 3x_{1}$$

$$2x_{2} + 2x_{3} = 3x_{2}$$

$$3x_{3} = 3x_{3}$$

$$2x_{3} = x_{2},\ x_{2} = 2x_{1}$$

$$\text{must\ be\ of\ the\ form\ }\begin{bmatrix}
1 \\
2 \\
1 \\
\end{bmatrix}$$

Corresponds to $1 + 2x + x^{2}$

Characteristic Equation

$$p_{A}\left( \lambda \right) = 0$$

Eigenvalues are invariants, i.e. eigenvalues are basis independent

$$B = Q^{- 1}\text{AQ}$$

Where the $Q$s are like the change of basis

$$p_{B}\left( \lambda \right) = \det\left( B - \lambda I \right) = \det\left( Q^{- 1}AQ - \lambda I \right) = \det\left( Q^{- 1}\left( AQ - \lambda Q \right) \right) = \det\left( Q^{- 1}\left( A - \lambda I \right)Q \right)$$

$$\det\left( Q^{- 1} \right)\det\left( A - \lambda I \right)\det\left( Q \right) = \frac{1}{\det\left( Q \right)}\det\left( A - \lambda I \right)\det\left( Q \right) = \det\left( A - \lambda I \right) = p_{A}\left( \lambda \right)$$

$$\Rightarrow When\ A\ similar\ to\ B,\ p_{A}\left( \lambda \right) = p_{B}\left( \lambda \right)$$

Meaning that, for some transformation $T$

$$\det T = \det\left\lbrack T \right\rbrack_{b}^{b}$$

Where $b$ can be any basis

Trace Map

$$A = a_{\text{ij}}\ 1 \leq i,j \leq n$$

$$\text{Tr}\left( A \right) = a_{11} + \ldots + a_{\text{nn}}$$

Trace is the sum of the diagonal entries

Trace is linear

$$\text{Tr}\left( aA + bB \right) = aTr\left( A \right) + bTr\left( B \right)$$

$$So\ T:M_{\text{nxn}}\mathbb{\rightarrow R\ }\text{is\ linear}$$

$$\text{Tr}\left( \text{ABC} \right) = Tr\left( \text{BC}A \right) = Tr(CAB)$$

Trace is invariant under cyclic permutations (take first element and move it to the back)

So

$$\text{Tr}\left( B \right) = Tr\left( Q^{- 1}\text{AQ} \right) = Tr\left( \text{AQ}Q^{- 1} \right) = Tr\left( A \right)$$

SO if A is similar to B then $\text{Tr}\left( B \right) = Tr\left( A \right)$

$$A = \begin{bmatrix}
a & b \\
c & d \\
\end{bmatrix}$$

$$p_{A}\left( \lambda \right) = \det\left( \begin{bmatrix}
a - \lambda & b \\
c & d - \lambda \\
\end{bmatrix} \right)$$

$$= \left( a - \lambda \right)\left( d - \lambda \right) - bc$$

$$= ad - \lambda a - \lambda d + \lambda^{2} - bc$$

$$= \lambda^{2} - \lambda\left( a + d \right) + ad - bc$$

$$= \lambda^{2} - \lambda\text{Tr}\left( A \right) + \det\left( A \right)$$

Memorize for calculating characteristic polynomials

Lets plug in some crazy shit

$$A^{2} - ATr\left( A \right) + \det A\left( I \right) = \begin{bmatrix}
a & b \\
c & d \\
\end{bmatrix}\begin{bmatrix}
a & b \\
c & d \\
\end{bmatrix} - \begin{bmatrix}
a & b \\
c & d \\
\end{bmatrix}\left( a + d \right) + \begin{bmatrix}
ad - bc & 0 \\
0 & ad - bc \\
\end{bmatrix}$$

$$= \begin{bmatrix}
a^{2} + bc & ab + bd \\
ac + cd & bc + d^{2} \\
\end{bmatrix} - \begin{bmatrix}
a^{2} + ad & ab + bd \\
ac + cd & ad + d^{2} \\
\end{bmatrix} + \begin{bmatrix}
ad - bc & 0 \\
0 & ad - bc \\
\end{bmatrix}$$

$$= 0$$

I.e. a 2x2 matrix satisfies its own characteristic equation

Cayley Hamilton Theorem

Let $A$ be $\text{nxn}$

Have

$$p_{A}\left( \lambda \right) = \sum_{i = 0}^{n}{c_{i}\lambda^{i}}$$

Then

$$\sum_{i = 0}^{n}{c_{i}A^{i}} = 0$$

Let A is nxn matrix have distinct eigenvalues $\lambda_{1},\ldots,\lambda_{k}$

Where $\lambda_{i}$ is an $m_{i}$-fold root of $p_{A}\left( \lambda \right)$

i.e. $\lambda_{i}\ $is root with algebraic multiplicity $m_{i}$ then

$$\sum_{i = 1}^{k}m_{i} \leq n$$

Ex

$$p_{A}\left( \lambda \right) = \left( \lambda - 5 \right)^{2}\left( \lambda - 3 \right)\left( \lambda + 1 \right)^{6}$$

$$m_{1} = 2$$

$$m_{2} = 1$$

$$m_{3} = 6$$

Proof

$$p_{A}\left( \lambda \right) = \pm \left( \lambda - \lambda_{1} \right)^{m_{1}}\ldots\left( \lambda - \lambda_{k} \right)^{m_{k}}q\left( \lambda \right)$$

$$0 \leq \deg\left( q \right) = n - \left( \sum_{i = 1}^{k}m_{i} \right)$$

Ex

$$A = \begin{bmatrix}
1 & 3 \\
0 & 1 \\
\end{bmatrix}$$

$$p_{A}\left( \lambda \right) = \lambda^{2} - 2\lambda + 1 = \left( \lambda - 1 \right)^{2}$$

$\lambda = 1$ is a double root $m_{1} = 2$

Eigenvectors are $E_{1} = span\{ e_{1}\}$

$\dim\left( E_{1} \right) = 1 < 2$

Diagonalizability

$T \in L\left( V,V \right)$

Where $V$ is finite dimensional vector spaces

$T$ is diagonalizable if it admits an eigen-basis

Admitting means that there exists basis $\text{a\ }$of $V$ such that every element of $a$ is an eigenvector of $T$

If $T$ is diagonalizable, and $a$ is an eigen basis, then

$\left\lbrack T \right\rbrack_{a}^{a} =$ Diagonalizable matrix with a diagonal of the lambda values, but there can be repeats

$T$ is diagonalizable iff $\left\lbrack T \right\rbrack_{b}^{b}$ is similar to a diagonal matrix where $b$ is any basis of $V$

Proof

If Diagonalizable with eigenbasis $a$, then $\left\lbrack T \right\rbrack_{a}^{a} = D$ is diagonal, and $\left\lbrack T \right\rbrack_{b}^{b} = \left\lbrack T \right\rbrack_{a}^{b}D\left\lbrack T \right\rbrack_{b}^{a}$

So $\left\lbrack T \right\rbrack_{b}^{b}$ is similar to $D$

If $\left\lbrack T \right\rbrack_{b}^{b}$ is similar to $D$

Then $\left\lbrack T \right\rbrack_{b}^{b} = PDP^{- 1}$

For some $P$

$$\left\lbrack T \right\rbrack_{b}^{b}P = PD = \left\lbrack p_{1}\ldots p_{n} \right\rbrack\lbrack d_{1}\ldots d_{n}\ \ but\ this\ one\ is\ on\ the\ diagonal\rbrack$$

$$\left\lbrack \left\lbrack T \right\rbrack_{b}^{b}p_{1}\ldots..\left\lbrack T \right\rbrack_{b}^{b}p_{n} \right\rbrack = \left\lbrack d_{1}p_{1}\ldots d_{n}p_{n} \right\rbrack$$

So

$$\left\lbrack T \right\rbrack_{b}^{b}p_{i} = d_{1}p_{1},\ p_{i} \neq 0$$

$d_{i}$ are the eigenvalues, and $p_{i}$ are the eigenvalues

So there are $n$ independent eigen vectors, meaning there is a eigen basis of $\left\lbrack T \right\rbrack_{b}^{b}$

Therefore $T$ admits an eigenbasis

$$R_{\theta} = \begin{bmatrix}
\cos\theta & - sin\theta \\
\sin\theta & \cos\theta \\
\end{bmatrix},\ where\ \theta \neq \text{kπ}$$

$$V = \mathbb{R}^{3},\ A = \begin{bmatrix}
2 & 2 & 4 \\
2 & 2 & 4 \\
2 & 2 & 4 \\
\end{bmatrix}$$

$$\lambda = 8,\ eigenvector\ \begin{bmatrix}
1 \\
1 \\
1 \\
\end{bmatrix}$$

$$\lambda = 0,\ eigenvector\ \begin{bmatrix}
2 \\
0 \\
 - 1 \\
\end{bmatrix}\begin{bmatrix}
0 \\
2 \\
 - 1 \\
\end{bmatrix}$$

Since has 3 eigen basis, therefore it is diagonalizable

---

## Midterm Prep

Question 1

Let $V$ be a real vector space with zero vector $0 \in V$

Show that $\forall c\mathbb{\in R,\ }c \cdot 0 = 0$

$$\text{Let\ c}\mathbb{\in R,\ }take\ the\ zero\ vector\ 0 = \begin{bmatrix}
0 \\
 \vdots \\
0 \\
\end{bmatrix}$$

$$We\ know\ that\ c \cdot 0 = \begin{bmatrix}
c \cdot 0 \\
 \vdots \\
c \cdot 0 \\
\end{bmatrix}$$

$$We\ know\ that\ \forall c\mathbb{\in R,\ }c \cdot 0 = 0$$

$$So\ c \cdot 0 = \begin{bmatrix}
0 \\
 \vdots \\
0 \\
\end{bmatrix} = 0$$

Or just use additive inverse to get $c0 = c(0 + 0)$

Q.E.D.

Show that $\forall c\mathbb{\in R,\ \forall}v \in V,\ cv = 0 \Rightarrow c = 0 \vee v = 0$

Assume, for the sake of contradiction, that $\exists c\mathbb{\in R,\ }v \in V\ \ s.t.\ \ cv = 0 \land c \neq 0 \land v \neq 0$

Assume $V \in \mathbb{R}^{n}$, where $n\mathbb{\in N}$

We know that

$$cv = 0$$

$$c \cdot \begin{bmatrix}
v_{1} \\
 \vdots \\
v_{n} \\
\end{bmatrix} = \begin{bmatrix}
0 \\
 \vdots \\
0 \\
\end{bmatrix}$$

$$\begin{bmatrix}
cv_{1} \\
 \vdots \\
cv_{n} \\
\end{bmatrix} = \begin{bmatrix}
0 \\
 \vdots \\
0 \\
\end{bmatrix}$$

Since know $v \neq 0$, there must be at least one $v_{i} \neq 0,\ i\mathbb{\in N \cap \lbrack}1,n\rbrack$

So we have

$$cv_{i} = 0,\ where\ c \neq 0\ and\ v_{i} \neq 0$$

This is a contradiction as no real nonzero numbers multiplied by another real nonzero number is 0.

Therefore, our assumption is false, and we are done.

**Do proof by contrapositive**

Question 2

Suppose $V$ is a vector space with subspaces $W_{1},W_{2} \subseteq V$. Show that

$$W_{1} \cup W_{2}\ is\ a\ subspace\ of\ V \Leftrightarrow W_{1} \subseteq W_{2} \vee W_{2} \subseteq W_{1}$$

Let's prove $W_{1} \cup W_{2}\ is\ a\ subspace\ of\ V \Rightarrow W_{1} \subseteq W_{2} \vee W_{2} \subseteq W_{1}$

Assume $W_{1} \cup W_{2}\text{\ is\ a\ subspace\ of\ V}$

Let $W_{1} = span\left\{ v_{1},\ldots,v_{n} \right\}$, $W_{2} = span\left\{ z_{1},\ldots,z_{m} \right\}$

Assume for the sake of contradiction $!\left( W_{1} \subseteq W_{2} \right) \land !\left( W_{2} \subseteq W_{1} \right)$

i.e. There must exist $v_{i} \in \left\{ v_{1},\ldots,v_{n} \right\}$ that is not in $W_{2}$

and There must exist $z_{j} \in \left\{ z_{1},\ldots,z_{m} \right\}$ that is not in $W_{1}$

Meaning that exists $w_{1} \in W_{1}$ s.t. $w_{1} = 0v_{1} + \ldots + 0v_{i - 1} + v_{i} + 0v_{i + 1} + \ldots + 0v_{n} = v_{i}$

And exists $w_{2} \in W_{2}$ s.t. $w_{2} = 0z_{1} + \ldots + 0z_{j - 1} + z_{j} + 0z_{j + 1} + \ldots + 0z_{m} = z_{j}$

And since $w_{1},w_{2} \in W_{1} \cup W_{2}$, and $W_{1} \cup W_{2}\text{\ is\ a\ subspace\ of\ V}$, we know that

$$w_{1} + w_{2} = v_{i} + z_{j} \in W_{1} \cup W_{2}$$

But since $z_{j} \notin W_{1},\ v_{i} + z_{j} \notin W_{1}$

Similarly, $v_{i} \notin W_{2},\ v_{i} + z_{j} \notin W_{2}$

> Therefore $w_{1} + w_{2} \notin W_{1} \cup W_{2}$, which contradicts our assumption as subspaces are closed under addition. Therefore, our assumption must be false and we are done.

Let's prove $W_{1} \subseteq W_{2} \vee W_{2} \subseteq W_{1} \Rightarrow W_{1} \cup W_{2}\text{\ is\ a\ subspace\ of\ V}$

Assume $W_{1} \subseteq W_{2} \vee W_{2} \subseteq W_{1}$

Without loss of generality assume $W_{1} \subseteq W_{2}$

Since everything in $W_{1}$ is already contained within $W_{2}$, we know that $W_{1} \cup W_{2} = W_{2}$

And we already know $W_{2}$ is a subspace of $V$ so $W_{1} \cup W_{2}$ must also be a subspace of $V$

Q.E.D.

Question 3

Suppose $V$ is a vector space with a subset $S \subseteq V$. Show that $S$ is linearly independent $\Leftrightarrow$ Every finite subset of $S$ is linearly independent.

Let's show $S$ is linearly independent $\Rightarrow$ Every finite subset of $S$ is linearly independent

Let $S^{'} \subset S$

Suppose for some $v_{1},\ldots,v_{n} \in S^{'},\ c_{1},\ldots,c_{n}\mathbb{\in R}$

$$c_{1}v_{1} + \ldots + c_{n}v_{n} = 0$$

If $S'$ were to be linearly independent, then there would only be the trivial solution to this

But since $S^{'} \subset S$, this means that $v_{1},\ldots,v_{n} \in S$

And since $S$ is linearly independent, we know that $c_{1} = \ldots = c_{n} = 0$

Therefore $S'$ is linearly independent too.

Let's show Every finite subset of $S$ is linearly independent $\Rightarrow \ S$ is linearly independent

Since $S$ is a finite subset of itself, $S$ is linearly independent

Assume wlog true

Q.E.D.

Question 4

An $\text{nxn}$ matrix $A$ is said to be $\text{upper\ triangular}$ if for each $i > j$ we have $A_{\text{ij}} = 0$, where $A_{\text{ij}}$ is the element of the $i$th row and $j$th column of $A$. Suppose $A_{\text{ii}} \neq 0$ for $1 \leq i \leq n$. Show columns of $A$ are linearly independent.

Since everything below and to the left of the main diagonal is 0, if we were to separate the columns of $A$ into their own vectors, we can subtract multiples of the first column (which is just a number above $n - 1$ zeroes) from the rest of the columns, then repeat the process with all $n$ columns, this results in a set of linearly independent vectors.

Version 2:

Rank $= n \Rightarrow$ Lin Ind

Question 5

Given finite dimensional vector spaces $V,W$. Define direct product as

$$VxW = \left\{ \left( v,w \right):v \in V,\ w \in W \right\}$$

Given $\left( v_{1},w_{1} \right),\left( v_{2},w_{2} \right) \in VxW,\ c\mathbb{\in R}$

Addition is defined as:

$$\left( v_{1},w_{1} \right) + \left( v_{2},w_{2} \right) = \left( v_{1} + v_{2},w_{1} + w_{2} \right)$$

Scalar Multiplication defined as

$$c\left( v_{1},w_{1} \right) = \left( \text{cv}_{1},\text{cw}_{1} \right)$$

Part A

Verify $Vx\text{W\ }$is a vector space

Let $\left( v_{1},w_{1} \right),\left( v_{2},w_{2} \right),\left( v_{3},w_{3} \right) \in VxW,\ c,d\mathbb{\in R}$

$$c\left\lbrack \left( v_{1},w_{1} \right) + \left( v_{2},w_{2} \right) \right\rbrack = c\left( v_{2} + v_{1},w_{2} + w_{1} \right) = \left( c\lbrack v_{2} + v_{1}\rbrack,c\lbrack w_{2} + w_{1}\rbrack \right) = \left( cv_{2} + cv_{1},cw_{2} + cw_{1} \right) = \left( cv_{1},cw_{1} \right) + \left( cv_{2},cw_{2} \right) = c\left( v_{1},w_{1} \right) + c\left( v_{2},w_{2} \right)$$

$$\left( c + d \right)\left( v_{1},w_{1} \right) = \left( \left( c + d \right)v_{1},\left( c + d \right)w_{1} \right) = \left( cv_{1} + dv_{1},\text{cw}_{1} + dw_{1} \right) = c\left( v_{1},w_{1} \right) + d\left( v_{1},w_{1} \right)$$

$$\left\lbrack \left( v_{1},w_{1} \right) + \left( v_{2},w_{2} \right) \right\rbrack + \left( v_{3},w_{3} \right) = \left( v_{1} + v_{2} + v_{3},w_{1} + w_{2} + w_{3} \right) = \left\lbrack \left( v_{1},w_{1} \right) + \left( v_{3},w_{3} \right) \right\rbrack + \left( v_{2},w_{2} \right)$$

$$c\left\lbrack d\left( v_{1},w_{1} \right) \right\rbrack = c\left( dv_{1},dw_{1} \right) = \left( \text{cd}v_{1},cdw_{1} \right) = d\left( cv_{1},cw_{1} \right) = d\left\lbrack c\left( v_{1},w_{1} \right) \right\rbrack$$

$$\left( v_{1},w_{1} \right) + \left( v_{2},w_{2} \right) = \left( v_{1} + v_{2},w_{1} + w_{2} \right) = \left( v_{2} + v_{1},w_{2} + w_{1} \right) = \left( v_{2},w_{2} \right) + \left( v_{1},w_{1} \right)$$

$$1*\left( v_{1},w_{1} \right) = \left( v_{1},w_{1} \right)$$

$$\left( v_{1},w_{1} \right) + \left( - v_{1}, - w_{1} \right) = (0,0)$$

$$\left( v_{1},w_{1} \right) + \left( 0,0 \right) = \left( v_{1},w_{1} \right)$$

So $(0,0)$ is the additive identity

And 1 is the multiplicative identity

Part B

If $0_{v} \in V,\ 0_{w} \in W$ are the respective zero vectors, whats the zero vector for $VxW$? Prove it

The zero vector is just the additive identity for the vector space, so for $VxW$, its $(0_{v},0_{w})$

Since

$$\left( v_{1},w_{1} \right) + \left( 0_{v},0_{w} \right) = \left( v_{1},w_{1} \right)$$

Part C

Let $B = \{ v_{1},\ldots,v_{n}\}$ be a basis for $V$, so it has dimension $n$

Let $C = \{ w_{1},\ldots,w_{m}\}$ be a basis for $W$, so it has dimension $m$

We construct $D = \left\{ \left( v_{i},0 \right),\left( 0,w_{j} \right):i = 1,2,\ldots,n\ j = 1,2,\ldots,m \right\}$, so it has dimension $m + n$

We now show that its linearly independent

Even if there exists $v_{i},w_{j}$ such that $v_{i} = w_{j}$

The basis elements they create in $D$ are linearly independent since $\left( v_{i},0 \right) \notin span\{(0,v_{i})\}$

Therefore $\dim\left\{ VxW \right\} = \dim\left\{ V \right\} + dim\{ W\}$

Suppose $x + y + z = 0 \in V$

Show that $\text{span}\left\{ x,y \right\} = span\{ y,z\}$

$$\text{span}\left\{ x,y \right\} = \left\{ cx + dy \middle| c,d\mathbb{\in R} \right\} =$$

Show that spans are subsets of each other

i.e. $\left\{ x,y \right\} \in span\left\{ y,z \right\},\ \left\{ y,z \right\} \in span\{ x,y\}$

and $y = y,x = - y - z,\ y = y,\ z = - x - y$

So q.e.d.

$V$ is a RVS, $x,y,z \in V$

Show that $\alpha = \left\{ x,y,z \right\}$ is basis of $V \Leftrightarrow$ $\beta = \{ x + y,y + z,\ z + x\}$ is a basis of $V$

Assume $\alpha$ is a basis:

Show $\beta$ spans $V$: let $v \in V$

Just show that $\left\{ x,y,z \right\} \in span\{\beta\}$

Then show lin ind

Take linear combination in $\beta$, rearrange to look like $\alpha$ then use lin ind of $\alpha$ to show lin ind

Let $M_{\text{nxm}}$ be the space of $\text{nxn}$ matrices

Define

$$W_{1} = \{ A \in M_{\text{nxn}}:A^{T} = A\}$$

$$W_{2} = \{ A \in M_{\text{nxn}}:A^{T} = - A\}$$

Part A

Show $W_{1},W_{2}$ are subspaces, i.e.:

$$cA_{1} + A_{2} \in W_{1}$$

We know that

$$\left( rA + B \right)^{T} = \text{rA}^{T} + B^{T} = - rA - B = - \left( rA + B \right) \in W_{2}$$

So $W_{2}$ is a subspace

Part B

What does it mean to say $M_{\text{nxm}} = W_{1} + W_{2}$ Where + is a plus with circle around it

Means that anything in $M_{\text{nxm}}$ can be made up by an element from $W_{1}$ summed with an element from $W_{2}$ and $W_{1} \cap W_{2} = \{ 0\}$

Part C

Prove $M_{\text{nxm}} = W_{1} + W_{2}$

Suppose $A \in W_{1} \cap W_{2} \Rightarrow A = A^{T} = - A \Rightarrow 2A = 0 \Rightarrow A = 0$

So $W_{1} \cap W_{2} = \left\{ 0 \right\}$

WTS $M_{\text{nxm}}$ can be made up by an element from $W_{1}$ summed with an element from $W_{2}$

$$A = \frac{A + A^{T}}{2} + \frac{A - A^{T}}{2} \Rightarrow M_{\text{nxm}} = W_{1} + W_{2}$$

Part D

What is $dim\{ W_{1}\}$

Symmetric matrices are determined by the values on the diagonal and above it

So on the diagonal is $n$ entries

Above it there are $n - 1$

So

$$\dim\left\{ W_{1} \right\} = n + \left( n - 1 \right) + \left( n - 2 \right) + \ldots + 1 = \frac{n + 1}{2}n = \frac{1}{2}\left( n^{2} + n \right)$$

Suppose $V$ is a finite dimensional vector space and $W_{1} \subset V$ is a subspace such that there exists a unique subspace $W_{2}$ such that $V = W_{1}\backslash directsum\ W_{2}$

Show that $W_{1} = \{ 0\}$ or $W_{1} = V$