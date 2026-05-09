---
course: "MAT137"
title: "MAT137 - Exam Reviews"
tags: [undergrad, exam-review]
---

## MAT137 Midterm

MAT137 Midterm \#1

**Set:** a collection of distinct objects, known as **elements**

Capital Letters denote Sets

Lowercase letters denote elements

Notations:

> the object x is in the set $\forall x \in A$
>
> the object x is not in the set $\forall x \notin A$
>
> the set of all x which satisfy property P $\{ x:P\}$
>
> A is a subset of B, A is contained in B $A \subseteq B$
>
> B contains A $B \supseteq A$
>
> Union of A and B (x ∈ A or x ∈ B) $A \cup B$

Intersection of A and B (x ∈ A and x ∈ B) $A \cap B$

> the empty set $\varnothing$

Natural Numbers do not contain 0

Absolute Value:

\|a\| = a, if a ≥ 0 OR −a, if a \< 0

\|a\| = $\sqrt{}a^{2}\ $

\|a\| = Distance from 0

\|a-c\| = Distance from c

Open intervals do not include endpoints, Closed Intervals do

Boundedness:

Bounded Above:

$\exists\ M \in R\ s.t.\ \forall\ x \in S,\ x \leq M$

S is the set that x is bounded on

Bounded Below:

$\exists\ m \in R\ s.t.\ \forall\ x \in S,\ x \geq m$

S is the set that x is bounded on

Bounded if bounded both Above and Below

Area of a circle sector: $\frac{1}{2}\theta r^{2}$

$|x - c| < \ \delta$ means that x must be within $\delta$ of c

$0 < |x - c| < \ \delta$ means the same thing, just that $x \neq c$

$|x| > c$ just means that x\>c or x\<-c

TRIANGLE INEQUALITY

$|a + b| \leq |a| + |b|$

Alternate form: $||a| - |b|| \leq |a - b|$

Increasing Function:

A function f is increasing on interval I when $\forall x,y \in I,\ x < y = > f(x) < f(y)$

Even functions $f( - x) = f(x)$ symmetric across the y-axis

Odd functions $f( - x) = \  - f(x)$ symmetric about the origin

Polynomials must have powers that are nonnegative integers (so $x^{\frac{1}{2}}$ is not a polynomial function)

Rational Functions have the form $h(x) = \frac{f(x)}{g(x)}$

when the top is nonzero but the bottom is, that indicates a vertical asymptote

a horizontal asymptote is the number that f(x) tends to at very extreme values of x

Induction:

Show that whatever you want to prove works at one value

Then show that if the function works for x, then it also works for x+1

Therefore, a domino effect occurs and all integers \>= x works

> X doesn't need to start at a certain number, and you don't need to show that x+1 works, x+2, x+3... can work too

Limits

Let $a,\ L \in R$

Let f be a function defined, at least, on an interval centered at a, except maybe at a

We say that $\lim_{x \rightarrow a}f(x) = L$

When $\forall\varepsilon > 0,\ \exists\ \delta > 0\ s.t.\ \ 0 < |x - a| < \delta = > |f(x) - L| < \varepsilon$

Limit D.N.E. when $$$\forall L \in R,\ \exists\varepsilon > 0,\ \forall\ \delta > 0\ s.t.\ \ \forall x \in R,\ 0 < |x - a| < \delta\ and\ |f(x) - L|\  < = \varepsilon$

> If a limit approaches infinity it still counts as DNE, infinity is just a special way of saying DNE

Side Limits

Left Hand

Let f be a function defined in an open interval with the upper end being c

We say that $\lim_{x \rightarrow c^{-}}\ f(x) = L\ $

If $\forall\epsilon > 0,\ \exists\delta > 0\ s.t.\ \ c - \delta < x < c = > |f(x) - L| < \epsilon$

Right Hand

Let f be a function defined in an open interval with the lower end being c

We say that $\lim_{x \rightarrow c^{+}}\ f(x) = L\ $

If $\forall\epsilon > 0,\ \exists\delta > 0\ s.t.\ \ c < x < c + \delta = > |f(x) - L| < \epsilon$

$\lim_{x \rightarrow c}\ f(x) = L\ $ iff $\lim_{x \rightarrow c^{-}}\ f(x) = L\ $ and $\lim_{x \rightarrow c^{+}}\ f(x) = L\ $

Limit Laws

f(x) and g(x) must have limits at a

Else, limit laws cannot be proven

Remember that for the quotient rule to work, $\lim_{x \rightarrow a}\ g(x) \neq 0\ $

Continuity

Let f be a function defined on an open interval centered around c.

We say f is continuous at c if $\lim_{x \rightarrow c}\ f(x) = f(c)\ $

Alternately,

$\forall\varepsilon > 0,\ \exists\ \delta > 0\ s.t.\ \ 0 < |x - c| < \delta = > |f(x) - L| < \varepsilon$

Get rid of the 0\< so that x = c, which is what is required to show continuity

If f and g are continuous, then the composition f(g(x)) is also continuous

Side Continuities

Let f be a function defined on an open interval centered around c.

We say f is continuous at c from the left if $\lim_{x \rightarrow c^{-}}\ f(x) = f(c)\ $

We say f is continuous at c from the right if $\lim_{x \rightarrow c^{+}}\ f(x) = f(c)\ $

Squeeze Theorem

Let $a,L \in R\ \ $

Let $f,g\ and\ h$ be functions near a, except possibly at a

IF $f(x) \leq g(x) \leq h(x)$

$\lim_{x \rightarrow a}\ f(x) = L\ $

$\lim_{x \rightarrow a}\ h(x) = L\ $

THEN

$\lim_{x \rightarrow a}\ g(x) = L\ $

***HYPER GOD EMPEROR TRUMP EQUATION***

The Bestest One

$\lim_{x \rightarrow 0}\ \frac{\sin\ x\ }{x} = 1\ $

A continuation of \^ equation

$\lim_{x \rightarrow 0}\ \frac{\sin\ \text{ax}\ }{\text{ax}} = 1\ $

IVT (Intermediate Value Theorem)

If f is continuous on \[a,b\] and $f(a) \leq K \leq f(b)$

Then $\exists\ c \in R,\ a \leq c \leq b\ \ \ s.t.\ \ \ f(c) = K$

EVT (***E X T R E M E*** Value Theorem)

If function f is continuous on the bounded interval \[a,b\]

Then f has both a maximum and a minimum on that interval.

---

## MAT137 Midterm

MAT137 Midterm \#1

**Set:** a collection of distinct objects, known as **elements**

Capital Letters denote Sets

Lowercase letters denote elements

­­

Notations:

> the object x is in the set $\forall x \in A$
>
> the object x is not in the set $\forall x \notin A$
>
> the set of all x which satisfy property P $\{ x:P\}$
>
> A is a subset of B, A is contained in B $A \subseteq B$
>
> B contains A $B \supseteq A$
>
> Union of A and B (x ∈ A or x ∈ B) $A \cup B$

Intersection of A and B (x ∈ A and x ∈ B) $A \cap B$

> the empty set $\varnothing$

Natural Numbers do not contain 0

Absolute Value:

\|a\| = a, if a ≥ 0 OR −a, if a \< 0

\|a\| = $\sqrt{}a^{2}\ $

\|a\| = Distance from 0

\|a-c\| = Distance from c

Open intervals do not include endpoints, Closed Intervals do

Boundedness:

Bounded Above:

$\exists\ M\mathbb{\in R\ }s.t.\ \forall\ x \in S,\ x \leq M$

S is the set that x is bounded on

Bounded Below:

$\exists\ m\mathbb{\in R\ }s.t.\ \forall\ x \in S,\ x \geq m$

S is the set that x is bounded on

Bounded if bounded both Above and Below

Area of a circle sector: $\frac{1}{2}\theta r^{2}$

$\left| x - c \right| < \ \delta$ means that x must be within $\delta$ of c

$0 < \left| x - c \right| < \ \delta$ means the same thing, just that $x \neq c$

$\left| x \right| > c$ just means that x\>c or x\<-c

TRIANGLE INEQUALITY

$\left| a + b \right| \leq \left| a \right| + |b|$

Alternate form: $\left| \left| a \right| - \left| b \right| \right| \leq |a - b|$

Increasing Function:

A function f is increasing on interval I when $\forall x,y \in I,\ x < y = > f\left( x \right) < f(y)$

Even functions $f\left( - x \right) = f(x)$ symmetric across the y-axis

Odd functions $f\left( - x \right) = \  - f(x)$ symmetric about the origin

Polynomials must have powers that are nonnegative integers (so $x^{\frac{1}{2}}$ is not a polynomial function)

Rational Functions have the form $h\left( x \right) = \frac{f\left( x \right)}{g(x)}$

when the top is nonzero but the bottom is, that indicates a vertical asymptote

a horizontal asymptote is the number that f(x) tends to at very extreme values of x

Induction:

Show that whatever you want to prove works at one value

Then show that if the function works for x, then it also works for x+1

Therefore, a domino effect occurs and all integers \>= x works

> X doesn't need to start at a certain number, and you don't need to show that x+1 works, x+2, x+3... can work too

Limits

Let $a,\ L\mathbb{\in R}$

Let f be a function defined, at least, on an interval centered at a, except maybe at a

We say that $\lim_{x \rightarrow a}f\left( x \right) = L$

When $\forall\varepsilon > 0,\ \exists\ \delta > 0\ s.t.\ \ 0 < \left| x - a \right| < \delta = > \left| f\left( x \right) - L \right| < \varepsilon$

$$\forall L\mathbb{\in R,\ \exists}\varepsilon > 0,\ \forall\ \delta > 0\ s.t.\ \ \forall x\mathbb{\in R,\ }0 < \left| x - a \right| < \delta\ \text{and}\ \left| f\left( x \right) - L \right| < \varepsilon$$

> If a limit approaches infinity it still counts as DNE, infinity is just a special way of saying DNE

Side Limits

Left Hand

Let f be a function defined in an open interval with the upper end being c

We say that $\lim_{x \rightarrow c^{-}}{f\left( x \right) = L}$

If $\forall\epsilon > 0,\ \exists\delta > 0\ s.t\text{.\ \ }c - \delta < x < c = > \left| f\left( x \right) - L \right| < \epsilon$

Right Hand

Let f be a function defined in an open interval with the lower end being c

We say that $\lim_{x \rightarrow c^{+}}{f\left( x \right) = L}$

If $\forall\epsilon > 0,\ \exists\delta > 0\ s.t\text{.\ \ }c < x < c + \delta = > \left| f\left( x \right) - L \right| < \epsilon$

$\lim_{x \rightarrow c}{f\left( x \right) = L}$ iff $\lim_{x \rightarrow c^{-}}{f\left( x \right) = L}$ and $\lim_{x \rightarrow c^{+}}{f\left( x \right) = L}$

Limit Laws

f(x) and g(x) must have limits at a

Else, limit laws cannot be proven

Remember that for the quotient rule to work, $\lim_{x \rightarrow a}{g(x) \neq 0}$

Continuity

Let f be a function defined on an open interval centered around c.

We say f is continuous at c if $\lim_{x \rightarrow c}{f\left( x \right) = f(c)}$

Alternately,

$\forall\varepsilon > 0,\ \exists\ \delta > 0\ s.t.\ \ 0 < \left| x - c \right| < \delta = > \left| f\left( x \right) - L \right| < \varepsilon$

Get rid of the 0\< so that x = c, which is what is required to show continuity

If f and g are continuous, then the composition f(g(x)) is also continuous

Side Continuities

Let f be a function defined on an open interval centered around c.

We say f is continuous at c from the left if $\lim_{x \rightarrow c^{-}}{f\left( x \right) = f(c)}$

We say f is continuous at c from the right if $\lim_{x \rightarrow c^{+}}{f\left( x \right) = f(c)}$

Squeeze Theorem

Let $a,L\mathbb{\in R\ \ }$

Let $f,g\ \text{and}\ h$ be functions near a, except possibly at a

IF $f\left( x \right) \leq g\left( x \right) \leq h(x)$

$\lim_{x \rightarrow a}{f\left( x \right) = L}$

$\lim_{x \rightarrow a}{h\left( x \right) = L}$

THEN

$\lim_{x \rightarrow a}{g\left( x \right) = L}$

***HYPER GOD EMPEROR TRUMP EQUATION***

The Bestest One

$$\lim_{x \rightarrow 0}{\frac{\sin x}{x} = 1}$$

A continuation of \^ equation

$$\lim_{x \rightarrow 0}{\frac{\sin\text{ax}}{\text{ax}} = 1}$$

IVT (Intermediate Value Theorem)

If f is continuous on \[a,b\] and $f\left( a \right) \leq K \leq f(b)$

Then $\exists\ c\mathbb{\in R,\ }a \leq c \leq b\text{\ \ \ }s.t\text{.\ \ \ }f\left( c \right) = K$

EVT (***E X T R E M E*** Value Theorem)

If function f is continuous on the bounded interval \[a,b\]

Then f has both a maximum and a minimum on that interval.

---

## Midterm 2

Def of limit existing

Let $a\mathbb{\in R}$

Let $f$ be a function defined at least on an interval centered on $a$

Derivative of $f$ at $a$ is:

$$f^{'}\left( a \right) = \lim_{x \rightarrow a}\frac{f\left( x \right) - f(a)}{x - a}$$

Equivalently,

$$f^{'}\left( a \right) = \lim_{h \rightarrow 0}\frac{f\left( a + h \right) - f(a)}{h}$$

$f$ is differentiable at $a$ when these limits exist

Differentiation rules

1.  $\frac{d}{\text{dx}}\left\lbrack c \right\rbrack = 0$

2.  $\frac{d}{\text{dx}}\left\lbrack x^{c} \right\rbrack = cx^{c - 1}\ $

3.  $\left( f + g \right)^{'} = f^{'} + g^{'}$

4.  $\left( \text{cf} \right)^{'} = cf^{'}$

5.  $\left( f*g \right)^{'} = f^{'}g + g'f$

6.  $\left( \frac{f}{g} \right)^{'} = \frac{f^{'}g - fg'}{g^{2}}\ $

> Where $f$ and $g$ are differentiable and $g^{'} \neq 0$ for 6.

Differentiable implies Continuous

$f$ differentiable at $a$:

$\lim_{x \rightarrow a}\frac{f\left( x \right) - f(a)}{x - a}$ exists

$f$ continuous at $a$:

$\lim_{x \rightarrow a}{f\left( x \right)} = f(a)$

Equivalently,

$\lim_{x \rightarrow a}{\lbrack f\left( x \right) - f\left( a \right)\rbrack} = 0$

Proof:

Assume $\lim_{x \rightarrow a}\frac{f\left( x \right) - f(a)}{x - a}$ exists

WTS $\lim_{x \rightarrow a}{\lbrack f\left( x \right) - f\left( a \right)\rbrack} = 0$

$\lim_{x \rightarrow a}\left\lbrack f\left( x \right) - f\left( a \right) \right\rbrack = \lim_{x \rightarrow a}{\frac{f\left( x \right) - f\left( a \right)}{x - a}*\left( x - a \right)} = \lim_{x \rightarrow a}\frac{f\left( x \right) - f\left( a \right)}{x - a}\ \lim_{x \rightarrow a}\left( x - a \right)$

$= Number*0 = 0$

Proof of product rule

Assume $f^{'}\left( x \right)$ and $g'(x)$ exists

WTS $\left\lbrack f\left( x \right)g\left( x \right) \right\rbrack^{'} = f\left( x \right)^{'}g\left( x \right) + g(x)'f(x)$

$$\left\lbrack f\left( x \right)g\left( x \right) \right\rbrack^{'} = \lim_{x \rightarrow a}\frac{f\left( x \right)g\left( x \right) - f\left( a \right)g(a)}{x - a} = \lim_{x \rightarrow a}\frac{f\left( x \right)g\left( x \right) - f\left( x \right)g\left( a \right) + f\left( x \right)g\left( a \right) - f\left( a \right)g(a)}{x - a}$$

$$= \lim_{x \rightarrow a}\frac{f\left( x \right)\lbrack g\left( x \right) - g\left( a \right)\rbrack}{x - a} + \lim_{x \rightarrow a}{\frac{g\left( a \right)\left\lbrack f\left( x \right) - f\left( a \right) \right\rbrack}{x - a}\ }$$

$$= f\left( a \right)g^{'}\left( a \right) + g\left( a \right)f'(a)$$

Proof of power rule

Base Case:

$f\left( x \right) = x$

$$\lim_{h \rightarrow 0}\frac{f\left( x + h \right) - f(x)}{h} = \lim_{h \rightarrow 0}\frac{x + h - x}{h} = 1$$

Induction step

Assume $\frac{d}{\text{dx}}\left\lbrack x^{c} \right\rbrack = cx^{c - 1}$

WTS $\frac{d}{\text{dx}}\left\lbrack x^{c + 1} \right\rbrack = \left( c + 1 \right)x^{c}$

$\frac{d}{\text{dx}}\left\lbrack x^{c + 1} \right\rbrack = \frac{d}{\text{dx}}\left\lbrack x^{c}*x \right\rbrack = cx^{c - 1}x + x^{c} = \left( c + 1 \right)x^{c}$

Definition of Logarithm

Let $a > 0,\ a \neq 1,\ x > 0,\ y\mathbb{\in R}$, then

$$\log_{a}x = y\  < = > \ \ \ x = a^{y}$$

Definition of One to One

Let $f$ be a function with domain $A$

We say that $f$ is one to one (or injective) when

$\forall x_{1},\ x_{2} \in A,\ \ x_{1} \neq x_{2} \Rightarrow f(x_{1}) \neq f(x_{2})$

Equivalently,

$\forall x_{1},\ x_{2} \in A,\ f\left( x_{1} \right) = f\left( x_{2} \right) \Rightarrow x_{1} = x_{2}$

Local Extreme Value Theorem

Let $f$ be a function with domain $I$

Let $c \in I$

We say that $f$ has a maximum at $c$ when

$$\forall x \in I,\ f\left( x \right) \leq f(c)$$

We say that $f$ has a local maximum at $c$ when

$$\exists\delta > 0\ s.t.\ \left| x - c \right| < \delta \Rightarrow f\left( x \right) \leq f(c)$$

Opposite for minimum

Local extremes at critical points, where $f^{'}\left( x \right) = 0\ or\ D.N.E.$

$$f^{'}\left( c \right) = \lim_{x \rightarrow c}\frac{f\left( x \right) - f(c)}{x - c}$$

Proof that if the limit exists, that its 0

$x \rightarrow c^{+}$ $x \rightarrow c^{-}$

$x - c > 0$ $x - c < 0$

$f\left( x \right) - f\left( c \right) \leq 0$ $f\left( x \right) - f\left( c \right) \leq 0$

$\frac{f\left( x \right) - f(c)}{x - c} \leq 0$ $\frac{f\left( x \right) - f(c)}{x - c} \geq 0$

$\lim_{x \rightarrow c^{+}}\frac{f\left( x \right) - f(c)}{x - c} \leq 0\ or\ D.N.E.$ $\lim_{x \rightarrow c^{-}}\frac{f\left( x \right) - f(c)}{x - c} \geq 0\ or\ D.N.E.$

Therefore the limit = 0 or D.N.E.

Rolle's Theorem

Let $a < b$. Let $f$ be a function defined on $\lbrack a,\ b\rbrack$

IF

1.  $f$ is continuous on $\lbrack a,\ b\rbrack$

2.  $f$ is differentiable on $(a,\ b)$

3.  $f\left( a \right) = f(b)$

> THEN

$$\exists c \in \left( a,\ b \right)\text{\ s.t.\ }f^{'}\left( c \right) = 0$$

Proof:

$f$ is continuous on $\left\lbrack a,\ b \right\rbrack$

By EVT we know $f$ has a minimum and maximum on $\lbrack a,\ b\rbrack$

Case 1:

A max or a min is at some point $c \in \left( a,\ b \right)$

By local EVT, it is a critical point

So $f^{'}\left( c \right) = 0\ or\ D.N.E.$

Since $f(x)$ is differentiable at $c$, $f^{'}\left( c \right) = 0$

Case 2:

Min and Max at the endpoints

$f\left( a \right) = f(b)$ so it is constant

$\forall x \in \left( a,\ b \right),\ f^{'}\left( x \right) = 0$

Finding the number of zeroes a function has

Use IVT to prove it has at least n zeroes

> Find numbers that cross from positive to negative, so we can use IVT to show that it has at least n many zeroes

Use Rolle's theorem to show it has at most n zeroes

Assume continuous and differentiable everywhere

Assume $f\left( x_{1} \right) = f\left( x_{2} \right) = 0$

Use rolle's theorem for $f \in \lbrack x_{1},\ x_{2}\rbrack$

$$\exists x_{1} < a < x_{2}\text{\ \ s.t.\ \ }f^{'}\left( a \right) = 0$$

Meaning that within 2 zeroes of $f$ there is at least 1 zero of $f'$

$$\#\ of\ zeroes\ of\ f \leq \#\ of\ zeroes\ of\ f^{'} + 1$$

Mean Value theorem

Let $a < b$. Let $f$ be a function defined on $\lbrack a,\ b\rbrack$

IF

1.  $f$ is continuous on $\lbrack a,\ b\rbrack$

2.  $f$ is differentiable on $(a,\ b)$

> THEN
>
> $\exists c \in \left( a,\ b \right)\text{\ \ s.t.\ \ }f^{'}\left( c \right) = \frac{f\left( b \right) - f(a)}{b - a}$
>
> Proof:

$$h\left( x \right) = f\left( x \right) - f\left( a \right) - m(x - a)$$

$$h\left( a \right) = h\left( b \right) = 0$$

$$m = \frac{f\left( b \right) - f(a)}{b - a}$$

Want to apply Rolle's on $h\left( x \right) \in \lbrack a,\ b\rbrack$

Verify Rolle's can be used:

1.  Since $f$ is continuous on $\lbrack a,b\rbrack$ so is $h$

2.  Since $f$ is differentiable on $\left( a,b \right)$ so is $h$

3.  $h\left( a \right) = 0 = h\left( b \right)$

> So by Rolle's theorem $\exists c \in \left( a,\ b \right)\text{\ s.t.\ \ }h^{'}\left( c \right) = 0$
>
> We know that $h^{'}\left( x \right) = f^{'}\left( x \right) - m$

$$0 = f^{'}\left( c \right) - m$$

$f^{'}\left( c \right) = m = \frac{f\left( b \right) - f(a)}{b - a}$

---

## Midterm 4

Type 1 Integrals

$$\int_{a}^{\infty}{f\left( x \right)\text{dx}} = \lim_{b \rightarrow \infty}{\int_{a}^{b}{f\left( x \right)\text{dx}}}$$

Convergent if the limit exists

Divergent if it is not well defined

Important rules

$$\int_{1}^{\infty}{\frac{1}{x^{p}}\text{dx}}$$

$$Convergent\ if\ p > 1$$

$$Divergent\ if\ p \leq 1$$

Type 2 Integrals

$$\int_{a}^{b}{f\left( x \right)\text{dx}} = \lim_{c \rightarrow a^{+}}{\int_{c}^{b}{f\left( x \right)\text{dx}}},\ where\ f\left( x \right)\ is\ defined\ on\ (a,b\rbrack$$

$$\int_{0}^{1}{\ln x\text{dx}} = \lim_{c \rightarrow 0^{+}}{\int_{c}^{1}{\ln x\text{dx}}}$$

Doubly Fucked Integrals

$$\int_{- \infty}^{\infty}{f\left( x \right)\text{dx}} = \int_{- \infty}^{0}{f\left( x \right)\text{dx}} + \int_{0}^{\infty}{f\left( x \right)\text{dx}}\ $$

Both must independently be convergent for the big one to exist

Basic Comparison Test

Let $f,g\ $be continuous on $\left\lbrack a,\infty \right)$

Assume $\forall x \geq a,\ 0 \leq f\left( x \right) \leq g(x)$

$$g\left( x \right)\ converges \Rightarrow f\left( x \right)\text{\ converges}$$

$$f\left( x \right)\ diverges \Rightarrow g\left( x \right)\text{\ diverges}$$

Limit Comparison Test

Let $f,g\ $be continuous on $\left\lbrack a,\infty \right)$

IF

$$L = \lim_{x \rightarrow \infty}\frac{f(x)}{g(x)}$$

Exists and $L > 0$

THEN

$$\int_{a}^{\infty}{f\left( x \right)\text{dx}}\text{\ \ \ and\ \ \ \ }\int_{a}^{\infty}{g\left( x \right)\text{dx}}$$

Are both convergent or both divergent

Proof

Since $f,g$ are positive, each must either converge diverge to $\infty$

Take $\epsilon = \frac{L}{2} > 0$ in the definition of $\lim_{x \rightarrow \infty}\frac{f(x)}{g(x)} = L$:

$$\exists M\mathbb{\in R,\ \ \ }s.t.\ \ \ x \geq M \Rightarrow \left| \frac{f\left( x \right)}{g\left( x \right)} - L \right| \leq \frac{L}{2}$$

So $\forall x \geq M,$

$$\frac{L}{2} \leq \frac{f\left( x \right)}{g\left( x \right)} \leq \frac{3L}{2}$$

Notice that

$$\int_{a}^{\infty}{f\left( x \right)\text{dx}} = \int_{a}^{M}{f\left( x \right)\text{dx}} + \int_{M}^{\infty}{f\left( x \right)\text{dx}}$$

$\int_{a}^{\infty}{f\left( x \right)\text{dx}}$ converges iff $\int_{M}^{\infty}{f\left( x \right)\text{dx}}$ converges

Case 1:

Assume $\int_{M}^{\infty}{g\left( x \right)\text{dx}}$ is convergent

For all $x > M$,

$$0 < f\left( x \right) \leq \frac{3L}{2}g(x)$$

By BCT $\int_{M}^{\infty}{f\left( x \right)\text{dx}}$ is also convergent

Case 2:

Assume $\int_{M}^{\infty}{f\left( x \right)\text{dx}}$ is convergent

For all $x > M$,

$$0 < \frac{L}{2}g\left( x \right) \leq f(x)$$

By BCT $\int_{M}^{\infty}{g\left( x \right)\text{dx}}$ is also convergent

Infinite Sums

To find $\sum_{n = 1}^{\infty}a_{n}$

Construct a sequence of partial sums $\left\{ S_{k} \right\}_{k = 1}^{\infty}$

$S_{1} = a_{1}$

$S_{2} = a_{1} + a_{2}$

$S_{k} = \sum_{n = 1}^{k}a_{n}\ $

Then the limit is

$\sum_{n = 1}^{\infty}a_{n} = \lim_{k \rightarrow \infty}S_{k}$

Rule:

$$\sum_{n = 0}^{\infty}x^{n}$$

$$\text{Converges\ if\ }\left| x \right| < 1$$

$$\text{Diverges\ if\ }\left| x \right| \geq 1$$

IF the series $\sum_{n = 0}^{\infty}{a_{n} = 0}$ is convergent

THEN $\lim_{n \rightarrow \infty}a_{n} = 0$

IF $\lim_{n \rightarrow \infty}a_{n} \neq 0$

THEN the series $\sum_{n = 0}^{\infty}{a_{n} = 0}$ is divergent

Integral Test

Let $a\mathbb{\in R}$

Let $f$ be a $continuous,\ positive,\ decreasing$ function on $\lbrack a,\infty)$

Then

$$\int_{a}^{\infty}{f\left( x \right)\text{dx}}\ \ is\ convergent \Leftrightarrow \sum_{n}^{\infty}{f(n)}\text{\ \ is\ convergent}$$

Alternating Series Test

Consider a series of the form $\sum_{n = 0}^{\infty}{\left( - 1 \right)^{n}\ b_{n}}$

IF

1.  $\forall n\mathbb{\in N,\ }b_{n} > 0$

2.  The sequence $\left\{ b_{n} \right\}_{n}^{\infty}$ is decreasing

3.  $\lim_{n \rightarrow \infty}b_{n} = 0$

> THEN
>
> The series is convergent

Estimating values of Alternating series

Consider a series of the form $\sum_{n = 0}^{\infty}{\left( - 1 \right)^{n}\ b_{n}}$

IF

1.  $\forall n\mathbb{\in N,\ }b_{n} > 0$

2.  The sequence $\left\{ b_{n} \right\}_{n}^{\infty}$ is decreasing

3.  $\lim_{n \rightarrow \infty}b_{n} = 0$

> THEN
>
> $\left| S - S_{k} \right| < b_{k + 1}$

Absolute Convergence Test

IF a series is ABSOLUTELY convergent

THEN it is conditionally convergent

---

## Final

f is increasing on I

$$\forall x_{1},\ x_{2} \in I,\ \ \ x_{1} < x_{2} \Rightarrow f\left( x_{1} \right) < f(x_{2})$$

f is non-decreasing on I

$$\forall x_{1},\ x_{2} \in I,\ \ \ x_{1} < x_{2} \Rightarrow f\left( x_{1} \right) \leq f(x_{2})$$

Rolle's Theorem

Let $a < b$. Let $f$ be a function defined on $\lbrack a,\ b\rbrack$

IF

1.  $f$ is continuous on $\lbrack a,\ b\rbrack$

2.  $f$ is differentiable on $(a,\ b)$

3.  $f\left( a \right) = f(b)$

> THEN

$$\exists c \in \left( a,\ b \right)\text{\ s.t.\ }f^{'}\left( c \right) = 0$$

Mean Value Theorem

Given a function $f$ defined and continuous on the interval $\lbrack a,\ b\rbrack$, also, differentiable on $(a,b)$

Then

$$\exists c \in \left( a,b \right)\text{\ s.t.\ \ }f^{'}\left( c \right) = \frac{f\left( b \right) - f(a)}{b - a}$$

MVT - Corollary 2

If $f$ is continuous on $\lbrack a,b\rbrack$, differentiable on $(a,\ b)$ and $\forall x \in \left( a,\ b \right),\ f^{'}\left( x \right) > 0$

Then $f$ is increasing on $\lbrack a,\ b\rbrack$

$$\lim_{x \rightarrow a}{f(x)} = \infty$$

$$\forall M \in \mathbb{R,\ \exists}\delta > 0,\ 0 < \left| x - a \right| < \delta \Rightarrow f\left( x \right) > M$$

$$\lim_{x \rightarrow a}{f\left( x \right)\text{\ \ }}\text{D.N.E.}$$

$$\exists\epsilon > 0,\ \forall\delta > 0,\ \exists x\mathbb{\in R,\ \ \ }0 < \left| x - a \right| < \delta\ and\ \left| f\left( x \right) - L \right| \geq \epsilon$$

$$\lim_{x \rightarrow \infty}{f(x)} = L$$

$$\forall\epsilon > 0,\ \exists M\mathbb{\in R\ \ \ }s.t.\ \ \ x > M \Rightarrow |f\left( x \right) - L| < \epsilon$$

Even functions $f\left( - x \right) = f(x)$ symmetric across the y-axis

Odd functions $f\left( - x \right) = \  - f(x)$ symmetric about the origin

Epsilon Delta

$$\lim_{x \rightarrow a}f\left( x \right) = L \Leftrightarrow$$

$$\forall\varepsilon > 0,\ \exists\ \delta > 0\ s.t.\ \ 0 < \left| x - a \right| < \delta = > \left| f\left( x \right) - L \right| < \varepsilon$$

Left Hand

Let f be a function defined in an open interval with the upper end being c

$$\lim_{x \rightarrow c^{-}}{f\left( x \right) = L} \Leftrightarrow$$

$$\forall\epsilon > 0,\ \exists\delta > 0\ s.t\text{.\ \ }c - \delta < x < c = > \left| f\left( x \right) - L \right| < \epsilon$$

We say f is continuous at c if $\lim_{x \rightarrow c}{f\left( x \right) = f(c)}$

We say f is continuous at c from the left if $\lim_{x \rightarrow c^{-}}{f\left( x \right) = f(c)}$

$$\lim_{x \rightarrow 0}{\frac{\sin x}{x} = 1}$$

Squeeze Theorem

IF $f\left( x \right) \leq g\left( x \right) \leq h(x)$

$$\lim_{x \rightarrow a}{f\left( x \right) = L}$$

$$\lim_{x \rightarrow a}{h\left( x \right) = L}$$

THEN

$$\lim_{x \rightarrow a}{g\left( x \right) = L}$$

IVT (Intermediate Value Theorem)

For all $K\mathbb{\in R}$

If f is continuous on $\lbrack a,b\rbrack$ and $f\left( a \right) \leq K \leq f(b)$

Then $\exists\ c\mathbb{\in R,\ }a \leq c \leq b\text{\ \ \ }s.t\text{.\ \ \ }f\left( c \right) = K$

EVT (Extreme Value Theorem)

If function f is continuous on the bounded interval $\lbrack a,b\rbrack$

Then f has both a maximum and a minimum on that interval.

Definition of Limit

Let $a\mathbb{\in R}$

Let $f$ be a function defined at least on an interval centered on $a$

Derivative of $f$ at $a$ is:

$$f^{'}\left( a \right) = \lim_{x \rightarrow a}\frac{f\left( x \right) - f(a)}{x - a}$$

Equivalently,

$$f^{'}\left( a \right) = \lim_{h \rightarrow 0}\frac{f\left( a + h \right) - f(a)}{h}$$

$f$ is differentiable at $a$ when these limits exist

We say that $f$ has a maximum at $c$ when

$$\forall x \in I,\ f\left( x \right) \leq f(c)$$

We say that $f$ has a local maximum at $c$ when

$$\exists\delta > 0\ s.t.\ \left| x - c \right| < \delta \Rightarrow f\left( x \right) \leq f(c)$$

Finding the number of zeroes a function has

Use IVT to prove it has at least n zeroes

> Find numbers that cross from positive to negative, so we can use IVT to show that it has at least n many zeroes

Use Rolle's theorem to show it has at most n zeroes

Assume continuous and differentiable everywhere

Assume $f\left( x_{1} \right) = f\left( x_{2} \right) = 0$

Use rolle's theorem for $f \in \lbrack x_{1},\ x_{2}\rbrack$

$$\exists x_{1} < a < x_{2}\text{\ \ s.t.\ \ }f^{'}\left( a \right) = 0$$

Meaning that within 2 zeroes of $f$ there is at least 1 zero of $f'$

$$\#\ of\ zeroes\ of\ f \leq \#\ of\ zeroes\ of\ f^{'} + 1$$

Concavity (Without second derivatives)

We say $f$ is concave up on $I$ iff $f'$ is increasing on $I$

We say $f$ is concave down on $I$ iff $f'$ is decreasing on $I$

Points of inflection

Given $f$ is continuous on $c$ and differentiable on $c$, except possibly at $c$

$f$ has an inflection point at $c$ iff

$\exists\delta > 0,\ f^{'}\text{is\ inc\ on\ }\left( c - \delta,\ c \right)\text{and\ }f^{'}is\ dec\ on\ (c,\ c + \delta)$

Or

$\exists\delta > 0,\ f^{'}\text{is\ dec\ on\ }\left( c - \delta,\ c \right)\text{and\ }f^{'}is\ inc\ on\ (c,\ c + \delta)$

When $f$ is twice differentiable on an interval $I$

If $f^{''}\left( x \right) > 0\ \forall x \in I$, then $f^{'}inc\ on\ I,\ $and therefore $f$ is concave up on $I$

If $f^{''}\left( x \right) < 0\ \forall x \in I$, then $f^{'}dec\ on\ I,\ $and therefore $f$ is concave down on $I$

If $f^{''}\left( c \right) = 0$ or $f$ is not twice differentiable at $c$

$$U_{P}\left( f \right) = \sum_{i = 1}^{n}{M_{i}\Delta x_{i}}$$

$$M_{i} = \sup_{x \in \left\lbrack x_{i - 1},\ x_{i} \right\rbrack}{f(x)}$$

$$\Delta x_{i} = x_{i} - x_{i - 1}$$

$(f) = \sup_{p}{L_{p}(f)}\ $is the lower integral

$\overline{I_{a}^{b}}(f) = \inf_{p}{U_{p}(f)}\ $is the upper integral

$$\forall P\ and\ Q$$

$$P \cup Q$$

$$L_{p}\left( f \right) \leq L_{P \cup Q}\left( f \right) \leq U_{P \cup Q}\left( f \right) \leq U_{p}(f)$$

This is true since $P \subseteq P \cup Q$

$a = sup(A)$ iff

$a$ is an upper bound of A

$$\forall\epsilon > 0,\exists x \in A\ \ s.t.\ \ a - \epsilon \leq x \leq a$$

$\forall\epsilon > 0,\ \exists P$ partition of $\left\lbrack a,b \right\rbrack,\ \ \ s.t.\ \ \ {\overline{I}}_{a}^{b}\left( f \right) \leq U_{P}\left( f \right) < {\overline{I}}_{a}^{b}\left( f \right) + \epsilon$

> If $\nexists x \in A\ s.t.\ \ x \in \left\lbrack a - \epsilon,a \right\rbrack \Rightarrow \forall x \in A,\ x < a - \epsilon$, meaning that $a$ is not the least upper bound

$$\sin^{2}{(x)} + \cos^{2}{(x)} = 1$$

$$\sin^{2}\left( x \right) = \frac{1 - cos(2x)}{2}$$

$$\cos^{2}{(x)} = \frac{1 + cos(2x)}{2}$$

MCT: Monotonic Convergence Theorem

(Corollary) A sequence $\{ a_{n}\}$ which is bounded above and eventually non decreasing converges

$$\int_{1}^{\infty}{x^{P}\text{dx}}$$

Converges if $P < - 1$

Diverges if $P \geq - 1$

$$\int_{0}^{1}{x^{P}\text{dx}}\ $$

Diverges if $P < - 1$

Converges if $P \geq - 1$

Limit Comparison Test

Let $a\mathbb{\in R}$

Let $f$ and $g$ be continuous, positive (or negative) functions on $\lbrack a,\infty)$

Assume $\lim_{x \rightarrow \infty}\frac{f(x)}{g(x)}\ $exists and equals a positive constant

Then, $\int_{a}^{\infty}{f\left( x \right)\text{dx}}$ converges iff $\int_{a}^{\infty}{g\left( x \right)\text{dx}}\ $also converges

$$\text{If\ }\sum_{n = 1}^{\infty}a_{n}\text{\ and\ }\sum_{n = 1}^{\infty}b_{n}\text{\ converges}$$

$$\text{Then\ }\sum_{n = 1}^{\infty}{a_{n} \pm b_{n}}\text{\ converges}$$

$$\text{If\ }\sum_{n = 1}^{\infty}a_{n}\text{\ converges\ and\ }\sum_{n = 1}^{\infty}b_{n}\text{\ diverges}$$

$$\text{Then\ }\sum_{n = 1}^{\infty}{a_{n} \pm b_{n}}\text{\ diverges}$$

$$\text{If\ }\sum_{n = 1}^{\infty}a_{n}\text{\ and\ }\sum_{n = 1}^{\infty}b_{n}\text{\ diverges}$$

$$\text{Then\ }\sum_{n = 1}^{\infty}{a_{n} \pm b_{n}}\text{\ We\ dont\ know}$$

Taylor Polynomials

$$P\left( x \right) = \sum_{k = 0}^{\infty}{\frac{f^{\left( k \right)}\left( 0 \right)}{k!}x^{k}}$$

Analyticity

A function $f$ is analytic at $a$ iff

$S_{a}(x)$, the Taylor expansion of $f$ around $a$ converges to $f(x)$ in a neighborhood of $a$

A function $f$ is analytic on some set $D$ if its analytic $\forall a \in D$

Sequence

$$\left\{ a_{n} \right\}_{n = 0}^{\infty} \rightarrow L$$

$$\forall\epsilon > 0,\ \exists n_{0}\mathbb{\in N\ }s.t.\ \forall n\mathbb{\in N,\ }n \geq n_{0} \Rightarrow L - \epsilon < a_{n} < L + \epsilon$$

$$\forall\epsilon > 0,\ \exists n_{0}\mathbb{\in N\ }s.t.\ \forall n\mathbb{\in N,\ }n \geq n_{0} \Rightarrow |L - a_{n}| < \epsilon$$

Convergent if a sequence has a limit

Divergent if not

We say Cauchy sequence:

$$\forall\epsilon > 0,\ \exists N\ s.t.\ \forall n.m \geq N,\ \left| a_{n} - a_{m} \right| < \epsilon$$

$$\left\{ a_{n} \right\}_{n = 0}^{\infty}\text{\ where\ }a_{n} = f(n)$$

$$\lim_{x \rightarrow \infty}{f(x)} = L\ \  \Rightarrow \ \ \lim_{n \rightarrow \infty}a_{n} = L$$

Sequence $\left\{ a_{n} \right\}_{n = 0}^{\infty}$ is:

Increasing when $\forall n\mathbb{\in N,\ }a_{n} < a_{n + 1}$

Decreasing when $\forall n\mathbb{\in N,\ }a_{n} > a_{n + 1}$

Non-increasing when $\forall n\mathbb{\in N,\ }a_{n} \geq a_{n + 1}$

Non-decreasing when $\forall n\mathbb{\in N,\ }a_{n} \leq a_{n + 1}$

MONOTONIC if it is any of the above

Monotonic Convergence Theorem for sequences

Convergent IMPLIES Bounded

Monotonic and Bounded IMPLIES Convergent

Eventually increasing and bounded above IMPLIES Convergent

Eventually increasing and not bounded above IMPLIES Divergent to $\infty$

Alternating Series Test

Consider a series of the form $\sum_{n = 0}^{\infty}{\left( - 1 \right)^{n}\ b_{n}}$

IF

1.  $\forall n\mathbb{\in N,\ }b_{n} > 0$

2.  The sequence $\left\{ b_{n} \right\}_{n}^{\infty}$ is decreasing

3.  $\lim_{n \rightarrow \infty}b_{n} = 0$

> THEN
>
> The series is convergent

Estimating values of Alternating series

Consider a series of the form $\sum_{n = 0}^{\infty}{\left( - 1 \right)^{n}\ b_{n}}$

IF

1.  $\forall n\mathbb{\in N,\ }b_{n} > 0$

2.  The sequence $\left\{ b_{n} \right\}_{n}^{\infty}$ is decreasing

3.  $\lim_{n \rightarrow \infty}b_{n} = 0$

> THEN
>
> $\left| S - S_{k} \right| < b_{k + 1}$

Absolute Convergence Test

IF a series is ABSOLUTELY convergent

THEN it is conditionally convergent

Proofs

Given function $f$ differentiable on $\mathbb{R}$.

Suppose $\forall x\mathbb{\in R,\ }f^{'}\left( x \right) > 0$

Prove $f$ is injective

Proof by contradiction:

$\forall x\mathbb{\in R,\ }f^{'}\left( x \right) > 0$ AND $f$ is not injective

If $f$ is not injective that means $\exists a,\ b \in \mathbb{\text{R\ }}\text{s.t.\ f}\left( a \right) = f\left( b \right)\ and\ a \neq b$

We know $f$ is continuous and differentiable for $\mathbb{R}$

So we can apply Rolle's theorem

$$\exists c \in \left( a,\ b \right)\text{\ \ s.t.\ }f^{'}\left( c \right) = 0$$

Since this is true then that means $\exists x\mathbb{\in R,\ }f^{'}\left( x \right) \ngtr \ 0$

So

$\forall x\mathbb{\in R,\ }f^{'}\left( x \right) > 0$ AND $f$ is not injective

Is false and our original statement is true

Q.E.D.

Definition Corollary 2

If $f$ is continuous on $\lbrack a,b\rbrack$, differentiable on $(a,\ b)$ and $\forall x \in \left( a,\ b \right),\ f^{'}\left( x \right) > 0$

Then $f$ is increasing on $\lbrack a,\ b\rbrack$

Proof:

Assume the If statement

WTS $\forall x,\ y \in \left\lbrack a,\ b \right\rbrack,\ \ \ x < y \Rightarrow f\left( x \right) < f(y)$

Let $x,\ y \in (a,\ b)$

Assume x\<y

Since f is continuous on $\lbrack a,\ b\rbrack$ and differentiable on $(a,\ b)$

That means f is defined and continuous on $\lbrack x,\ y\rbrack$ and differentiable on $(x,\ y)$

By MVT:

$$\exists c \in \left( x,\ y \right)\text{\ \ s.t.\ \ \ }f^{'}\left( c \right) = \frac{f\left( y \right) - f(x)}{y - x}$$

Since $c \in (x,\ y)$ and $\left( x,\ y \right) \subseteq (a,\ b)$, therefore

$$f^{'}\left( c \right) = \frac{f\left( y \right) - f(x)}{y - x} > 0$$

This implies that $y > x \Rightarrow f\left( y \right) > f(x)$

Q.E.D.

Differentiable implies Continuous

$f$ differentiable at $a$:

$\lim_{x \rightarrow a}\frac{f\left( x \right) - f(a)}{x - a}$ exists

$f$ continuous at $a$:

$\lim_{x \rightarrow a}{f\left( x \right)} = f(a)$

Equivalently,

$\lim_{x \rightarrow a}{\lbrack f\left( x \right) - f\left( a \right)\rbrack} = 0$

Proof:

Assume $\lim_{x \rightarrow a}\frac{f\left( x \right) - f(a)}{x - a}$ exists

WTS $\lim_{x \rightarrow a}{\lbrack f\left( x \right) - f\left( a \right)\rbrack} = 0$

$\lim_{x \rightarrow a}\left\lbrack f\left( x \right) - f\left( a \right) \right\rbrack = \lim_{x \rightarrow a}{\frac{f\left( x \right) - f\left( a \right)}{x - a}*\left( x - a \right)} = \lim_{x \rightarrow a}\frac{f\left( x \right) - f\left( a \right)}{x - a}\ \lim_{x \rightarrow a}\left( x - a \right)$

$= Number*0 = 0$

Proof of Rolle's Theorem

$f$ is continuous on $\left\lbrack a,\ b \right\rbrack$

By EVT we know $f$ has a minimum and maximum on $\lbrack a,\ b\rbrack$

Case 1:

A max or a min is at some point $c \in \left( a,\ b \right)$

By local EVT, it is a critical point

So $f^{'}\left( c \right) = 0\ or\ D.N.E.$

Since $f(x)$ is differentiable at $c$, $f^{'}\left( c \right) = 0$

Case 2:

Min and Max at the endpoints

$f\left( a \right) = f(b)$ so it is constant

$\forall x \in \left( a,\ b \right),\ f^{'}\left( x \right) = 0$

> Proof of MVT

$$h\left( x \right) = f\left( x \right) - f\left( a \right) - m(x - a)$$

$$h\left( a \right) = h\left( b \right) = 0$$

$$m = \frac{f\left( b \right) - f(a)}{b - a}$$

Want to apply Rolle's on $h\left( x \right) \in \lbrack a,\ b\rbrack$

Verify Rolle's can be used:

1.  Since $f$ is continuous on $\lbrack a,b\rbrack$ so is $h$

2.  Since $f$ is differentiable on $\left( a,b \right)$ so is $h$

3.  $h\left( a \right) = 0 = h\left( b \right)$

> So by Rolle's theorem $\exists c \in \left( a,\ b \right)\text{\ s.t.\ \ }h^{'}\left( c \right) = 0$
>
> We know that $h^{'}\left( x \right) = f^{'}\left( x \right) - m$

$$0 = f^{'}\left( c \right) - m$$

$f^{'}\left( c \right) = m = \frac{f\left( b \right) - f(a)}{b - a}$

Prove if sequence $a_{n}$ converges it must be a Cauchy sequence

WTS

$$\forall\epsilon > 0,\ \exists N\ s.t.\ \forall n,m \geq N,\ \left| a_{n} - a_{m} \right| < \epsilon$$

We know

$$\lim_{n \rightarrow \infty}a_{n} = a$$

$$\forall\epsilon > 0,\ \exists M\ s.t.\ \forall n \geq M,\ \left| a_{n} - a \right| < \epsilon$$

$$\left| a_{n} - a_{m} \right| = \left| a_{n} - a + a - a_{m} \right| \leq \left| a - a_{n} \right| + \left| a - a_{m} \right|$$

Given $\epsilon > 0$

Since $\forall\epsilon > 0,\ \exists M\ s.t.\ \forall n \geq M,\ \left| a_{n} - a \right| < \frac{\epsilon}{2}\ $

Choose $N = M$

$$\forall n,m \geq N = M$$

$$\left| a_{n} - a_{m} \right| \leq \left| a - a_{n} \right| + \left| a - a_{m} \right|$$

$$\left| a_{n} - a_{m} \right| \leq \frac{\epsilon}{2} + \frac{\epsilon}{2}$$

$$\left| a_{n} - a_{m} \right| \leq \epsilon$$

Proof for LCT

Since $f,g$ are positive, each must either converge diverge to $\infty$

Take $\epsilon = \frac{L}{2} > 0$ in the definition of $\lim_{x \rightarrow \infty}\frac{f(x)}{g(x)} = L$:

$$\exists M\mathbb{\in R,\ \ \ }s.t.\ \ \ x \geq M \Rightarrow \left| \frac{f\left( x \right)}{g\left( x \right)} - L \right| \leq \frac{L}{2}$$

So $\forall x \geq M,$

$$\frac{L}{2} \leq \frac{f\left( x \right)}{g\left( x \right)} \leq \frac{3L}{2}$$

Notice that

$$\int_{a}^{\infty}{f\left( x \right)\text{dx}} = \int_{a}^{M}{f\left( x \right)\text{dx}} + \int_{M}^{\infty}{f\left( x \right)\text{dx}}$$

$\int_{a}^{\infty}{f\left( x \right)\text{dx}}$ converges iff $\int_{M}^{\infty}{f\left( x \right)\text{dx}}$ converges

Case 1:

Assume $\int_{M}^{\infty}{g\left( x \right)\text{dx}}$ is convergent

For all $x > M$,

$$0 < f\left( x \right) \leq \frac{3L}{2}g(x)$$

By BCT $\int_{M}^{\infty}{f\left( x \right)\text{dx}}$ is also convergent

Case 2:

Assume $\int_{M}^{\infty}{f\left( x \right)\text{dx}}$ is convergent

For all $x > M$,

$$0 < \frac{L}{2}g\left( x \right) \leq f(x)$$

By BCT $\int_{M}^{\infty}{g\left( x \right)\text{dx}}$ is also convergent