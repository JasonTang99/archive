---
course: "MAT137"
title: "MAT137 - Notes"
tags: [undergrad, notes]
---

## Mat 137 notes

Q1: Minimum number of rooks needed to attack every square on a 8 by 8 chess board

Answer: 8

Proof:

1.  Assume 7 rooks

2.  At least one row must not have a rook

3.  To attack any square in that row, there must be a rook in that column

4.  There are 8 columns, so for all squares are attacked there must be more than or equal to 8 rooks

5.  8 works because:

6.  drawing

```{=html}
<!-- -->
```
1.  Number squares of the chess board (p,q)

2.  P = 1,\...8 Q = 1,\...8

3.  If there are less than 8 rooks

4.  There is at least one row p w/o a rook on it

5.  There is at least one row q w/o a rook on it

6.  The (p,q) is not attacked

Q2: Simple formula for sqrt(x\^2)

Answer: \|x\| not x

Prove:

1.  Let x e R , x\>=0

2.  Definition of sqrt \-\-- for x \>= 0, sqrt(x\^2) = x

3.  OR

4.  Let x e R , x\<0

5.  Sqrt(x\^2) = Sqrt(\[-x\]\^2) = -x = \|x\|

Since Since Since

x\^2 = (-x)\^2 sqrt(x\^2) = x -x (x is -) is positive

Lecture 2

---

## Lec Jan 4

$$\sum\frac{N}{k = 1}1 = N$$

$$\sum\frac{N}{k = 1}a = aN$$

$$\sum\frac{N}{k = 1}k = \frac{N(N + 1)}{2}$$

$$1 + 2 + 3 + \ldots + N$$

$$2S = (1 + 2 + 3 + \ldots + N) + (N + \left( N - 1 \right) + \left( N - 2 \right)\ldots\  + 1)$$

$$\sum\frac{N}{k = 1}\lbrack\left( k + 1 \right)^{3} - k^{3}\rbrack$$

$$8 - 1 = 7$$

$$27 - 8 = 19$$

$$64 - 27 = 37$$

$$\sum\frac{N}{k = 1}\left\lbrack \left( k + 1 \right)^{3} - k^{3} \right\rbrack = {(N + 1)}^{3} - 1$$

$$\sum\frac{N}{k = 1}\lbrack\left( k + 1 \right)^{3} - k^{3}\rbrack$$

$$\sum\frac{N}{k = 1}\lbrack(k + 1)(k^{2} + 2k + 1) - k^{3}\rbrack$$

$$\sum\frac{N}{k = 1}\lbrack\left( k^{3} + 2k^{2} + k \right) + (k^{2} + 2k + 1) - k^{3}\rbrack$$

$$\sum\frac{N}{k = 1}\left\lbrack 3k^{2} + 3k + 1 \right\rbrack$$

$$\sum\frac{N}{k = 1}\left\lbrack 3k^{2} + 3k + 1 \right\rbrack = {(N + 1)}^{3} - 1$$

$$3\sum\frac{N}{k = 1}k^{2} + 3\sum\frac{N}{k = 1}k + \sum\frac{N}{k = 1}1 = \left( N + 1 \right)^{3} - 1$$

$$3\sum\frac{N}{k = 1}k^{2} + \frac{3N(N + 1)}{2} + N = \left( N + 1 \right)^{3} - 1$$

$$3\sum\frac{N}{k = 1}k^{2} = \left( N + 1 \right)^{3} - 1 - \frac{3N\left( N + 1 \right)}{2} - N$$

$$3\sum\frac{N}{k = 1}k^{2} = N^{3} + 3N^{2} + 3N + 1 - 1 - \frac{3N^{2}}{2} - \frac{3N}{2} - N$$

$$3\sum\frac{N}{k = 1}k^{2} = N^{3} + \frac{3N^{2}}{2} + \frac{N}{2}$$

$$\sum\frac{N}{k = 1}k^{2} = \frac{{2N}^{3} + 3N^{2} + N}{6}$$

$$\sum\frac{N}{k = 1}k^{2} = \frac{N(N + 1)(2N + 1)}{6}$$

$$\sum\frac{1000}{j = 100}\ (200\left( j + 1 \right)^{2} + 3)$$

$$\sum\frac{1000}{j = 100}\ (200\left( j + 1 \right)^{2} + 3)$$

$$\sum\frac{1001}{j = 101}\ (200j^{2} + 3)$$

$$\sum\frac{1001}{j = 101}\ 200j^{2} + \sum\frac{1001}{j = 101}\ 3$$

$$200\sum\frac{1001}{j = 101}\ j^{2} + 3(1001 - 101 + 1)$$

$$200\left( \sum\frac{1001}{j = 1}\ j^{2} - \sum\frac{100}{j = 1}\ j^{2} \right) + 3(901)$$

$$200\left( \frac{1001\left( 1001 + 1 \right)\left( 2002 + 1 \right)}{6} - \frac{100\left( 100 + 1 \right)\left( 200 + 1 \right)}{6} \right) + 3(901)$$

$$200\left( \frac{1001\left( 1002 \right)\left( 2003 \right) - 100(101)(201)}{6} \right) + 3(901)$$

---

## Lec Jan 10

MOST HARDEST CONCEPT

Definition of the integral

Let $A\mathbb{\subseteq R}$

For any function $f$ defined on $A$, $\inf_{x \in A}{f(x)}\ $exists if and only if:

$f$ is bounded below

$A$ is not $\varnothing$

For any continuous $f$ defined on $A$, $\inf_{x \in A}{f(x)}$ exists only if $A$ is a closed interval

$$\forall c\mathbb{\in R,\ \ \ }\sup_{x \in A}{\text{cf}\left( x \right)} = {c*\sup_{x \in A}}{f(x)}$$

Only true when $c \geq 0$

Video review:

Partition of $\lbrack a,b\rbrack$

$\{ x_{0},\ x_{1},\ x_{2}\ldots x_{N}\}$

This is known as a partition when:

$x_{0} < x_{1} < x_{2}\ldots < x_{N}$

$x_{0} = a$

$x_{N} = b$

Subinterval of the partition:

$\lbrack x_{i - 1},\ x_{i}\rbrack$

Upper and Lower sums:

Need bounded function $f$

Need a partition $P$ of some fixed interval $\lbrack a,b\rbrack$

$$U_{P}\left( f \right) = \sum_{i = 1}^{n}{M_{i}\Delta x_{i}}$$

$$M_{i} = \sup_{x \in \left\lbrack x_{i - 1},\ x_{i} \right\rbrack}{f(x)}$$

$$\Delta x_{i} = x_{i} - x_{i - 1}$$

For every partition, take the one with the least value for upper sums and highest value for lower sums

$\inf_{p}{\{ U_{P}\left( f \right)\}} = =$upper integral

$\sup_{p}{\{ L_{P}\left( f \right)\}} = \overline{I_{a}^{b}} =$lower integral

$$\forall x \in A,\  - 10 < f\left( x \right) < 100$$

Regardless of whichever partition is chosen, what can we say about $L_{p}(f)$ and $U_{p}(f)$

$$L_{p}\left( f \right) > - 10(b - a)$$

Pf:

Fix $P = \{ x_{0},\ x_{1},\ x_{2}\ldots x_{N}\}$

$L_{p}\left( f \right) = \sum_{i = 1}^{n}{m_{i}\Delta x_{i}}$

$m_{i} = \inf_{x \in \left\lbrack x_{i - 1},\ x_{i} \right\rbrack}{f(x)}$

$$\Delta x_{i} = x_{i} - x_{i - 1}$$

$L_{p}\left( f \right) = \sum_{i = 1}^{n}{m_{i}\Delta x_{i}}$

We know $m_{i} \geq - 10$

$$L_{p}\left( f \right) = \sum_{i = 1}^{n}{m_{i}\Delta x_{i}} \geq - 10\sum_{i = 1}^{n}{\Delta x_{i}}$$

$$L_{p}\left( f \right) \geq - 10(b - a)$$

Q.E.D.

Suppose $f$ is integrable on $\lbrack a,b\rbrack$

Is there always a partition $\text{P\ }$such that $U_{p}\left( f \right) = L_{p}(f)$

False because the elements in the set must be finite

$\forall\epsilon > 0$, is there always a partition $P$ such that $U_{p}\left( f \right) - L_{p}\left( f \right) < \epsilon$

$$\inf_{p}{\{ U_{P}\left( f \right)\}} = \sup_{p}{\{ L_{P}\left( f \right)\}}$$

Does there $\exists p_{1}\text{\ \ s.t.\ \ \ }\sup_{p}\left\{ L_{P}\left( f \right) \right\} - L_{p1}\left( f \right) < \frac{\epsilon}{2}$ ?

Yes, or else $L_{p1}\left( f \right) - \frac{\epsilon}{2}$ will also be a upper bound

Does there $\exists p_{2}\text{\ \ s.t.\ \ \ }{- \inf_{p}}\left\{ U_{P}\left( f \right) \right\} + U_{p2}\left( f \right) < \frac{\epsilon}{2}$ ?

Yes, or else $L_{p1}\left( f \right) - \frac{\epsilon}{2}$ will also be a upper bound

$U_{p2}\left( f \right) - L_{p1}\left( f \right) = \left( U_{p2}\left( f \right) - \int_{a}^{b}f \right) + \left( \int_{a}^{b}f - L_{p1}\left( f \right) \right) < \frac{\epsilon}{2} + \frac{\epsilon}{2} = \epsilon$

Take $P = P_{1} \cup P_{2}$

$U_{p}\left( f \right) - L_{p}\left( f \right) < \epsilon$

Take the partition $\lim_{\left\| P \right\| \rightarrow 0}P$

---

## Lec Jan 11

Checking Integrability

Mistake:

$(f) = \sup_{p}{L_{p}(f)}\ $is the lower integral

$\overline{I_{a}^{b}}(f) = \inf_{p}{U_{p}(f)}\ $is the upper integral

Claim:

$$\left( f \right) \leq \overline{I_{a}^{b}}(f)$$

Pf.

$$\forall partitions,\ L_{P}\left( f \right) \leq U_{P}(f)$$

Therefore

$$\sup_{p}{L_{P}\left( f \right)} \leq \inf_{p}{U_{P}(f)}$$

Correct Pf.

$$\forall x \in A,\ y \in B,\ \ \ x \leq y \Rightarrow \sup\left( A \right) \leq inf(B)$$

$$\therefore\overline{I_{a}^{b}}\left( f \right) \geq \left( f \right)$$

$$\forall P\ and\ Q$$

$$P \cup Q$$

$$L_{p}\left( f \right) \leq L_{P \cup Q}\left( f \right) \leq U_{P \cup Q}\left( f \right) \leq U_{p}(f)$$

This is true since $P \subseteq P \cup Q$

Alternate sup

$a = sup(A)$ iff

$a$ is an upper bound of A

$$\forall\epsilon > 0,\exists x \in A\ \ s.t.\ \ a - \epsilon \leq x \leq a$$

$\forall\epsilon > 0,\ \exists P$ partition of $\left\lbrack a,b \right\rbrack,\ \ \ s.t.\ \ \ {\overline{I}}_{a}^{b}\left( f \right) \leq U_{P}\left( f \right) < {\overline{I}}_{a}^{b}\left( f \right) + \epsilon$

> If $\nexists x \in A\ s.t.\ \ x \in \left\lbrack a - \epsilon,a \right\rbrack \Rightarrow \forall x \in A,\ x < a - \epsilon$, meaning that $a$ is not the least upper bound

We know that $\forall\epsilon > 0,\ \exists P\ $partition of $\left\lbrack a,b \right\rbrack\text{\ s.t.\ \ }U_{P}\left( f \right) - L_{p}\left( f \right) < \epsilon$

Is $f$ integrable?

Yes

Hints:

$$\overline{I_{a}^{b}}\left( f \right) - \left( f \right) \geq 0$$

$$\overline{I_{a}^{b}}\left( f \right) - \left( f \right) \leq U_{p}\left( f \right) - L_{p}(f)$$

$$0 \leq \overline{I_{a}^{b}}\left( f \right) - \left( f \right) \leq U_{p}\left( f \right) - L_{p}(f)$$

So as $U_{p}\left( f \right) - L_{p}\left( f \right) < \epsilon$ we can get closer and closer to 0 and by squeeze theorem:

$$\overline{I_{a}^{b}}\left( f \right) - \left( f \right) = 0$$

Claim: Equivalent definition of integrability

A bounded function $f$ is integrable on $\lbrack a,b\rbrack$ iff

$$\forall\epsilon > 0,\ \exists P\ of\ \left\lbrack a,b \right\rbrack\text{\ \ s.t.\ \ \ }U_{p}\left( f \right) - L_{p}\left( f \right) < U_{p}\left( f \right) - L_{p}(f)$$

$$h\left( x \right) = \{\frac{1\ \ if\exists n\mathbb{\in N\ \ }s.t.\ \ \ x = 1/n}{0\ \ in\ all\ other\ cases\ \ \ \ \ \ \ \ \ \ }$$

a\.

**Let** $\mathbf{P}$ **be any partition of** $\mathbf{\lbrack 0,1\rbrack}$ **compute** $\mathbf{L}_{\mathbf{p}}\mathbf{(h)}$

> Since $\text{P\ }$is an interval, and $h(x)$ is only 1 at discrete points, that means there will always be a value of 0 in every interval of $P$, therefore the $L_{p}\left( h \right) = 0$

b\.

**What is the lower integral** $\left( \mathbf{f} \right)$**? Why?**

> The lower integral is 0, since every partition $P$ will result in a $L_{p}(h)$ of $0$, therefore the supremum of all partitions is still 0

$$\left( f \right) = \sup_{p}{L_{p}\left( f \right)} = 0$$

c\.

> **Construct a partition** $\mathbf{P}$ **of** $\mathbf{\lbrack 0,1\rbrack}$ **with exactly 4 points (3 subintervals) so that the upper sum is** $\mathbf{U}_{\mathbf{p}}\left( \mathbf{h} \right)\mathbf{= 0.52}$
>
> Let $P = \{ 0,x_{1},x_{2},1\}$

$$U_{p}\left( h \right) = \sum_{i = 1}^{n}{M_{i}(\Delta x_{i})}\ $$

$$U_{p}\left( h \right) = 1\left( x_{1} \right) + 0\left( x_{2} - x_{1} \right) + 1(1 - x_{2})$$

$$0.52 = x_{1} + 1 - x_{2}$$

$$- 0.48 = x_{1} - x_{2}$$

$$x_{2} - x_{1} = 0.48$$

> Take $x_{2} = 0.99$
>
> Take $x_{1} = 0.51$

d\.

> **Construct a partition** $\mathbf{P}$ **of** $\mathbf{\lbrack 0,1\rbrack}$ **with exactly 6 points (5 subintervals) so that the upper sum is** $\mathbf{U}_{\mathbf{p}}\left( \mathbf{h} \right)\mathbf{=}\frac{\mathbf{1}}{\mathbf{3}}\mathbf{\pm 0.001}$
>
> Let $P = \{ 0,x_{1},x_{2},x_{3},\ x_{4},1\}$

$$U_{p}\left( h \right) = \sum_{i = 1}^{n}{M_{i}(\Delta x_{i})}\ $$

$$U_{p}\left( h \right) = 1\left( x_{1} \right) + M_{}$$

> $x_{1} = \frac{1}{3} + 0.00025$
>
> $x_{2} = \frac{1}{2} - 0.00025$
>
> $x_{3} = \frac{1}{2} + 0.00025$
>
> $x_{4} = 1 - 0.00025$
>
> So $\left( 0,x_{1} \right),\ \left( x_{2},x_{3} \right),\ (x_{4},1)$ are counted for width, and therefore the total width is $\frac{1}{3} + 4*0.00025$

Continued on JAN 15

e\.

Prove that $\forall\epsilon > 0,\exists P$ partition of $\lbrack 0,1\rbrack$ s.t. $U_{P}\left( h \right) \leq \epsilon$

$$U_{P}\left( h \right) = \sum_{i = 1}^{n}{M_{i}\Delta x_{i}}$$

Focus on the upper sum around 0, since that will always be 1

Fix $\epsilon > 0$

Want the first subinterval $\left\lbrack 0,x_{1} \right\rbrack < \epsilon$

Make it a smaller than $\epsilon$ so that the other finite amount of 1 valued points

Take $x_{1} = \epsilon/2$

Let $n$ represent the finite amount of 1's that are $> x_{1}$

> Let $w$ represent the width that are the distances around each of these finite weird points
>
> We want:

$$\sum_{i = 1}^{n}{2w} \leq \frac{\epsilon}{2}\ $$

$$2wn \leq \frac{\epsilon}{2}$$

$$w \leq \frac{\epsilon}{4n}$$

> So make the partition

$$P = \{ 0,\ x_{1},\frac{1}{n} - w,\frac{1}{n} + w,\frac{1}{n - 1} - w,\frac{1}{n - 1} + w + \ldots + \frac{1}{2} - w,\frac{1}{2} + w,1 - w,1\}$$

Proof:

> Let $\epsilon > 0$ assume $\epsilon < 2$, otherwise its trivial, pick $P = \{ 0,1\}$ every time
>
> Let $\delta$ be equal to the $\min\left( \frac{\epsilon}{4n},\frac{1}{N + 1} - \frac{1}{N} \right)$

f\.

Since $\epsilon$ can be any value over 0, the upper integral approaches 0

We know ${\overline{I}}_{0}^{1}\left( h \right) \leq 0$ since ${\overline{I}}_{0}^{1}\left( h \right) < \epsilon$ and $\epsilon < 0$

We know ${\overline{I}}_{0}^{1}\left( h \right) \geq {}_{0}^{1}\left( h \right) = 0$

Therefore $0 \leq {\overline{I}}_{0}^{1}\left( h \right) \leq 0$

And ${\overline{I}}_{0}^{1}\left( h \right) = 0$

g\.

Yes $h$ is integrable since ${\overline{I}}_{0}^{1}\left( h \right) = 0 = {}_{0}^{1}(h)$

---

## lec Jan 24

Given $f$ integrable over $\lbrack a,b\rbrack$

Then $\left| f \right|$ is integrable over $\lbrack a,b\rbrack$

And $\int_{a}^{b}{|f\left( x \right)|dx} \geq \left| \int_{a}^{b}{f\left( x \right)\text{dx}} \right|$

$$- \int_{a}^{b}{|f\left( x \right)|dx} \leq \int_{a}^{b}{f\left( x \right)\text{dx}} \leq \int_{a}^{b}{|f\left( x \right)|dx}$$

$$- \lim_{n \rightarrow \infty}{\sum_{i = 1}^{n}{\left| f\left( x^{*} \right) \right|\frac{b - a}{n}\ }} \leq \lim_{n \rightarrow \infty}{\sum_{i = 1}^{n}{f(x^{*})\frac{b - a}{n}\ }} \leq \lim_{n \rightarrow \infty}{\sum_{i = 1}^{n}{\left| f\left( x^{*} \right) \right|\frac{b - a}{n}\ }}$$

$$- \lim_{n \rightarrow \infty}{\sum_{i = 1}^{n}{\left| f\left( x^{*} \right) \right|\frac{b - a}{n}\ }} \leq \lim_{n \rightarrow \infty}{\sum_{i = 1}^{n}{f(x^{*})\frac{b - a}{n}\ }} \leq \lim_{n \rightarrow \infty}{\sum_{i = 1}^{n}{\left| f\left( x^{*} \right) \right|\frac{b - a}{n}\ }}$$

Triangle inequality

$$\left| \sum a \right| \leq \sum\left| a \right|$$

$$\left| \sum_{i = 1}^{n}{f\left( x_{i}^{*} \right)\Delta x_{i}\ } \right| \leq \sum_{i = 1}^{n}{|f\left( x_{i}^{*} \right)|\Delta x_{i}\ }$$

$$- \sum_{i = 1}^{n}{\left| f\left( x_{i}^{*} \right) \right|\Delta x_{i}\ } \leq \sum_{i = 1}^{n}{f\left( x_{i}^{*} \right)\Delta x_{i}\ } \leq \sum_{i = 1}^{n}{|f\left( x_{i}^{*} \right)|\Delta x_{i}\ }$$

$$- \int_{a}^{b}{|f\left( x \right)|dx} \leq \int_{a}^{b}{f\left( x \right)\text{dx}} \leq \int_{a}^{b}{|f\left( x \right)|dx}$$

$$\left| \int_{a}^{b}{f\left( x \right)\text{dx}} \right| \leq \int_{a}^{b}{|f\left( x \right)|dx}$$

Integration by Parts

Because of FTC 2, finding definite integrals is reduced to finding antiderivatives

$$\int_{a}^{b}{f\left( x \right)\text{dx}} = F\left( b \right) - F(a)$$

$$\int_{1}^{7}{\frac{1}{x^{5}}\text{dx}} = > - \frac{1}{{4x}^{4}}$$

$$\int_{\frac{1}{\sqrt{3}}}^{\sqrt{3}}{\frac{2}{1 + x^{2}}\text{dx}} = > \text{Remember\ that}{\arctan\left( x \right)}^{'} = \frac{1}{1 + x^{2}} = > 2arctan(x)$$

$$let\ u = 1 + x^{2},\ du = 2xdx = > \frac{\ln\left( 1 + x^{2} \right)}{x}$$

Integration by substitution

$$\frac{d}{\text{dx}}f\left( g\left( x \right) \right) = f^{'}\left( g\left( x \right) \right)g'(x)$$

$$\int\left\lbrack f\left( g\left( x \right) \right) \right\rbrack^{'}dx = \int f^{'}\left( g\left( x \right) \right)g^{'}\left( x \right)\text{dx}$$

$$\int_{2}^{3}{\frac{1}{x\sqrt{\ln\left( x \right)}}\text{dx}}$$

$$\text{Let\ g}\left( x \right) = \ln\left( x \right),\ g\left( x \right)^{'} = 1/x$$

$$\int_{2}^{3}{\frac{1}{\sqrt{g\left( x \right)}}g(x)'dx}$$

$$\text{Let\ f}\left( x \right) = \frac{1}{\sqrt{x}},\ F\left( x \right) = 2\sqrt{x}\ $$

$$\int_{2}^{3}{f^{'}\left( g\left( x \right) \right)g^{'}\left( x \right)\text{dx}}$$

Don't do this shit, its too complex

$$\int_{2}^{3}{\frac{1}{x\sqrt{\ln\left( x \right)}}\text{dx}}$$

$$Let\ u = \ln\left( x \right),\ du = \frac{1}{x}\text{dx},\ dx = xdu$$

$$\int_{2}^{3}{\frac{1}{x\sqrt{u}}\text{xdu}}$$

$$\int_{2}^{3}{\frac{1}{\sqrt{u}}\text{du}}$$

$$2\sqrt{u}\ |\frac{3}{2}$$

$$2\sqrt{ln(x)}\ |\frac{3}{2}$$

$$2\sqrt{ln(3)} - 2\sqrt{ln(2)}$$

$$\int_{0}^{7}{x^{2}\left( x + 1 \right)^{\frac{1}{3}}\text{dx\ }} = \int_{0}^{7}\left( u - 1 \right)^{2}\left( u \right)^{\frac{1}{3}}du = \int_{0}^{7}{\left( u^{2} - 2u + 1 \right)\left( u \right)^{\frac{1}{3}}\text{du}} = \int_{0}^{7}{\left( u^{7/3} - 2u^{\frac{4}{3}} + u^{1/3} \right)\text{du}}$$

$$= \frac{3u^{10/3}}{10} - \frac{6u^{7/3}}{4} + \frac{3u^{4/3}}{4}$$

$$\int_{0}^{1}{\frac{x}{1 + x^{4}}\text{dx}} = \int_{0}^{1}{\frac{x}{1 + x^{4}}\text{dx}}$$

Let $u = 1 + x^{4},\ du = 4x^{3}\text{dx}$

---

## Lec Jan 25

$$\int_{2}^{4}{\frac{e^{2x}}{1 + e^{2x}}\text{dx}}$$

$$Let\ u = 1 + e^{2x}$$

$$du = 2e^{2x}\text{dx}$$

$$dx = \frac{\text{du}}{2e^{2x}}$$

$$\int_{2}^{4}{\frac{e^{2x}}{u}\frac{\text{du}}{2e^{2x}}}$$

$$\int_{2}^{4}{\frac{1}{2u}\text{du}}$$

$$\frac{1}{2}\ln{|u|}\ |\frac{4}{2}$$

$$\frac{1}{2}\ln\left( {1 + e}^{2x} \right)\ |\frac{4}{2}$$

$$\frac{1}{2}\ln\left( {1 + e}^{8} \right) - \frac{1}{2}\ln\left( {1 + e}^{4} \right)$$

$$\int{\cot\left( x \right)}\ln\left( \sin\left( x \right) \right)\text{\ dx}$$

$$Let\ u = sin(x)$$

$$du = cos(x)dx$$

$$dx = \frac{\text{du}}{\cos\left( x \right)}$$

$$\int{\cot\left( x \right)}\ln\left( u \right)\ \frac{\text{du}}{\cos\left( x \right)}$$

$$\int\frac{\cos\left( x \right)}{\sin\left( x \right)}\ln\left( u \right)\ \frac{\text{du}}{\cos\left( x \right)}$$

$$\int\frac{\ln\left( u \right)}{sin(x)}\text{\ du}$$

$$\int_{}^{}{\frac{ln(u)}{u}\text{du}}\ $$

$${\frac{1}{2}\ln}^{2}{(u)} + C$$

$$\frac{1}{2}\ln^{2}{\left( \sin\left( x \right) \right) + C}$$

$$\int_{0}^{1}{\frac{x}{1 + x^{4}}\text{dx}}$$

$$Let\ u = x^{2}$$

$$du = 2xdx$$

$$\int_{0}^{1}{\frac{1}{1 + u^{2}}*\frac{1}{2}\text{du}}$$

$$\frac{1}{2}\arctan\left( u \right)|\frac{1}{0}$$

Given an odd integrable function $f(x)$, we expect

$$\int_{- a}^{a}{f\left( x \right)\text{dx}} = 0$$

$f$ is odd iff $\forall x,\ f\left( - x \right) = - f(x)$

$$\int_{- a}^{a}{- f\left( - x \right)\text{dx}} = 0$$

$$let\ u = \  - x$$

$$du = - dx$$

$$\int_{a}^{- a}{f\left( u \right)\text{du}} = 0$$

$$\int_{- a}^{a}{f\left( x \right)\text{dx}}\text{\ exists}$$

$f$ is odd iff $\forall x,\ f\left( - x \right) = - f(x)$

$$\int_{- a}^{a}{f\left( x \right)\text{dx}} = \ \int_{- a}^{a}{- f\left( - x \right)\text{dx}}$$

$$Let\ u = - x$$

$$du = - dx$$

$$\int_{- a}^{a}{f\left( x \right)\text{dx}} = \ \int_{a}^{- a}{f\left( u \right)\text{du}}$$

$$\int_{- a}^{a}{f\left( x \right)\text{dx}} = \  - \int_{- a}^{a}{f\left( u \right)\text{du}}$$

This means

$$\int_{- a}^{a}{f\left( x \right)\text{dx}} = \ \int_{- a}^{a}{f\left( x \right)\text{dx}}$$

$$2\int_{- a}^{a}{f\left( x \right)\text{dx}} = \ 0$$

$$\int_{- a}^{a}{f\left( x \right)\text{dx}} = \ 0$$

$$\left( \text{fg} \right)^{'}\left( x \right) = f^{'}\left( x \right)g\left( x \right) + f\left( x \right)g'(x)$$

Integrate everything

$$f\left( x \right)g\left( x \right) + C = \int f^{'}\left( x \right)g\left( x \right) + \int f\left( x \right)g'(x)$$

$$\int f\left( x \right)g^{'}\left( x \right) = f\left( x \right)g\left( x \right) - \int f^{'}\left( x \right)g\left( x \right)$$

$$\int udv = uv - \int vdu$$

$$\int_{a}^{b}{f\left( x \right)g^{'}\left( x \right)} = f\left( x \right)g\left( x \right)|\frac{b}{a} - \int_{a}^{b}{f^{'}\left( x \right)g\left( x \right)}$$

$$\int\left( x^{2} + 4x + 1 \right)e^{x}\text{dx}$$

$$u = x^{2} + 4x + 1$$

$$du = 2x + 4$$

$$v = e^{x}$$

$$dv = e^{x}$$

$$\int\left( x^{2} + 4x + 1 \right)e^{x}dx = \left( x^{2} + 4x + 1 \right)\left( e^{x} \right) - \int\left( 2x + 4 \right)e^{x}\text{dx}$$

$$u = 2x + 4$$

$$du = 2$$

$$v = e^{x}$$

$$dv = e^{x}$$

$$\int\left( x^{2} + 4x + 1 \right)e^{x}dx = \left( x^{2} + 4x + 1 \right)\left( e^{x} \right) - \lbrack\left( 2x + 4 \right)e^{x} - \int 2e^{x}dx\rbrack$$

$$\int\left( x^{2} + 4x + 1 \right)e^{x}dx = e^{x}\left( x^{2} + 4x + 1 \right) - \left( 2x + 4 \right)e^{x} + 2e^{x}$$

$$\int\left( x^{2} + 4x + 1 \right)e^{x}dx = e^{x}\left( x^{2} + 4x + 1 - 2x - 4 + 2 \right)$$

$$\int\left( x^{2} + 4x + 1 \right)e^{x}dx = e^{x}\left( x^{2} + 2x - 1 \right)$$

$$\int_{1}^{2}{\ln\left( x \right)\text{dx}}$$

$$u = \ln\left( x \right),\ dv = dx$$

$$du = \frac{1}{x},\ v = x$$

$$\int_{1}^{2}{\ln\left( x \right)\text{dx}} = x\ln\left( x \right)|\frac{2}{1} - \int_{1}^{2}{\frac{1}{x}\text{xdx}}$$

$$\int_{1}^{2}{\ln\left( x \right)\text{dx}} = x\ln\left( x \right)|\frac{2}{1} - \int_{1}^{2}{1dx}$$

$$\int_{1}^{2}{\ln\left( x \right)\text{dx}} = 2\ln{\left( 2 \right) - ln(1)} - \lbrack 2 - 1\rbrack$$

$$\int_{1}^{2}{\ln\left( x \right)\text{dx}} = 2\ln{\left( 2 \right) - 0 - 1}$$

$$\int_{1}^{2}{\ln\left( x \right)\text{dx}} = 2\ln{\left( 2 \right) - 1}$$

$$\int_{}^{}{x^{2}\arcsin\left( x \right)\text{dx}}$$

$${\arcsin\left( x \right)}^{'} = \frac{1}{\sqrt{1 - x^{2}}}$$

$$u = \arcsin\left( x \right),\ dv = x^{2}$$

$$du = \frac{1}{\sqrt{1 - x^{2}}},\ v = \frac{x^{3}}{3}$$

$$\int_{}^{}{x^{2}\arcsin\left( x \right)\text{dx}} = \frac{{x^{3}\arcsin}\left( x \right)}{3} - \int_{}^{}\frac{x^{3}}{3\sqrt{1 - x^{2}}}\text{dx}$$

$$\int_{}^{}{x^{2}\arcsin\left( x \right)\text{dx}} = \frac{{x^{3}\arcsin}\left( x \right)}{3} - \frac{1}{3}\int_{}^{}\frac{x^{3}}{\sqrt{1 - x^{2}}}\text{dx}$$

$$\text{Let\ }u = 1 - x^{2}$$

$$du = - 2x\ dx$$

$$\int_{}^{}{x^{2}\arcsin\left( x \right)\text{dx}} = \frac{{x^{3}\arcsin}\left( x \right)}{3} - \frac{1}{3}\int_{}^{}\frac{x^{3}}{\sqrt{u}}\frac{\text{du}}{- 2x}$$

$$\int_{}^{}{x^{2}\arcsin\left( x \right)\text{dx}} = \frac{{x^{3}\arcsin}\left( x \right)}{3} - \frac{1}{3}\int_{}^{}\frac{x^{2}}{\sqrt{u}}\frac{\text{du}}{- 2}$$

$$x^{2} = 1 - u$$

$$\int_{}^{}{x^{2}\arcsin\left( x \right)\text{dx}} = \frac{{x^{3}\arcsin}\left( x \right)}{3} + \frac{1}{6}\int_{}^{}\frac{1 - u}{\sqrt{u}}\text{du}$$

$$\int_{}^{}{x^{2}\arcsin\left( x \right)\text{dx}} = \frac{{x^{3}\arcsin}\left( x \right)}{3} + \frac{1}{6}\int_{}^{}\frac{1 - u}{\sqrt{u}}\text{du}$$

$$\int_{0}^{2\pi}{g\left( x \right)\sin\left( x \right)\text{dx}} + \int_{0}^{2\pi}{g''\left( x \right)\sin\left( x \right)\text{dx}} = 2$$

$$g\left( 2\pi \right) = 1$$

$$find\ g(0)$$

$$\int_{0}^{2\pi}{g\left( x \right)\sin\left( x \right)\text{dx}} + \int_{0}^{2\pi}{g''\left( x \right)\sin\left( x \right)\text{dx}} = 2$$

$$Let\ u = g\left( x \right),\ dv = sin(x)$$

$$du = g^{'}\left( x \right),\ v = - cos(x)$$

$$\left\lbrack - g\left( x \right)\cos\left( x \right) \middle| \frac{2\pi}{0} + \int_{0}^{2\pi}{g^{'}\left( x \right)\cos\left( x \right)\text{dx}} \right\rbrack + \int_{0}^{2\pi}{g''\left( x \right)\sin\left( x \right)\text{dx}} = 2$$

$$Let\ u = g'\left( x \right),\ dv = cos(x)$$

$$du = g''(x),\ v = \sin{(x)}$$

$$\left\lbrack - g\left( x \right)\cos\left( x \right) \middle| \frac{2\pi}{0} + \left\lbrack g^{'}\left( x \right)\sin\left( x \right)|\frac{2\pi}{0} - \int_{0}^{2\pi}{g^{''}\left( x \right)\sin\left( x \right)\text{dx}} \right\rbrack \right\rbrack + \int_{0}^{2\pi}{g''\left( x \right)\sin\left( x \right)\text{dx}} = 2$$

$$- g\left( x \right)\cos\left( x \right)|\frac{2\pi}{0} + g^{'}\left( x \right)\sin\left( x \right)|\frac{2\pi}{0} = 2$$

$$- 1*1 + g\left( 0 \right)*1 + g^{'}\left( 2\pi \right)*0 - g^{'}\left( 0 \right)*0 = 2$$

$$- 1 + g\left( 0 \right) = 2$$

$$g\left( 0 \right) = 3$$

Trig Ideas

$$\int_{}^{}{\sin^{k}{(x)}\cos\left( x \right)\text{dx\ }}$$

$$\int_{}^{}{\cos^{k}{(x)}\sin\left( x \right)\text{dx\ }}$$

$$\int_{}^{}{\tan^{k}{(x)}\sec^{2}{(x)}\text{\ dx}}$$

$$u = \tan\left( x \right),\ du = \sec^{2}{(x)}\text{dx}$$

$$\int_{}^{}{\sec^{k}{(x)}tan(x)\ dx}$$

$$u = \sec\left( x \right),\ du = \sec\left( x \right)\tan\left( x \right)\text{dx}$$

Similar ideas apply to $\csc\left( x \right),cot(x)$

$$\sin^{2}{(x)} + \cos^{2}{(x)} = 1$$

$$\sin^{2}\left( x \right) = \frac{1 - cos(2x)}{2}$$

$$\cos^{2}{(x)} = \frac{1 + cos(2x)}{2}$$

$$\int_{}^{}{\sin^{5}{(x)}\cos^{2}{(x)}\text{dx}}$$

$$\int_{}^{}{\sin^{4}{(x)}sin(x)\cos^{2}{(x)}\text{dx}}$$

$$\int_{}^{}{\left( 1 - \cos^{2}\left( x \right) \right)^{2}\ sin(x)\cos^{2}{(x)}\text{dx}}$$

$$\int_{}^{}{\lbrack 1 - 2\cos^{2}\left( x \right) + \cos^{4}\left( x \right)\rbrack\ sin(x)\cos^{2}{(x)}\text{dx}}$$

$$\int_{}^{}{sin(x)\cos^{2}{(x)}\text{dx}} - 2\int_{}^{}{\sin\left( x \right)\cos^{4}\left( x \right)\text{dx}} + \int_{}^{}{sin(x)\cos^{6}{(x)}\text{dx}}$$

$$Let\ u = \cos\left( x \right),\ du = - \sin\left( x \right)\text{dx}$$

$$- \int_{}^{}{u^{2}\text{du}} + 2\int_{}^{}{u^{4}\text{du}} - \int_{}^{}{u^{6}\text{du}}$$

$$- \frac{u^{3}}{3} + \frac{2u^{5}}{5} - \frac{u^{7}}{7}\ $$

$$\int_{}^{}{\frac{1}{\sin^{3}{(x)}\cos^{3}{(x)}}\text{dx}}$$

$$\int_{}^{}{\frac{1}{\sin^{3}\left( x \right)\cos\left( x \right)\left( 1 - \sin^{2}\left( x \right) \right)\ }\text{dx}}$$

$$\int_{}^{}{\frac{1}{\sin^{3}\left( x \right)\cos\left( x \right) - \sin^{5}\left( x \right)cos(x)\ }\text{dx}}$$

$$\int_{}^{}{\frac{1}{\sin^{3}\left( x \right) - \sin^{5}\left( x \right)\ }\frac{\text{dx}}{\cos\left( x \right)}\ }$$

$$Let\ u = \sin\left( x \right),\ du = \cos\left( x \right)\text{dx}$$

$$\int_{}^{}{\frac{1}{u^{3} - u^{5}\ }\frac{du}{\cos^{2}{(x)}}\ }$$

$$\int_{}^{}{\frac{1}{u^{3} - u^{5}\ }\frac{\text{du}}{1 - \sin^{2}{(x)}}\ }$$

$$\int_{}^{}{\frac{1}{u^{3} - u^{5}\ }\frac{\text{du}}{1 - u^{2}}\ }$$

$$\int_{}^{}{\frac{1}{u^{3} - u^{5} - u^{5} + u^{7}}\text{du}}\ $$

$$\int_{}^{}{\frac{1}{u^{7} - 2u^{5} + u^{3}}\text{du}}\ $$

$$Let\ w = u^{7} - 2u^{5} + u^{3}$$

---

## Lec Jan 31

$$\sin^{2}x + \cos^{2}x = 1$$

$$\sin^{2}x = \frac{1 - cos(2x)}{2}$$

$$\cos^{2}x = \frac{1 + cos(2x)}{2}$$

$$\int_{}^{}{\sin^{2}\left( x \right)\cos^{4}\left( x \right)\text{\ dx}}\ $$

$$\int_{}^{}\frac{1 - cos(2x)}{2}*\left( \frac{1 + \cos\left( 2x \right)}{2} \right)^{2}\text{dx}$$

$$\int_{}^{}\frac{1 - cos(2x)}{2}*\frac{1 + 2\cos\left( 2x \right) + \cos^{2}{(2x)}}{4}\text{dx}$$

$$\int_{}^{}{\frac{1 + 2\cos\left( 2x \right) + \cos^{2}{(2x)} - \cos\left( 2x \right) - 2\cos^{2}\left( 2x \right) - \cos^{3}{(2x)}}{8}\text{dx}}$$

$$\frac{1}{8}\int_{}^{}{1 + \cos\left( 2x \right) - \cos^{2}{(2x)} - \cos^{3}{(2x)}\text{dx}}$$

$$\frac{1}{8}\left\lbrack \int_{}^{}{1dx + \int_{}^{}{\cos\left( 2x \right)\text{dx}} - \int_{}^{}{\cos^{2}\left( 2x \right)}dx - \int_{}^{}{\cos^{3}\left( 2x \right)\text{dx}}} \right\rbrack$$

$$let\ u = 2x,\ du = 2dx$$

$$\frac{1}{8}\left\lbrack x + \frac{1}{2}sin(2x) - \int_{}^{}\frac{1 + cos(4x)}{2}dx - \int_{}^{}{\cos^{2}{(x)}\cos\left( x \right)\text{dx}} \right\rbrack$$

$$\frac{1}{8}\left\lbrack x + \frac{1}{2}sin(2x) - \frac{1}{2}\left\lbrack \int_{}^{}{1 + \cos\left( 4x \right)}\text{dx} \right\rbrack - \int_{}^{}{\left( 1 - \sin^{2}\left( x \right) \right)\cos\left( x \right)\text{dx}} \right\rbrack$$

$$let\ u = 4x,\ du = 4dx$$

$$let\ v = \sin\left( x \right),\ dv = \cos\left( x \right)\text{dx}$$

$$\frac{1}{8}\left\lbrack x + \frac{1}{2}sin(2x) - \frac{1}{2}\left\lbrack x + \frac{1}{4}sin(4x) \right\rbrack - \int_{}^{}{1 - v^{2}\text{\ dv}} \right\rbrack$$

$$\frac{1}{8}\left\lbrack x + \frac{1}{2}\sin\left( 2x \right) - \frac{1}{2}\left\lbrack x + \frac{1}{4}\sin\left( 4x \right) \right\rbrack - \left\lbrack v - \frac{v^{3}}{3} \right\rbrack \right\rbrack$$

$$\frac{1}{8}\left\lbrack x + \frac{1}{2}\sin\left( 2x \right) - \frac{1}{2}\left\lbrack x + \frac{1}{4}\sin\left( 4x \right) \right\rbrack - \left\lbrack sin(x) - \frac{\sin^{3}{(x)}}{3} \right\rbrack \right\rbrack$$

$$\frac{1}{8}\left\lbrack \frac{1}{2}\sin\left( 2x \right) + \frac{1}{2}x - \frac{1}{8}\sin\left( 4x \right) - \sin\left( x \right) + \frac{\sin^{3}{(x)}}{3} \right\rbrack$$

$$\frac{1}{24}\sin^{3}x - \frac{1}{64}\sin\left( 4x \right) + \frac{1}{16}\sin\left( 2x \right) - \frac{1}{8}\sin\left( x \right) + \frac{1}{16}x$$

$$\int_{}^{}{\sec\text{x\ }\text{dx}}$$

$$\int_{}^{}{\frac{\sec\text{x\ }(\sec x + \tan x)}{(\sec x + \tan x)}\text{dx}}$$

$$\int_{}^{}{\frac{\sec^{2}x + \sec x\tan x}{\sec x + \tan x}\text{\ dx}}$$

$$Let\ u = \sec x + \tan x$$

$$du = \ \sec^{2}x + \sec x\tan x\text{\ dx}$$

$$\int_{}^{}{\frac{1}{u}\text{du}}$$

$$\ln\left| \sec x + \tan x \right| + C$$

$$\int_{}^{}{\sec^{- 1}x\text{\ dx}}$$

$$\int_{}^{}{\frac{1}{\sec x}\text{dx}}$$

$$\int_{}^{}{\cos x\text{\ dx}}$$

$$\sin x + C$$

$$\int_{}^{}{\sec^{2}x\text{\ dx}}$$

$$\tan x + C$$

$$\int_{}^{}{\sec^{3}x\text{\ dx}}$$

$$\int_{}^{}{\sec^{2}x\sec x\text{\ dx}}$$

$$\int_{}^{}{\frac{1}{1 - \sin^{2}x}*\frac{1}{\cos x}\text{\ \ dx}}$$

---

## Lec Feb 1

Lineararity

Property 4 on slide 2

$$\int_{a}^{b}{g\left( t \right) + cf\left( t \right)\text{dt}} = \int_{a}^{b}{g\left( t \right)\text{dt}} + c\int_{a}^{b}{f\left( t \right)}$$

Trig Substitution

$$a^{2}x^{2} - b^{2} = b^{2}\left( \sec^{2}\theta - 1 \right) = b^{2}\tan^{2}\theta$$

$$Let\ x = \frac{b}{a}\sec\theta$$

$$a^{2}x^{2} + b^{2} = b^{2}\left( \tan^{2}\theta + 1 \right) = b^{2}\sec^{2}\theta$$

$$Let\ x = \frac{b}{a}\tan\theta$$

$$b^{2} - a^{2}x^{2} = b^{2}\left( 1 - \sin^{2}\theta \right) = b^{2}\cos^{2}\theta$$

$$Let\ x = \frac{b}{a}\sin\theta\ $$

$$\int_{}^{}{\sqrt{x^{2} - 7}\text{dx}}$$

$$Let\ x = \sqrt{7}{s\text{ec}}u$$

$$dx = \sqrt{7}\sec u\tan u\text{\ du}$$

$$\int\sqrt{7\left( \sec^{2}u - 1 \right)}\frac{\text{du}}{\sqrt{7}\sec u\tan u}$$

$$\int{\sqrt{7}\tan u}\frac{\text{du}}{\sqrt{7}\sec u\tan u}$$

$$\int_{}^{}{\cos u\text{\ du}}$$

$$\sin u + C$$

$$\sin\left( \sec^{- 1}\left( \frac{x}{\sqrt{7}} \right) \right) + C$$

$$\int_{}^{}{\frac{1}{x^{2} + 2x + 5}\text{dx}}$$

$$\int_{}^{}{\frac{1}{x^{2} + 2x + 1 + 4}\text{dx}}$$

$$\int_{}^{}{\frac{1}{\left( x + 1 \right)^{2} + 4}\text{dx}}$$

$$Let\ x + 1 = 2tanu$$

$$x = 2\tan u - 1$$

$$dx = 2\sec^{2}u\text{\ du}$$

$$\int_{}^{}{\frac{1}{\left( 2\tan u \right)^{2} + 4}2\sec^{2}u\text{\ du}}$$

$$\int_{}^{}{\frac{1}{4(\tan^{2}u + 1)}2\sec^{2}u\text{\ du}}$$

$$\int_{}^{}{\frac{1}{2}\text{du}\ }$$

$$\frac{1}{2}u + C$$

$$\frac{1}{2}\arctan\left( \frac{x + 1}{2} \right) + C$$

Integration by partial fraction

Must be a polynomial over a polynomial

We can integrate anything of the form

$$\frac{A}{\left( Bx + C \right)^{k}}$$

Substitute $u = Bx + C$ and its easily integrable

$$\frac{k}{Ax^{2} + Bx + C}$$

Is also integrable by trig subsitution

We can also integrate everything of the form

$$\frac{Ax + B}{Cx^{2} + Dx + E}$$

Where $Cx^{2} + Dx + E$ is an irreducible quadratic, something with no real roots, and no factors

So we want $Ax + B$ to be constant or the derivative of $Cx^{2} + Dx + E$

$$\int_{}^{}\frac{2x + 3}{x^{2} + 2x + 5}dx = \int_{}^{}{\frac{2x + 2}{x^{2} + 2x + 5}\text{dx}} + \int_{}^{}{\frac{1}{x^{2} + 2x + 5}\text{dx}}$$

$$\int_{}^{}\frac{x^{5} + 3x^{4} + 10x^{3} + 11x^{2} + 7x + 5}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}$$

$$\int_{}^{}\frac{\left( x + 1 \right)\left( x^{4} + 2x^{3} + 5x^{2} \right) + (3x^{3} + 6x^{2} + 7x + 5)}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}$$

$$\int_{}^{}\frac{\left( x + 1 \right)\left( x^{4} + 2x^{3} + 5x^{2} \right)}{x^{4} + 2x^{3} + 5x^{2}} + \frac{3x^{3} + 6x^{2} + 7x + 5}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}$$

$$\int_{}^{}{x + 1\ dx} + \int_{}^{}{\frac{\left( 4x^{3} + 6x^{2} + 10x \right) - x^{3} - 3x + 5}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}}$$

$$\frac{x^{2}}{2} + x + \int_{}^{}{\frac{\left( 4x^{3} + 6x^{2} + 10x \right)}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}} + \int_{}^{}{\frac{- x^{3} - 3x + 5}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}}$$

---

## Lec Feb 4

$$\frac{P(x)}{\left( x - 1 \right)\left( x - 2 \right)^{2}} = \frac{A}{x - 1} + \frac{B}{x - 2} + \frac{C}{\left( x - 2 \right)^{2}}$$

$$\frac{P(x)}{(x^{2} + 1)(x - 1)} = \frac{Ax + B}{x^{2} + 1} + \frac{C}{x - 1}$$

$$\frac{P(x)}{\left( x^{2} + 1 \right)^{2}(x - 1)} = \frac{Ax + B}{x^{2} + 1} + \frac{C}{x - 1} + \frac{Dx + E}{x^{2} + 1}$$

$$\frac{P(x)}{\left( x^{2} + 2x + 5 \right)\left( x \right)^{2}} = \frac{Ax + B}{x^{2} + 2x + 5} + \frac{C}{x} + \frac{D}{x^{2}}$$

$$\int_{}^{}\frac{x^{5} + 3x^{4} + 10x^{3} + 11x^{2} + 7x + 5}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}$$

$$\int_{}^{}\frac{\left( x + 1 \right)\left( x^{4} + 2x^{3} + 5x^{2} \right) + (3x^{3} + 6x^{2} + 7x + 5)}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}$$

$$\int_{}^{}\frac{\left( x + 1 \right)\left( x^{4} + 2x^{3} + 5x^{2} \right)}{x^{4} + 2x^{3} + 5x^{2}} + \frac{3x^{3} + 6x^{2} + 7x + 5}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}$$

$$\int_{}^{}{x + 1} + \frac{3x^{3} + 6x^{2} + 7x + 5}{x^{4} + 2x^{3} + 5x^{2}}\text{dx}$$

Solve for

$$\frac{3x^{3} + 6x^{2} + 7x + 5}{x^{2}(x^{2} + 2x + 5)} = \frac{Ax + B}{x^{2} + 2x + 5} + \frac{C}{x} + \frac{D}{x^{2}}$$

$$\frac{3x^{3} + 6x^{2} + 7x + 5}{x^{2}(x^{2} + 2x + 5)} = \frac{Ax^{3} + Bx^{2} + Cx\left( x^{2} + 2x + 5 \right) + D(x^{2} + 2x + 5)}{x^{2}(x^{2} + 2x + 5)}$$

$$3x^{3} + 6x^{2} + 7x + 5 = Ax^{3} + Bx^{2} + Cx^{3} + 2Cx^{2} + 5Cx + Dx^{2} + 2Dx + 5D$$

$$3x^{3} + 6x^{2} + 7x + 5 = \left( A + C \right)x^{3} + \left( B + 2C + D \right)x^{2} + (5C + 2D)x + 5D$$

$$5D = 5$$

$$D = 1$$

$$5C + 2D = 7$$

$$C = 1$$

$$B + 2C + D = 6$$

$$B = 3$$

$$A + C = 3$$

$$A = 2$$

Find area between

$$f\left( x \right) = x^{2} - x - 2$$

$$g\left( x \right) = 4 - x^{2}$$

Points of intersection

$$x^{2} - x - 2 = 4 - x^{2}$$

$$2x^{2} - x - 6 = 0$$

$$\left( 2x + 3 \right)\left( x - 2 \right) = 0$$

$$x = - \frac{3}{2},\ x = 2$$

Find the area between $\lbrack 1,3\rbrack$

$$Area = \left| \int_{1}^{2}{f\left( x \right) - g\left( x \right)\text{dx}} \right| + \left| \int_{2}^{3}{f\left( x \right) - g\left( x \right)\text{dx}} \right|$$

$$\int_{1}^{2}{f\left( x \right) - g\left( x \right)\text{dx}}$$

$$\int_{1}^{2}{\left( x^{2} - x - 2 \right) - (4 - x^{2})dx}$$

$$\int_{1}^{2}{x^{2} - x - 2 - 4 + x^{2}\text{dx}}$$

$$\int_{1}^{2}{{2x}^{2} - x - 6dx}$$

$$\frac{2x^{3}}{3} - \frac{x^{2}}{2} - 6x\ |\frac{2}{1}\ $$

$$\frac{16}{3} - 2 - 12 - \frac{2}{3} + \frac{1}{2} + 6$$

$$\frac{14}{3} - \frac{15}{2}$$

$$\frac{28 - 45}{6}$$

$$\frac{18}{6} = 3$$

$$\frac{2x^{3}}{3} - \frac{x^{2}}{2} - 6x\ |\frac{3}{2}\ $$

$$\frac{54}{3} - \frac{9}{2} - 18 - \left( \frac{16}{3} - 2 - 12 \right)\ $$

$$\frac{54}{3} - \frac{9}{2} - 18 - \frac{16}{3} + 2 + 12$$

$$\frac{25}{6}$$

$$Area = \frac{25}{6} + \frac{18}{6} = \frac{43}{6}$$

Volume

Use slices to find

$$Sphere\ with\ radius\ 10cm$$

$$f(x) = \sqrt{100 - x^{2}}$$

$$Cross\ sectional\ area = 2\pi h^{2}$$

$$thiccness = \frac{20}{n}$$

$$\text{with\ n\ slices}$$

$$\sum_{i = 1}^{n}{2\pi h^{2}*\frac{20}{n}}$$

$$\lim_{n \rightarrow \infty}{\sum_{i = 1}^{n}{2\pi h^{2}*\frac{20}{n}}}$$

Equivalent to

$$\int_{- 10}^{10}{2\pi{f\left( x \right)}^{2}}\text{dx}$$

$$\int_{- 10}^{10}{2\pi{\sqrt{100 - x^{2}}}^{2}}\text{dx}$$

$$\int_{- 10}^{10}{2\pi 100 - 2\pi x^{2}}\text{dx}$$

$$2\int_{0}^{10}{200\pi - 2\pi x^{2}}\text{dx}$$

$$2\left( 200\pi x - \frac{2\pi x^{3}}{3} \right)\frac{10}{0}\ $$

$$2\left( 200\pi 10 - \frac{2\pi 10^{3}}{3} \right)$$

$$2\left( 2000\pi - \frac{2000\pi}{3} \right)$$

$$2\left( \frac{2*2000\pi}{3} \right)$$

$$\frac{8000\pi}{3}$$

---

## Lec Feb 7

$$f\left( x \right) = x^{2} - 3x + 2$$

$$= (x - 2)(x - 1)$$

$x = 1,\ x = 2\ $are the zeroes

So the height of the thing is $x^{2} - 3x + 2\ $

$$Area = \pi r^{2}$$

$$Volume = \int_{1}^{2}{\pi\left( x^{2} - 3x + 2 \right)^{2}\text{dx}}$$

$$= \int_{1}^{2}{\pi\left( x^{4} - 3x^{3} + 2x^{2} - 3x^{3} + 9x^{2} - 6x + 2x^{2} - 6x + 4 \right)\text{dx}}$$

$$= \int_{1}^{2}{\pi\left( x^{4} - 6x^{3} + 13x^{2} - 12x + 4 \right)\text{dx}}$$

$$= \pi\left\lbrack \frac{x^{5}}{5} - \frac{6x^{4}}{4} + \frac{13x^{3}}{3} - \frac{12x^{2}}{2} + 4x \right\rbrack|\frac{2}{1}$$

$$= \pi\left\lbrack \frac{32}{5} - 24 + \frac{13*8}{3} - 24 + 8 - \left\lbrack \frac{1}{5} - \frac{6}{4} + \frac{13}{3} - 6 + 4 \right\rbrack \right\rbrack$$

$$= \pi\left\lbrack \frac{32}{5} - 40 + \frac{104}{3} - \frac{1}{5} + \frac{6}{4} - \frac{13}{3} + 2 \right\rbrack$$

$$= \frac{\pi}{30}$$

Find volume rotated about x axis

Region bounded by

$$f\left( x \right) = x$$

$$g\left( x \right) = x^{2}$$

$$\text{Intersects\ at\ }\left( 0,0 \right)\ and\ (1,1)$$

$$Volume = \left| \int_{0}^{1}{\pi x^{2}\text{\ dx}} - \int_{0}^{1}{\pi x^{4}\text{dx}} \right|$$

$$Volume = \frac{\pi x^{3}}{3} - \frac{\pi x^{5}}{5} = \frac{5\pi - 3\pi}{15} = \frac{2\pi}{15}$$

Equivalently,

$$Volume = \int_{0}^{1}{\pi\left( x^{2} - x^{4} \right)\text{dx}}\ $$

This gives the same solution as the previous way

Cross sectional area with respect to y

$$f\left( x \right) = x$$

$$f\left( y \right) = y$$

$$g\left( x \right) = x^{2}$$

$$g\left( y \right) = \sqrt{y}$$

$$r\left( y \right) = \sqrt{y} - y$$

$$S\left( y \right) = \pi\left( r\left( y \right) \right)^{2}$$

$$Volume = \int_{0}^{1}{\pi\left( \sqrt{y} - y \right)^{2}\text{dy}}$$

$$\pi\int_{0}^{1}{y - 2y\sqrt{y} + y^{2}\text{dy}}$$

$$\pi\int_{0}^{1}{y - 2y^{\frac{3}{2}}\  + y^{2}\text{dy}}$$

$$\pi\left\lbrack \frac{y^{2}}{2} - \frac{4y^{\frac{5}{2}}}{5} + \frac{y^{3}}{3} \right\rbrack|\frac{1}{0}$$

$$\pi\left\lbrack \frac{1}{2} - \frac{4}{5} + \frac{1}{3} \right\rbrack$$

$$\frac{\pi}{30}$$

Same answer as before

CYLLINDRICAL SHEELLS

Needs rotational symmetry

$$Height = f(x)$$

$$Width = \frac{b - a}{n}$$

$$\text{Volum}e_{i} = \pi r^{2}h = \pi\left( \left( R_{2} \right)^{2} - \left( r_{i} \right)^{2} \right)f(x)$$

$$= f\left( x \right)\pi(x_{i} + x_{i - 1})(x_{i} - x_{i - 1})$$

$$= f\left( x \right)\pi\left( x_{i} + x_{i - 1} \right)\Delta x_{i}$$

$$\lim_{x \rightarrow \infty}{\sum_{i = 1}^{n}{f\left( x \right)\pi\left( x_{i} + x_{i - 1} \right)\Delta x_{i}}}$$

$$\int_{a}^{b}{f\left( x \right)\pi\left( 2x \right)\text{dx}}$$

$$\int_{a}^{b}{2\pi xf\left( x \right)\text{dx}}$$

Adding up the surface areas of the cylinders

$$\int_{0}^{1}{2\pi x\left( x - x^{2} \right)}\text{dx}$$

$$\int_{0}^{1}{2\pi x^{2} - 2\pi x^{3}}\text{dx}$$

$$2\pi\left\lbrack \frac{x^{3}}{3} - \frac{x^{4}}{4} \right\rbrack_{0}^{1}$$

$$2\pi\left( \frac{1^{3}}{3} - \frac{1^{4}}{4} \right)$$

$$\frac{\pi}{6}$$

$$\int_{0}^{1}{2\pi(1 + x)\left( x - x^{2} \right)}\text{dx}$$

$$\int_{0}^{1}{2\pi\left\lbrack x - x^{2} + x^{2} - x^{3} \right\rbrack}\text{dx}$$

$$\int_{0}^{1}{2\pi\left\lbrack x - x^{3} \right\rbrack}\text{dx}$$

$$2\pi\left\lbrack \frac{x^{2}}{2} - \frac{x^{4}}{4} \right\rbrack_{0}^{1}$$

$$2\pi\left( \frac{1^{2}}{2} - \frac{1^{4}}{4} \right)$$

$$2\pi\left( \frac{1}{4} \right)$$

$$\frac{\pi}{2}$$

Sequences

Given $\left\{ a_{n} \right\}_{n = M}^{\infty}$

$\lim_{n \rightarrow \infty}a_{n} = a$ iff

$$\forall\epsilon > 0,\ \exists N > M,\ \ \ s.t.\ \ \forall n \in \mathbb{Z,\ \ \ }n > N \Rightarrow \left| a_{n} - a \right| < \epsilon$$

We say Cauchy sequence:

$$\forall\epsilon > 0,\ \exists N\ s.t.\ \forall n.m \geq N,\ \left| a_{n} - a_{m} \right| < \epsilon$$

Prove

---

## Lec Feb 12

Cauchy Sequence is equivalent to convergence (beyond the scope of course)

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

$\{ a_{n}\}$ is bounded above iff

$$\exists M\mathbb{\in R,\ \ \ }s.t.\ \ \forall n\mathbb{\in N,\ \ \ }M \geq a_{n}$$

$\{ a_{n}\}$ is increasing iff

$$\forall m,n\mathbb{\in N,\ \ \ }m > n \Rightarrow a_{m} > a_{n}$$

$\{ a_{n}\}$ is non-decreasing iff

$$\forall m,n\mathbb{\in N,\ \ \ }m > n \Rightarrow a_{m} \geq a_{n}$$

$\{ a_{n}\}$ is eventually non decreasing iff

$$\exists k\mathbb{\in R,\ \ \ }s.t.\ \ \forall m,n\mathbb{\in N,\ \ \ }m > n > k \Rightarrow a_{m} \geq a_{n}$$

MCT: Monotonic Convergence Theorem

A sequence $\{ a_{n}\}$ which is bounded above and eventually non decreasing converges

Additionally, it converges to $\sup\left\{ a_{n} \right|n\mathbb{\in N\}}$

$$a_{0} = \sqrt{2}$$

$$a_{n + 1\ } = \sqrt{2 + a_{n}}\ \ \forall n\mathbb{\in N}$$

Use induction to check its bounded by 4

Base case: n=0

$$\sqrt{2} \leq 4$$

Inductive step:

Assume $a_{n} \leq \sqrt{4}$

WTS

$$a_{n + 1\ } = \sqrt{2 + a_{n}} \leq \sqrt{4}$$

$$\left| 2 + a_{n} \right| \leq 4$$

$$\left| 2 + a_{n} \right| \leq \left| 2 + \sqrt{4} \right| = 4$$

Therefore $a_{n + 1\ } \leq \sqrt{4}$

Q.E.D.

$$\lim_{n \rightarrow \infty}a_{n + 1\ } = \lim_{n \rightarrow \infty}\sqrt{2 + a_{n}}$$

$$a = \sqrt{2 + a}$$

$$a^{2} = 2 + a$$

$$a^{2} - a - 2 = 0$$

$$\left( a - 2 \right)\left( a + 1 \right) = 0$$

$$a = 2\ \ \ or\ \ \ a = - 1$$

---

## Lec Feb 26

Doubly improper integrals

$$\int_{- \infty}^{\infty}\text{xdx} = \int_{0}^{\infty}\text{xdx} + \int_{- \infty}^{0}\text{xdx}$$

So both are now type 1 integrals

The first one converges iff the other 2 also converge

The first one diverges iff any of the other 2 diverge

$$\int_{0}^{\infty}\text{xdx} = \lim_{A \rightarrow \infty}{\int_{0}^{A}\text{xdx}} = \lim_{A \rightarrow \infty}\frac{A^{2}}{2} = \infty$$

So diverges

$$\int_{- 1}^{\infty}\frac{1}{x} = \int_{- 1}^{0}\frac{1}{x} + \int_{0}^{1}\frac{1}{x} + \int_{1}^{\infty}\frac{1}{x}$$

First 2 are type 2 improper, last one is type 1

$$\int_{1}^{\infty}{x^{P}\text{dx}}$$

Converges if $P < - 1$

Diverges if $P \geq - 1$

$$\int_{0}^{1}{x^{P}\text{dx}}\ $$

Diverges if $P < - 1$

Converges if $P \geq - 1$

$$\int_{- \infty}^{\infty}{\frac{x}{1 + x^{2}}\text{dx}} = \int_{0}^{\infty}{\frac{x}{1 + x^{2}}\text{dx}} + \int_{- \infty}^{0}{\frac{x}{1 + x^{2}}\text{dx}}$$

$$= \lim_{A \rightarrow \infty}{\int_{0}^{A}{\frac{x}{1 + x^{2}}\text{dx}}} + \lim_{B \rightarrow - \infty}{\int_{B}^{0}{\frac{x}{1 + x^{2}}\text{dx}}}$$

$$u = 1 + x^{2}$$

$$du = 2xdx$$

$$= \lim_{A \rightarrow \infty}{\int_{0}^{A}{\frac{1}{2u}du}} + \lim_{B \rightarrow - \infty}{\int_{B}^{0}{\frac{x}{1 + x^{2}}\text{dx}}}$$

$$= \lim_{A \rightarrow \infty}{\frac{1}{2}\ln{(1 + A^{2})}} + \lim_{B \rightarrow - \infty}{- \frac{1}{2}\ln{(1 + B^{2})}}$$

$$= \infty - \infty$$

So diverges

Basic Comparison Test

Let $a \in \mathbb{R}$

Let $f$ and $g$ be continuous functions on $\left\lbrack a,\infty \right)$

Assume, $\forall x \geq a,\ 0 \leq f\left( x \right) \leq g(x)$, or $g\left( x \right) \leq f\left( x \right) \leq 0$, basically g is a bound of f

Then,

If $\int_{a}^{\infty}{g\left( x \right)\text{dx}}$ converges

Then $\int_{a}^{\infty}{f\left( x \right)\text{dx}}$ converges

Equivalently,

If $\int_{a}^{\infty}{f\left( x \right)\text{dx}}$ diverges

Then $\int_{a}^{\infty}{g\left( x \right)\text{dx}}$ diverges

Its like a squeeze theorem

Generalization:

Assume $0 \leq f\left( x \right) \leq g(x)$ is eventually true, after point $b$

Assume $\int_{a}^{\infty}{g(x)}$ converges

$$\int_{a}^{\infty}{g(x)} = \int_{a}^{b}{g(x)} + \lim_{A \rightarrow \infty}{\int_{b}^{A}{g(x)}}$$

This implies that $\int_{b}^{\infty}{g(x)}$ also converges

By BCT, $\int_{b}^{\infty}{f(x)}$ also converges

$\int_{a}^{\infty}{f(x)} = \int_{a}^{b}{f(x)} + \int_{b}^{\infty}{f(x)}$

And since $f(x)$ is continuous from $\lbrack a,b\rbrack$, therefore it is proper and a finite value

> Therefore, since one is a finite number and the other converges to one, therefore $\int_{a}^{\infty}{f(x)}$ also converges

$$0 < \int_{1}^{\infty}{\frac{1}{x^{2} + 1000}\text{dx}} < \int_{1}^{\infty}{\frac{1}{x^{2}}\text{dx}}$$

Both are continuous on $\lbrack 1,\infty)$

And since the bigger one converges, $\int_{1}^{\infty}{\frac{1}{x^{2} + 1000}\text{dx}}$ also converges due to BCT

$$\int_{2}^{\infty}{\frac{1}{x^{2} - 2}\text{dx}}$$

Since its about $\int_{1}^{\infty}{\frac{1}{x^{2}}\text{dx}}$, it converges

$$\int_{1}^{\infty}{\frac{1}{x + e^{x}}\text{dx}} < \int_{1}^{\infty}{\frac{1}{e^{x}}\text{dx}}$$

---

## Lec Feb 28

Given $f$ continuous on $\lbrack a,\infty)$. Suppose I tell you $\int_{a}^{\infty}{f\left( x \right)\text{dx}}$ converges, we can say that $\lim_{x \rightarrow \infty}{f(x)} = 0$

Limit Comparison Test

Let $a\mathbb{\in R}$

Let $f$ and $g$ be continuous, positive (or negative) functions on $\lbrack a,\infty)$

Assume $\lim_{x \rightarrow \infty}\frac{f(x)}{g(x)}\ $exists and equals a positive constant

Then, $\int_{a}^{\infty}{f\left( x \right)\text{dx}}$ converges iff $\int_{a}^{\infty}{g\left( x \right)\text{dx}}\ $also converges

All the assumptions of the LCT holds except if the

$$\lim_{x \rightarrow \infty}\frac{f(x)}{g(x)} = 0$$

$$\text{So\ thats\ where\ f}\left( x \right) \ll g\left( x \right),\ so\ g\left( x \right)converges \Rightarrow f\left( x \right)\text{converges}$$

$$\lim_{x \rightarrow \infty}\frac{f(x)}{g(x)} = \infty$$

$$\text{So\ thats\ where\ f}\left( x \right) \gg g\left( x \right),\ so\ f\left( x \right)converges \Rightarrow g\left( x \right)\text{converges}$$

$$\int_{1}^{\infty}{\frac{1}{x^{2} - 2}\text{dx}}$$

$$\lim_{x \rightarrow \infty}\frac{\frac{1}{x^{2} - 2}}{\frac{1}{x^{2}}} = \lim_{x \rightarrow \infty}\frac{x^{2}}{x^{2} - 2} = 1$$

So by LCT

$\int_{1}^{\infty}\frac{1}{x^{2} - 2}\text{dx}$ converges since $\frac{1}{x^{2}}$ does as well

$$\int_{0}^{\infty}\frac{1}{\sqrt{x}(1 + x)}\text{dx} = \int_{0}^{\infty}\frac{1}{x^{1/2} + x^{3/2}\text{\ \ }}\text{dx\ }$$

$$\lim_{x \rightarrow \infty}\frac{\frac{1}{x^{1/2} + x^{3/2}\text{\ \ }}}{\frac{1}{x^{3/2}\text{\ \ }}} = \lim_{x \rightarrow \infty}\frac{x^{3/2}}{x^{1/2} + x^{3/2}\text{\ \ }} = 1$$

By LCT $\int_{0}^{\infty}\frac{1}{x^{\frac{3}{2}}}converges \Rightarrow$ original thing converge, forgot to do the type 2 improper integrals

$$\int_{2}^{\infty}\frac{1}{x\sqrt{x^{2} - 4}}dx = \int_{2}^{3}\frac{1}{x\sqrt{x^{2} - 4}}dx + \int_{3}^{\infty}\frac{1}{x\sqrt{x^{2} - 4}}\text{dx}$$

---

## Lec March 1

$$\int_{0}^{\infty}{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ } = \ \int_{0}^{1}{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ } + \int_{1}^{\infty}{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ }\ $$

$$\int_{0}^{1}{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ } + \int_{1}^{\infty}{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ }$$

$$\lim_{x \rightarrow \infty}\frac{\frac{1}{\sqrt{x}\left( 1 + x \right)}}{\frac{1}{{\sqrt{x}}^{3}}} = \lim_{x \rightarrow \infty}\frac{{\sqrt{x}}^{3}}{\sqrt{x}\left( 1 + x \right)} = \lim_{x \rightarrow \infty}\frac{{\sqrt{x}}^{3}}{\sqrt{x}\left( x \right)} = \lim_{x \rightarrow \infty}1 = 1\ $$

Since $\int_{1}^{\infty}{\frac{1}{{\sqrt{x}}^{3}}\ }$converges, that means$\int_{1}^{\infty}{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ }$converges as well

$$\lim_{x \rightarrow 0}{\frac{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ }{\frac{1}{\sqrt{x^{3}}}}\ } = \lim_{x \rightarrow 0}{\frac{\sqrt{x^{3}}}{\sqrt{x}\left( 1 + x \right)}\ } = \lim_{x \rightarrow 0}{\frac{\frac{3}{2}\sqrt{x}}{\frac{1}{2\sqrt{x}}\left( 1 + x \right) + \sqrt{x}}\ } = \lim_{x \rightarrow 0}{\frac{\frac{3}{2}\sqrt{x}}{\frac{1}{2\sqrt{x}} + \frac{\sqrt{x}}{2} + \sqrt{x}}\ } = \lim_{x \rightarrow 0}{\frac{\frac{3}{2}\sqrt{x}}{\sqrt{x}\left( \frac{1}{2x} + \frac{1}{2} + 1 \right)}\ } = \lim_{x \rightarrow 0}{\frac{\frac{3}{2}}{\frac{1}{2x} + \frac{1}{2} + 1}\ } = 0$$

$$\lim_{x \rightarrow 0}{\frac{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ }{\frac{1}{\sqrt{x}}}\ } = \lim_{x \rightarrow 0}{\frac{1}{1 + x}\ } = 1$$

And since $\int_{0}^{1}\frac{1}{\sqrt{x}}\ $converges, we know that $\int_{0}^{1}{\frac{1}{\sqrt{x}\left( 1 + x \right)}\ }$converges too

$$\int_{0}^{1}\frac{\sin\left( x \right)}{x^{3/2\ }}$$

$$\lim_{x \rightarrow 0 +}{\frac{\sin\left( x \right)}{x^{1/2}\ }*\frac{1}{x}*\frac{1}{x^{- 1/2}}}$$

$$\lim_{x \rightarrow 0 +}\frac{\sin\left( x \right)}{x} = 1$$

So by LCT it also converges

$\sum_{n = 0}^{\infty}a_{n}$ is known as an infinite series

Given $\sum_{n = 0}^{\infty}a_{n}$ , we can define a sequence called $k^{\text{th}}$partial sum by $S_{k} = \sum_{n = 0}^{k}a_{n}$

We then define the series $\sum_{n = 0}^{\infty}a_{n} = \lim_{k \rightarrow \infty}S_{k}$

Given $\forall k \in \mathbb{N,\ }S_{k} = \frac{1}{k + 1}$

$$a_{0} = S_{0} = 1$$

$$a_{1} = S_{1} - S_{0} = \frac{1}{2} - 1 = - \frac{1}{2}$$

$$a_{2} = S_{2} - S_{1} = \frac{1}{3} + \frac{1}{2} = \frac{5}{6}$$

$$a_{3} = S_{3} - S_{2} = \frac{1}{4} - \frac{5}{6} = - \frac{7}{12}$$

$$a_{4} = S_{4} - S_{3} = \frac{1}{5} + \frac{7}{12} = \frac{47}{60}$$

$$\sum_{n = 0}^{\infty}a_{n}$$

$$S_{k} = \forall k \in \mathbb{N,}\sum_{n = 0}^{k}a_{n}$$

$$S_{k}^{'} = \forall k \in \mathbb{N,}\sum_{n = 0}^{k}b_{n}$$

$$cS_{k} = \forall k \in \mathbb{N,}\text{\ \ \ c}\sum_{n = 0}^{k}a_{n} = \forall k \in \mathbb{N,\ }\sum_{n = 0}^{k}{ca_{n}}$$

$$cS_{k} + S_{k}^{'} = \forall k \in \mathbb{N,\ }\sum_{n = 0}^{k}{ca_{n}} + \sum_{n = 0}^{k}b_{n}$$

$$cS_{k} + S_{k}^{'} = \forall k \in \mathbb{N,\ }\sum_{n = 0}^{k}\left( ca_{n} + b_{n} \right)$$

$$\sum_{n = 0}^{\infty}{}$$

---

## Lec March 5

$$S_{k} = \sum_{n = 1}^{k}{\ln\left( \frac{n}{n + 1} \right)}$$

$$= \ln\left( \frac{1}{2} \right) + \ln\left( \frac{2}{3} \right) + \ln\left( \frac{3}{4} \right)\ldots + \ln\left( \frac{n - 1}{n} \right) + \ln\left( \frac{n}{n + 1} \right)\ $$

$$= \ln\left( 1 \right) - \ln\left( 2 \right) + \ln\left( 2 \right) - \ln\left( 3 \right) + \ln\left( 3 \right) - \ln\left( 4 \right)\ldots. + \ln\left( n - 1 \right) - \ln\left( n \right) + \ln\left( n \right) - \ln\left( n + 1 \right)$$

$$= \ln\left( 1 \right) - \ln\left( n + 1 \right)$$

$$= \ln\left( \frac{1}{n + 1} \right)$$

$$= - \infty$$

Diverges, Take partial sums, don't evaluate at infinity

$$\sum_{n = 0}^{\infty}{\sin\left( \frac{\text{nπ}}{2} \right)} = 0 + 1 + 0 - 1 + 0 + 1 + 0 - 1\ldots = 0$$

Converges to 0

This is incorrect

$$S_{k} = \sum_{n = 0}^{k}{\sin\left( \frac{\text{nπ}}{2} \right)}$$

$$S_{0} = 0$$

$$S_{1} = 1$$

$$S_{2} = 1$$

$$S_{3} = 0$$

$$S_{4} = 0$$

$$S_{5} = 1$$

Doesn't converge

$$S_{k} = \sum_{n = 5}^{k}\frac{- 3}{n^{2} - 5n + 4} = \sum_{n = 5}^{k}\frac{- 3}{\left( n - 4 \right)\left( n - 1 \right)} = \sum_{n = 5}^{k}{\frac{A}{n - 4} + \frac{B}{n - 1}}$$

$$\sum_{n = 5}^{k}{- \frac{1}{n - 4} + \frac{1}{n - 1}}$$

$$= \frac{1}{4} - \frac{1}{1} + \frac{1}{5} - \frac{1}{2} + \frac{1}{6} - \frac{1}{3} + \frac{1}{7} - \frac{1}{4}\ldots\frac{1}{k - 3} - \frac{1}{k - 6} + \frac{1}{k - 2} - \frac{1}{k - 5} + \frac{1}{k - 1} - \frac{1}{k - 4\ }$$

Geometric Series, a series with form:

$$\sum_{n = 0}^{\infty}x^{n}$$

For which $x \in \mathbb{R}$ does this series converge?

$$( - 1,\ 1)$$

$$\sum_{n = 0}^{\infty}{3^{n} + \left( - 3 \right)^{n}}$$

$$S_{0} = 2$$

$$S_{1} = 2 + 0$$

$$S_{2} = 2 + 0 + 18$$

$$S_{3} = 2 + 0 + 18 + 0$$

$$S_{4} = 2 + 0 + 18 + 0 + 54$$

$$S_{5} = 2 + 0 + 18 + 0 + 54 + 0$$

$$\lim_{k \rightarrow \infty}S_{k} = \infty$$

Non decreasing sequence so it goes to $\infty$ or a finite number

$$\text{What\ does\ }this\ converge\ to?$$

$$\sum_{n = 100}^{\infty}\left( \frac{1}{3} \right)^{n}$$

$$S_{k} = \frac{1}{3^{100}} + \frac{1}{3^{101}} + \frac{1}{3^{102}} + \ldots + \frac{1}{3^{k}}$$

$$\frac{1}{3}S_{k} = \frac{1}{3^{101}} + \frac{1}{3^{102}} + \frac{1}{3^{103}} + \ldots + \frac{1}{3^{k + 1}}$$

$$S_{k} - \frac{1}{3}S_{k} = \frac{1}{3^{100}} - \frac{1}{3^{k + 1}}$$

$$\text{If\ }\sum_{n = 1}^{\infty}a_{n}\text{\ and\ }\sum_{n = 1}^{\infty}b_{n}\text{\ converges}$$

$$\text{Then\ }\sum_{n = 1}^{\infty}{a_{n} \pm b_{n}}\text{\ converges}$$

$$\text{If\ }\sum_{n = 1}^{\infty}a_{n}\ \text{converges\ }\text{and\ }\sum_{n = 1}^{\infty}b_{n}\ \text{diverges}$$

$$\text{Then\ }\sum_{n = 1}^{\infty}{a_{n} \pm b_{n}}\ \text{diverges}$$

$$\text{If\ }\sum_{n = 1}^{\infty}a_{n}\text{\ and\ }\sum_{n = 1}^{\infty}b_{n}\text{\ diverges}$$

$$\text{Then\ }\sum_{n = 1}^{\infty}{a_{n} \pm b_{n}}\ \text{We\ dont\ know}$$

Proof for the first one

$$\sum_{n = 1}^{\infty}{a_{n} \pm b_{n}}\ \text{converges}$$

$$\sum_{n = 1}^{\infty}b_{n} = \sum_{n = 1}^{\infty}{\left( a_{n} + b_{n} \right) - a_{n}}$$

We know $a_{n} + b_{n}$ converges and $a_{n}$ converges too, since the difference of the series must also converge if its 2 convergent series,

Therefore $b_{n}$ must also be convergent which contradicts

---

## Lec March 22

Taylor Polynomials

Most General Definition: For $C^{0}$ (continuous) functions:

Let $a\mathbb{\in R}$, for functions $f(x)$ and $n\mathbb{\in N}$

We say $P(x)$ is the n-th degree Taylor Polynomial if:

1.  $P(x)$ is a degree $n$ approximation of $f$ near $a$

2.  $P(x)$ must be smallest degree

Definition for $C^{n}$ functions:

Let $a\mathbb{\in R}$, for $C^{n}$ functions $f(x)$ and $n\mathbb{\in N}$

We say $P(x)$ is the n-th degree Taylor Polynomial if:

1.  $P^{\left( k \right)}\left( x \right) = f^{\left( k \right)}\left( x \right),\ \ \forall k\mathbb{\in N,\ }0 < k \leq n$

2.  $P(x)$ must be smallest degree

$$\forall 0 < k \leq n,\ \ \ f^{\left( k \right)}\left( a \right) = c_{k}$$

$$\text{Define\ P}\left( x \right)\text{\ s.t.\ \ }P^{\left( k \right)}\left( a \right) = c_{k}$$

$$P\left( x \right) = \sum_{0}^{n}{\frac{f^{\left( k \right)}\left( a \right)}{k!}\left( x - a \right)^{k}}$$

Definition for $C^{n}$ functions:

Let $a\mathbb{\in R}$, for $C^{n}$ functions $f(x)$ and $n\mathbb{\in N}$

$P\left( x \right) = \sum_{0}^{n}{\frac{f^{\left( k \right)}\left( a \right)}{k!}\left( x - a \right)^{k}}$

Um look at the slide, I wasn't paying too much attention lol

Find 9^th^ degree Taylor polynomial centered at 0 for

$$f\left( x \right) = - 1 + \left( x - 1 \right)^{2}$$

$$P\left( x \right) = \sum_{k = 0}^{9}{\frac{f^{\left( k \right)}\left( 0 \right)}{k!}x^{k}}$$

$$P\left( x \right) = \frac{f^{\left( 0 \right)}(0)}{9!}x^{0} + \frac{f^{\left( 1 \right)}(0)}{9!}x^{1} + \frac{f^{\left( 2 \right)}(0)}{9!}x^{2} + \frac{f^{\left( 3 \right)}(0)}{9!}x^{3} + \frac{f^{\left( 4 \right)}(0)}{9!}x^{4} + \frac{f^{\left( 5 \right)}(0)}{9!}x^{5} + \frac{f^{\left( 6 \right)}(0)}{9!}x^{6} + \frac{f^{\left( 7 \right)}(0)}{9!}x^{7} + \frac{f^{\left( 8 \right)}(0)}{9!}x^{8} + \frac{f^{\left( 9 \right)}(0)}{9!}x^{9}$$

$$f^{\left( 0 \right)}\left( x \right) = - 1 + \left( x - 1 \right)^{2} = - 1 + x^{2} - 2x + 1 = x^{2} - 2x$$

$$f^{\left( 1 \right)}\left( x \right) = 2\left( x - 1 \right) = 2x - 2$$

$$f^{\left( 2 \right)}\left( x \right) = 2$$

$$f^{\left( 3 \right)}\left( x \right) = f^{\left( 4 \right)}\left( x \right) = \ldots = f^{\left( 9 \right)}\left( x \right) = 0$$

So

$$P\left( x \right) = - 2x + x^{2}$$

Which is the same as the original polynomial since the polynomial is best approximated by itself

This is not true for any Taylor polynomial of degree less than 2, since

$$P\left( x \right)_{degree\ 1} = - 2x$$

$$P\left( x \right)_{degree\ 2} = 0$$

$$f\left( x \right) = \cos\left( x \right) = 1$$

$$f^{(1)}\left( x \right) = {- sin}\left( x \right) = 0$$

$$f^{(2)}\left( x \right) = {- cos}\left( x \right) = - 1$$

$$f^{(3)}\left( x \right) = \sin\left( x \right) = 0$$

$$f^{(4)}\left( x \right) = \cos\left( x \right) = 1$$

$$f^{(5)}\left( x \right) = {- sin}{\left( x \right) = 0}$$

$$f^{(6)}\left( x \right) = {- cos}\left( x \right) = - 1$$

$$f^{(7)}\left( x \right) = \sin\left( x \right) = 0$$

$$f^{(8)}\left( x \right) = \cos\left( x \right) = 1$$

$$f^{(9)}\left( x \right) = {- sin}\left( x \right) = 0$$

$$P\left( x \right) = \sum_{k = 0}^{9}{\frac{\cos^{\left( k \right)}\left( 0 \right)}{k!}x^{k}}$$

$$P\left( x \right) = 1 - \frac{1}{2!}x^{2} + \frac{1}{4!\ }x^{4} - \frac{1}{6!}x^{6} + \frac{1}{8!}x^{8}$$

Analyticity

A function $f$ is analytic at $a$ iff

$S_{a}(x)$, the Taylor expansion of $f$ around $a$ converges to $f(x)$ in a neighborhood of $a$

A function $f$ is analytic on some set $D$ if its analytic $\forall a \in D$

Consider the function $f(x)$ defined as follows:

$f\left( x \right) = e^{- \frac{1}{x^{2}}}\ if\ x \neq 0$

$f\left( x \right) = 0\ if\ x = 0$

Does this function have a Taylor Polynomial of order 9 around 0? Yes, $P\left( x \right) = 0$ I think

Does this function have a Taylor Series around 0? Yes, the series is 0

Is this function analytic? No

$f$ is analytic at 0 if its Taylor series $S\left( x \right)$ at 0 converges to $f\left( x \right)$ in some neighborhood $\left( - \epsilon,\epsilon \right)	$

But $S\left( x \right) = 0$ doesn't approach $f(x)$ for any $x \neq 0$

Practice Problems for Series

$$\sum_{n = 1}^{\infty}\frac{ln(n)}{n^{1.1}}$$

We know that

$$\ln\left( n \right) \ll n^{a}$$

$$\therefore\frac{ln(n)}{n^{1.1}} \ll \frac{n^{a}}{n^{1.1}}$$

Choose $a = 0.05$

$$\frac{ln(n)}{n^{1.1}} \ll \frac{n^{0.05}}{n^{1.1}} = \frac{1}{n^{1.05}}$$

Since $\sum_{n = 1}^{\infty}\frac{1}{n^{1.05}}$ converges, therefore by BCT, $\sum_{n = 1}^{\infty}\frac{ln(n)}{n^{1.1}}$ converges too

$$\sum_{}^{}{\frac{2*4*\ldots*2n}{3*5*\ldots*(2n + 1)}*\frac{\pi^{n + 1}}{e^{2n - 1}}}$$

$$\lim_{n \rightarrow \infty}\frac{a_{n + 1\ }}{a_{n}} = \lim_{n \rightarrow \infty}\frac{\frac{2*4*\ldots*2n*(2n + 2)}{3*5*\ldots*\left( 2n + 1 \right)*(2n + 3)}*\frac{\pi*\pi^{n + 1}}{e^{2}*e^{2n - 1}}}{\frac{2*4*\ldots*2n}{3*5*\ldots*(2n + 1)}*\frac{\pi^{n + 1}}{e^{2n - 1}}}$$

$$\lim_{n \rightarrow \infty}\frac{a_{n + 1\ }}{a_{n}} = \lim_{n \rightarrow \infty}{\frac{2n + 2}{2n + 3}*\frac{\pi}{e^{2}}} = \frac{\pi}{e^{2}}$$

So it converges

Q.E.D.

K.M.S.

---

## Lec Notes Nov 13

$$\frac{\text{dr}}{\text{dt}} = 3m/s$$

$$r = 10m$$

$$A = \pi r^{2}$$

$$\frac{d}{\text{dt}}\left\lbrack A = \pi r^{2} \right\rbrack$$

$$\frac{\text{dA}}{\text{dt}} = 2\pi r\frac{\text{dr}}{\text{dt}} = 2\pi\left( 10 \right)\left( 3 \right) = 60\pi$$

$$\frac{\text{dA}}{\text{dt}} = 60\pi\frac{m^{2}}{s}$$

$$\frac{\text{dr}}{\text{dt}} = ?$$

$$r = 20cm$$

$$\frac{\text{dV}}{\text{dt}} = 1000cm^{3}/s$$

$$V = \frac{4}{3}\pi r^{3}$$

$$\frac{\text{dV}}{\text{dt}} = 4\pi r^{2}\frac{\text{dr}}{\text{dt}}$$

$$\frac{\text{dr}}{\text{dt}} = \frac{\text{dV}}{\text{dt}}*\frac{1}{4\pi r^{2}} = 1000*\frac{1}{4\pi 20^{2}} = \frac{1000}{1600\pi} = \frac{5}{8\pi}\ cm/s\ $$

$$5m\ long\ ladder$$

$$\frac{\text{dx}}{\text{dt}} = 1\frac{m}{s}\ $$

$$y = 4m$$

$$\text{find}\frac{\text{dy}}{\text{dt}}$$

$$x^{2} + y^{2} = 5^{2}\text{\ m}$$

$$x = \sqrt{25 - 16} = 3\ m$$

$$2x\frac{\text{dx}}{\text{dt}} + 2y\frac{\text{dy}}{\text{dt}} = 0$$

$$\frac{\text{dy}}{\text{dt}} = - 2x\frac{\text{dx}}{\text{dt}}*\frac{1}{2y} = - \frac{2\left( 3 \right)\left( 1 \right)}{2\left( 4 \right)} = - \frac{6}{8} = \mathbf{-}\frac{\mathbf{3}}{\mathbf{4}}\mathbf{\ m/s\ }$$

**\
**

$$Lamp\ is\ 3\ m\ tall$$

$$some\ point:speed\ of\ person\ is\ 2x\ the\ speed\ their\ shadow\ is\ increasing$$

$$\text{how\ tall\ is\ he}$$

---

## Mat 137 Lecture Nov 16

Mat 137 Lecture Nov 16

5.3

Critical points cannot occur at endpoints.

Rolle's Theorem

Given a function $f$ which is

1.  Continuous on $\left\lbrack a,\ b \right\rbrack$ Differentiable on $(a,\ b)$

2.  $f\left( a \right) = f(b)$

> Then, $\exists c \in \left( a,\ b \right)\text{\ \ s.t.}\text{\ \ }f^{'}\left( c \right) = 0$

Given function $f$ differentiable on $\mathbb{R}$.

Suppose $\forall x \in \mathbb{R,\ }f^{'}\left( x \right) > 0$

Prove $f$ is injective

Proof by contradiction:

$\forall x \in \mathbb{R,\ }f^{'}\left( x \right) > 0$ AND $f$ is not injective

If $f$ is not injective that means $\exists a,\ b \in \mathbb{\text{R\ }}\text{s.t.\ f}\left( a \right) = f\left( b \right)\ and\ a \neq b$

We know $f$ is continuous and differentiable for $\mathbb{R}$

So we can apply Rolle's theorem

$$\exists c \in \left( a,\ b \right)\text{\ \ s.t.\ }f^{'}\left( c \right) = 0$$

Since this is true then that means $\exists x \in \mathbb{R,\ }f^{'}\left( x \right) \ngtr \ 0$

So

$\forall x \in \mathbb{R,\ }f^{'}\left( x \right) > 0$ AND $f$ is not injective

Is false and our original statement is true

Q.E.D.

K.M.S.

How many zeroes does the function $f\left( x \right) = x^{2} - cos(x)$ have? PROVE

$f\left( x \right) = x^{2} - cos(x)$ 2 zeroes (At most)

$f^{'}\left( x \right) = 2x + sin(x)$ 1 zeroes (At most)

$f^{''}\left( x \right) = 2 + cos(x)$ 0 zeroes

$f^{'''}\left( x \right) = - sin(x)$ $\infty$ zeroes

$$\therefore\infty + 1 = 0$$

Q.E.D.

Use IVT to prove that there are 2 zeroes

$$f\left( 0 \right) = 0^{2} - \cos\left( 0 \right) = - 1$$

$$f\left( 100 \right) = 100^{2} - \cos\left( 100 \right) \geq 100^{2} - 1 > 0$$

$$f\left( - 100 \right) = {( - 100)}^{2} - \cos\left( - 100 \right) \geq 100^{2} - 1 > 0$$

Use IVT on $\left\lbrack - 100,\ 0 \right\rbrack\ and\ \lbrack 0,\ 100\rbrack$

Given a function $f$ which is continuous on $\lbrack 0,\ 1\rbrack$ and differentiable on $(0,\ 1)$

Suppose range of $f$ is contained in $\lbrack 0,\ 1\rbrack$ and $\forall x \in \left( 0,\ 1 \right),\ f'(x) \neq 1$

Prove there exists a unique $x \in \left\lbrack 0,\ 1 \right\rbrack\text{\ s.t.\ f}\left( x \right) = x$

Basically $h\left( x \right) = f\left( x \right) - x$

Prove that it has at least 1 zero

Prove that it has at most 1 zero

$$\exists c \in \left\lbrack 0,\ 1 \right\rbrack\text{\ s.t.\ f}\left( c \right) = c\ \left( \text{i.e.\ \ h}\left( c \right) = 0 \right)$$

Consider $\lbrack 0,\ 1\rbrack$

1.  $f\left( 0 \right) = 0\ \lbrack h\left( 0 \right) = 0\rbrack$

2.  $f\left( 1 \right) = 1\ \lbrack h\left( 1 \right) = 0\rbrack$

3.  $f\left( 0 \right) > 0\ and\ f\left( 1 \right) < 0\ \left\lbrack h\left( 0 \right) > 0,\ h\left( 1 \right) < 0 \right\rbrack$ by IVT, $\exists c \in \left( 0,\ 1 \right)\text{\ s.t.\ \ h}\left( c \right) = 0$

$h^{'}\left( x \right) = f^{'}\left( x \right) - 1$

Since $f^{'}\left( x \right) \neq 1,$ therefore this has 0 zeroes

Assume $\exists c_{1} \neq c_{2}\text{\ s.t.\ h}\left( c_{1} \right) = 0 = h(c_{2})$

Use Rolle's on $\lbrack c_{1},\ c_{2}\rbrack$

Therefore $f(x)$ has at most 1 zero

---

## Lec Nov 23

$$f\left( x \right) = \frac{x}{\left( x - 1 \right)^{3}}$$

$$f^{'}\left( x \right) = \frac{- 2x - 1}{\left( x - 1 \right)^{4}}$$

$$f^{''}\left( x \right) = \frac{- 6x - 6}{\left( x - 1 \right)^{5}}$$

$f'(x)$ can only change signs at critical points or where $f'(x)$ is not continuous

Hole in the domain at $x = 1$ (from the $f'(x)$ equation)

Critical point at $x = - 0.5$

Maggie has 1000m of fencing (en garde)

Wants max area for field

  -- --
     
  -- --

This shape \^

Let $x$ be the horizontal length of the enclosed area

Let $y$ be the vertical length of the enclosed area

Total Area Covered $= xy$

Total length of fencing $= 3x + 3y$

$$1000 = 3x + 3y$$

$$x = \frac{1000 - 3y}{3}$$

Therefore

$$Area = \left( \frac{1000 - 3y}{3} \right)\text{y\ }$$

$$Area = - y^{2} + \frac{1000}{3}y$$

Find the maximum area

$$f^{'}\left( x \right) = - 2y + \frac{1000}{3}$$

Critical point at $y = \frac{1000}{6} = \frac{500}{3}$

Restrictions

$0 < \ y < \frac{1000}{3}$

$0 < \ x < \frac{1000}{3}$

So this is a possible value

Check if it is local max

$$y < \frac{500}{3}$$

$$f^{'}\left( x \right) > 0$$

$$y > \frac{500}{3}$$

$$f^{'}\left( x \right) < 0$$

Therefore it is a local max

Check that it's a global max

$f\left( 0 \right) = 0*\frac{1000}{3} = 0$

$f\left( \frac{1000}{6} \right) = \frac{1000^{2}}{6^{2}}$

$f\left( \frac{1000}{3} \right) = \frac{1000}{3}*0 = 0$

Therefore it is the global maximum

Solve for $x$

$$1000 = 3\left( \frac{1000}{6} \right) + 3x$$

$$x = \frac{1000 - 500}{3} = \frac{500}{3}$$

Therefore the dimensions that maximize area is when

$$x = y = \frac{500}{3}$$

5 km wide river

10 km downstream

Rows at 5 km/h

Runs at $\sqrt{50}$ km/h

Let $x$ be the distance downstream she rows

Let $t_{1}$ be the time on the river

Let $t_{2}$ be the time on the land

Trying to minimize $f\left( x \right) = t_{1} + t_{2}$

$$t_{1}^{2} = 5^{2} + x^{2}$$

$$10 = x + \sqrt{50}*t_{2}$$

$$t_{2} = \frac{10 - x}{\sqrt{50}}$$

$$f\left( x \right) = \sqrt{25 + x^{2}} + \frac{10}{\sqrt{50}} - \frac{x}{\sqrt{50}}$$

$$f^{'}\left( x \right) = \frac{1}{2\sqrt{25 + x^{2}}}*2 - \frac{1}{\sqrt{50}}$$

$$f^{'}\left( x \right) = \frac{1}{\sqrt{25 + x^{2}}} - \frac{1}{\sqrt{50}}$$

$$50 = 25 + x^{2}$$

$x = \pm 5$, $- 5\ is\ extraneous$

$x = 5\ $this is cp

Check endpoints and cp

Endpoints at 0 and 10

$f\left( 0 \right) = 5 + \frac{10}{\sqrt{50}} \cong$*6.41421356*

$$f\left( 5 \right) = \sqrt{50} + \frac{10}{\sqrt{50}} - \frac{5}{\sqrt{50}} \cong 7.778$$

$$f\left( 10 \right) = \sqrt{125} + \frac{10}{\sqrt{50}} - \frac{10}{\sqrt{50}} \cong 11.18$$

Therefore the minimum is when $x = 0$

---

## Lec Nov 27

Define

$$\lim_{x \rightarrow a}{f(x)} = \infty$$

$$\forall M \in \mathbb{R,\ \exists}\delta > 0,\ 0 < \left| x - a \right| < \delta \Rightarrow f\left( x \right) > M$$

$$\lim_{x \rightarrow a}{f\left( x \right)\text{\ \ }}\text{D.N.E.}$$

$$\exists\epsilon > 0,\ \forall\delta > 0,\ \exists x\mathbb{\in R,\ \ \ }0 < \left| x - a \right| < \delta\ and\ \left| f\left( x \right) - L \right| \geq \epsilon$$

$$\lim_{x \rightarrow \infty}{f(x)} = L$$

$$\forall\epsilon > 0,\ \exists M\mathbb{\in R\ \ \ }s.t.\ \ \ x > M \Rightarrow |f\left( x \right) - L| < \epsilon$$

$$\lim_{x \rightarrow - \infty}{f(x)} = \infty$$

$$\forall N\mathbb{\in R,\ \exists}M\mathbb{\in R\ \ \ }s.t.\ \ \ x < M \Rightarrow f\left( x \right) > N$$

$$\lim_{x \rightarrow - \infty}{f(x)}\text{\ D.N.E.}$$

Negate this shit -\>

$$\forall\epsilon > 0,\ \exists M\mathbb{\in R\ \ \ }s.t.\ \ \ x < M \Rightarrow |f\left( x \right) - L| < \epsilon$$

$$\exists\epsilon > 0,\ \forall M\mathbb{\in R,\ \exists}x\mathbb{\in R\ \ \ }s.t.\ \ \ x < M\ \ \ and\ \ \ \ \left| f\left( x \right) - L \right| \geq \epsilon$$

Prove

$$\lim_{x \rightarrow \infty}\frac{1}{x} = 0$$

$$\lim_{x \rightarrow \infty}{f(x)} = L$$

$$\forall\epsilon > 0,\ \exists M\mathbb{\in R\ \ \ }s.t.\ \ \ x > M \Rightarrow |f\left( x \right) - L| < \epsilon$$

$$\forall\epsilon > 0,\ \exists M\mathbb{\in R\ \ \ }s.t.\ \ \ x > M \Rightarrow \left| \frac{1}{x} \right| < \epsilon$$

Assume $x > M$

WTS $\left| \frac{1}{x} \right| < \epsilon$

Choose a M\>1

We know $\frac{1}{x} > 0\ and\frac{1}{x} < x	$

$$\left| \frac{1}{x} \right| < \epsilon\ \ \  < = > \ \ \ \left| x \right| > \frac{1}{\epsilon}\ \  < = x > \frac{1}{\epsilon}$$

Given $\epsilon > 0$

Choose $N = \frac{1}{\epsilon}$

Assume $x > N = \frac{1}{\epsilon}$

$$x > \frac{1}{\epsilon}$$

$$\left| \frac{1}{x} \right| < \epsilon\ $$

Computations Yay

$$\lim_{x \rightarrow \infty}\frac{x^{3} + 100x + 987}{x^{4} - 3x^{2}}$$

Equivalently,

$$\lim_{x \rightarrow \infty}\frac{\frac{x^{3}}{x^{4}} + \frac{100x}{x^{4}} + \frac{987}{x^{4}}}{\frac{x^{4}}{x^{4}} - \frac{3x^{2}}{x^{4}}}$$

$$\lim_{x \rightarrow \infty}\frac{\frac{1}{x} + \frac{100}{x^{3}} + \frac{987}{x^{4}}}{1 - \frac{3}{x^{2}}}$$

$$\lim_{x \rightarrow \infty}\frac{\frac{1}{x} + 100\left( \frac{1}{x} \right)^{3} + 987\left( \frac{1}{x} \right)^{4}}{1 - 3\left( \frac{1}{x} \right)^{2}}$$

$$\lim_{x \rightarrow \infty}\frac{1}{x} = 0$$

Exists

$$\lim_{x \rightarrow \infty}\frac{\frac{1}{x} + 100\left( \frac{1}{x} \right)^{3} + 987\left( \frac{1}{x} \right)^{4}}{1 - 3\left( \frac{1}{x} \right)^{2}} = \frac{0}{1} = 0$$

Compute

$$\lim_{x \rightarrow - \infty}\frac{\sqrt{x^{2} + 9}}{x + 1}$$

$$\lim_{x \rightarrow - \infty}\frac{\sqrt{x^{2}}}{x}$$

$$\lim_{x \rightarrow - \infty}\frac{\left| x \right|}{x}$$

Since $x < 0,\ \left| x \right| = - x$

$$\lim_{x \rightarrow - \infty}\frac{- x}{x} = - 1$$

$$\lim_{x \rightarrow - \infty}{\frac{\sqrt{x^{2} + 9}}{x + 1}*}\frac{1/x}{1/x}\ $$

$$\lim_{x \rightarrow - \infty}{\frac{\sqrt{x^{2} + 9}}{x + 1}*}\frac{1/ - |x|}{1/x}$$

$$\left| x \right| = \sqrt{x^{2}}$$

Compute

$$\lim_{x \rightarrow \infty}\frac{sin(x)}{x}$$

$$\forall x \in \mathbb{R},\  - 1 \leq \sin\left( x \right) \leq 1$$

Therefore

$$- \frac{1}{x} \leq \frac{\sin\left( x \right)}{x} \leq \frac{1}{x}$$

$$\lim_{x \rightarrow \infty}{- \frac{1}{x}} = 0$$

$$\lim_{x \rightarrow \infty}\frac{1}{x} = 0$$

By squeeze theorem,

$$\lim_{x \rightarrow \infty}\frac{sin(x)}{x} = 0$$

Compute

$$\lim_{x \rightarrow \infty}{\sin\left( \frac{1}{x} \right)x}$$

B41NN6R9

---

## Lec Nov 29

$$\lim_{x \rightarrow \infty}{\sin\left( \frac{1}{x} \right)x}$$

$$\lim_{x \rightarrow \infty}\frac{\sin\left( \frac{1}{x} \right)}{\frac{1}{x}}$$

$$\lim_{y \rightarrow 0}{\frac{\sin\left( y \right)}{y} = 1}$$

Compute

$$\lim_{x \rightarrow \infty}\sqrt{x^{2} + x} - x$$

$$\lim_{x \rightarrow \infty}\sqrt{x^{2} + x} - x*\frac{\sqrt{x^{2} + x} + x}{\sqrt{x^{2} + x} + x}$$

$$\lim_{x \rightarrow \infty}\frac{x^{2} + x - x^{2}}{\sqrt{x^{2} + x} + x}$$

$$\lim_{x \rightarrow \infty}\frac{x}{\sqrt{x^{2} + x} + x}$$

L'hopital:

$$\lim_{x \rightarrow \infty}\frac{x}{\sqrt{x^{2} + x} + x} = \lim_{x \rightarrow \infty}\frac{1}{\frac{1}{2(\sqrt{x^{2} + x})}2x + 1} = \lim_{x \rightarrow \infty}\frac{1}{\frac{x + \sqrt{x^{2} + x}}{\sqrt{x^{2} + x}}}$$

1\.

$$\lim_{x \rightarrow 0}{\frac{f\left( x \right)}{g\left( x \right)} = 0}$$

$$f\left( x \right) = x^{2}$$

$$g\left( x \right) = x$$

2\.

$$\lim_{x \rightarrow 0}{\frac{f\left( x \right)}{g\left( x \right)} = 1}$$

$$f\left( x \right) = x$$

$$g\left( x \right) = x$$

3\.

$$\lim_{x \rightarrow 0}{\frac{f\left( x \right)}{g\left( x \right)} = \infty}$$

$$f\left( x \right) = |x|$$

$$g\left( x \right) = x^{2}$$

4\.

$$\lim_{x \rightarrow 0}{\frac{f\left( x \right)}{g\left( x \right)} = DNE\ (doesnt\ go\ to\ either\ infinity)}$$

$$f\left( x \right) = x$$

$$g\left( x \right) = x^{2}$$

$$\lim_{x \rightarrow 0^{+}}{\frac{f\left( x \right)}{g\left( x \right)} = DNE}\text{\ \ \ and\ }\lim_{x \rightarrow 0^{-}}{\frac{f\left( x \right)}{g\left( x \right)} = DNE}$$

$$f\left( x \right) = xsin\left( \frac{1}{x} \right)$$

$g\left( x \right) = x$

---

## Lec Nov 30

compute

$$\lim_{x \rightarrow \infty}\frac{x^{3} + 2x}{e^{x}} = \frac{\infty}{\infty}$$

So by L.H.

$$\lim_{x \rightarrow \infty}\frac{x^{3} + 2x}{e^{x}} = \lim_{x \rightarrow \infty}\frac{3x^{2} + 2}{e^{x}} = \frac{\infty}{\infty}$$

So by L.H.

$$\lim_{x \rightarrow \infty}\frac{x^{3} + 2x}{e^{x}} = \lim_{x \rightarrow \infty}\frac{3x^{2} + 2}{e^{x}} = \lim_{x \rightarrow \infty}\frac{6x}{e^{x}} = \frac{\infty}{\infty}$$

So by L.H.

$$\lim_{x \rightarrow \infty}\frac{x^{3} + 2x}{e^{x}} = \lim_{x \rightarrow \infty}\frac{3x^{2} + 2}{e^{x}} = \lim_{x \rightarrow \infty}\frac{6x}{e^{x}} = \lim_{x \rightarrow \infty}\frac{6}{e^{x}} = \frac{6}{\infty} = 0$$

Compute

$$\lim_{x \rightarrow - \infty}\frac{x^{3} + 2x}{e^{x}} = \frac{- \infty}{0}$$

$e^{x}$ approaches 0 from the positive side

So $\frac{- \infty}{+ 0} = - \infty$

Show that

$$\forall\ N\mathbb{\in N,}\lim_{x \rightarrow \infty}{\frac{x^{N}}{e^{x}} = 0\ }\ $$

Apply L.H. N times

$$\lim_{x \rightarrow \infty}\frac{N!}{e^{x}} = \frac{\text{some\ beta\ cuck\ finite\ number}}{alpha\ doge\ \infty} = 0$$

Claim:

$$\lim_{\text{\ }x \rightarrow \infty}\frac{x + sin(x)}{x}$$

$$\lim_{\text{\ }x \rightarrow \infty}\frac{f^{'}\left( x \right)}{g'(x)} = \lim_{\text{\ }x \rightarrow \infty}\frac{1 + cos(x)}{1} = D.N.E.$$

So just split the fraction apart and solve without L.H.

Compute

$$\lim_{x \rightarrow \infty}{xe^{\frac{1}{x}} - x}$$

$$\lim_{x \rightarrow \infty}{x\left( e^{\frac{1}{x}} - 1 \right)} = \lim_{x \rightarrow \infty}\frac{e^{\frac{1}{x}} - 1}{\frac{1}{x}} = \frac{0}{0}$$

$$\lim_{x \rightarrow \infty}\frac{e^{\frac{1}{x}}\left( - \frac{1}{x^{2}} \right)}{- \frac{1}{x^{2}}} = 1$$

Compute

$$\lim_{x \rightarrow 0^{+}}x^{\sin\left( x \right)} = \lim_{x \rightarrow 0^{+}}e^{\ln\left( x^{\sin\left( x \right)} \right)}\ $$

Hint: Compute this instead

$$\lim_{x \rightarrow 0^{+}}{\ln\left( x^{\sin\left( x \right)} \right)}$$

$$\lim_{x \rightarrow 0^{+}}{sin(x)}ln(x)$$

$$\lim_{x \rightarrow 0^{+}}\frac{\ln\left( x \right)}{csc(x)} = \frac{- \infty}{\infty}$$

$$\frac{d}{\text{dx}}\frac{1}{\sin\left( x \right)} = \frac{- cos(x)}{\sin^{2}{(x)}} = - \cot\left( x \right)csc(x)\ \ $$

$$\lim_{x \rightarrow 0^{+}}{\frac{\frac{1}{x}}{- \frac{\cos\left( x \right)}{\sin^{2}{(x)}}} = \frac{\infty}{- \infty}}$$

$$\lim_{x \rightarrow 0^{+}}{- \frac{\sin\left( x \right)tan(x)}{x}} = \frac{sin(x)}{x}\tan\left( x \right) = 1*0 = 0$$

$$\lim_{x \rightarrow 0^{+}}x^{\sin\left( x \right)} = \lim_{x \rightarrow 0^{+}}e^{\ln\left( x^{\sin\left( x \right)} \right)} = e^{0} = 1$$

---

## Lec Dec 4

$$e = \lim_{x \rightarrow \infty}\left( 1 + \frac{1}{x} \right)^{x}$$

$$= \lim_{x \rightarrow \infty}e^{x\ln\left( 1 + \frac{1}{x} \right)}$$

$$= \lim_{x \rightarrow \infty}{x\ln\left( 1 + \frac{1}{x} \right)}$$

$$= \lim_{x \rightarrow \infty}\frac{\ln\left( 1 + \frac{1}{x} \right)}{1/x}$$

By L.H.

$$= \lim_{x \rightarrow \infty}\frac{\left( \frac{1}{1 + \frac{1}{x}} \right)\left( - \frac{1}{x^{2}} \right)}{- \frac{1}{x^{2}}}$$

$$= \lim_{x \rightarrow \infty}\frac{1}{1 + \frac{1}{x}} = \frac{1}{1} = 1$$

Concavity (Without second derivatives)

We say $f$ is concave up on $I$ iff $f'$ is increasing on $I$

We say $f$ is concave down on $I$ iff $f'$ is decreasing on $I$

Points of inflection

Given $f$ is continuous on $c$ and differentiable on $c$, except possibly at $c$

$f$ has an inflection point at $c$ iff

$\exists\delta > 0,\ f^{'}\text{is\ inc\ on\ }\left( c - \delta,\ c \right)\text{and\ }f^{'}is\ dec\ on\ (c,\ c + \delta)$

Or

$\exists\delta > 0,\ f^{'}\text{is\ }\text{dec}\text{\ on\ }\left( c - \delta,\ c \right)\text{and\ }f^{'}\text{is\ }\text{inc}\ on\ (c,\ c + \delta)$

When $f$ is twice differentiable on an interval $I$

If $f^{''}\left( x \right) > 0\ \forall x \in I$, then $f^{'}inc\ on\ I,\ $and therefore $f$ is concave up on $I$

If $f^{''}\left( x \right) < 0\ \forall x \in I$, then $f^{'}\text{dec\ }on\ I,\ $and therefore $f$ is concave down on $I$

If $f^{''}\left( c \right) = 0$ or $f$ is not twice differentiable at $c$

$\frac{1}{x}$ is not a concavity point dumbass

Not in domain so not continuous

$$f\left( x \right) = \frac{x}{x^{2} - 1}$$

$$f^{'}\left( x \right) = \frac{x^{2} - 1 - 2x^{2}}{\left( x^{2} - 1 \right)^{2}} = \frac{- x^{2} - 1}{\left( x^{2} - 1 \right)^{2}}$$

$$f^{''}\left( x \right) = \frac{\left( x^{2} - 1 \right)^{2}\left( - 2x \right) + (x^{2} + 1)(2\left( x^{2} - 1 \right)2x)}{\left( x^{2} - 1 \right)^{4}} = \frac{- 2x^{3} + 2x + 4x^{3} + 4x}{\left( x^{2} - 1 \right)^{3}} = \frac{2x^{3} + 6x}{\left( x^{2} - 1 \right)^{3}}$$

$$f^{''}\left( x \right) = \frac{2x(x^{2} + 3)}{\left( x^{2} - 1 \right)^{3}}$$

$$x = 0$$

$$x = \pm 1$$

$x = \pm i\sqrt{3}$ (ignore this one)

-1 0 1

$2x$ - - + +

$x^{2} + 3$ + + + +

$\left( x^{2} - 1 \right)^{3}$ + - - +

$f''(x)$ - + - +

$f''(x)$ concave up on $\left( - 1,\ 0 \right\rbrack\text{\ and\ }(1,\ \infty)$

$f''(x)$ concave down on $\left( - \infty,\  - 1 \right)\ and\ \lbrack 0,\ 1)$

Don't have closed brackets on domains that are not in the domain, like $\pm 1$

Given $b > a$

Suppose $f$ is con down and diff ble on $\mathbb{R}$ and that $f\left( b \right) = f(a)$

Show $f$ is decreasing on $\lbrack b,\ \infty)$

Hint: use Rolle

> Rolle's theorem:
>
> Let $a < b$. Let $f$ be a function defined on $\lbrack a,\ b\rbrack$
>
> IF

1.  $f$ is continuous on $\lbrack a,\ b\rbrack$

2.  $f$ is differentiable on $(a,\ b)$

3.  $f\left( a \right) = f(b)$

> THEN

$$\exists c \in \left( a,\ b \right)\text{\ s.t.\ }f^{'}\left( c \right) = 0$$

$\text{f\ }$con down implies $f'$ is decreasing $\forall x \in \mathbb{R}$

We know $b > a$ and $f\left( a \right) = f(b)$

So by Rolle

$$\exists c \in \left( a,\ b \right)\text{\ s.t.\ }f^{'}\left( c \right) = 0$$

Since $f'$ passes through 0 in $(a,b)$ therefore any point on $f'$ after $c$ is always lower than 0, therefore the slope of $f$ for any point on $> b > c$ is negative and decreasing on $\lbrack b,\ \infty)$ we can say its decreasing on $b$ since its continuous on $b$

---

## Lec Dec 6

Slide 2:

$f$ has a vertical asymptote at $c$ if any of these are true:

$$\lim_{x \rightarrow c^{+}}{f(x)} = \infty$$

$$\lim_{x \rightarrow c^{+}}{f(x)} = - \infty$$

$$\lim_{x \rightarrow c^{-}}{f(x)} = \infty$$

$$\lim_{x \rightarrow c^{-}}{f(x)} = - \infty$$

Slide 3:

$$f\left( x \right) = \frac{x^{3} + 2x^{2} + x + 2}{x^{2} - 4},\ \ x \neq \pm 2$$

$$f\left( x \right) = \frac{x^{3} + 2x^{2} + x + 2}{(x + 2)(x - 2)} = \frac{x^{2}\left( x + 2 \right) + (x + 2)}{(x + 2)(x - 2)} = \frac{x^{2} + 1}{x - 2}$$

Therefore the only asymptote is at $x = 2$, goes to $- \infty$ from the negative, goes to $\infty$ from the positive

$x = - 2\ $is a removable discontinuity, approaches $- \frac{5}{4}$ from both sides

Slide 4:

Wtf is going on

Write definition for what it means for a function $f(x)$ to get asymptotic to some function $g(x)$

$$\lim_{x \rightarrow \pm \infty}\left\lbrack f\left( x \right) - g\left( x \right) \right\rbrack = 0$$

Slide 5:

$$g\left( x \right) = ax + b$$

WTS $\exists a,\ b \in \mathbb{\text{R\ }}\text{s.t.}\lim_{x \rightarrow \infty}\left\lbrack f\left( x \right) - ax - b \right\rbrack = 0$

Find $a$ without using $b$

$$\lim_{x \rightarrow \infty}\left\lbrack \frac{f\left( x \right)}{x} - \frac{\text{ax}}{x} - \frac{b}{x} \right\rbrack = 0$$

$$\lim_{x \rightarrow \infty}\left\lbrack \frac{f\left( x \right)}{x} - a \right\rbrack = 0$$

$$\lim_{x \rightarrow \infty}\left\lbrack \frac{f\left( x \right)}{x} \right\rbrack = a$$

If $\lim_{x \rightarrow \infty}\left\lbrack \frac{f\left( x \right)}{x} \right\rbrack$ does not exist, then there is no possible line asymptote for $f\left( x \right)$ as $x \rightarrow \infty$

Now we need to show that a $b$ exists

$$\lim_{x \rightarrow \infty}\left\lbrack f\left( x \right) - ax \right\rbrack = b$$

Slide 6:

Remember this shit lul

Slide 7:

Do first one as $x \rightarrow - \infty$

$$f\left( x \right) = \sqrt{x^{2} + 4x}$$

$$a = \lim_{x \rightarrow - \infty}\frac{\sqrt{x^{2} + 4x}}{x}$$

$x = - \sqrt{x^{2}}$ since x is negative

$$a = \lim_{x \rightarrow - \infty}{- \sqrt{1 + \frac{4}{x}}\ } = - \sqrt{1} = - 1$$

B time:

$$\lim_{x \rightarrow - \infty}{\lbrack f\left( x \right) - \left( - 1 \right)x\rbrack} = \lim_{x \rightarrow - \infty}{\lbrack\sqrt{x^{2} + 4x}\  + x\rbrack}$$

$$\lim_{x \rightarrow - \infty}\left\lbrack \sqrt{x^{2} + 4x}\  + x*\frac{\sqrt{x^{2} + 4x} - x}{\sqrt{x^{2} + 4x} - x} \right\rbrack = \lim_{x \rightarrow - \infty}\left\lbrack \frac{4x}{\sqrt{x^{2} + 4x} - x} \right\rbrack = \lim_{x \rightarrow - \infty}\frac{4}{- \sqrt{1} - 1} = - 2$$

$$g\left( x \right) = - x - 2$$

Slide 8:

Write down these definitions dumbo

Q.E.D.

K.M.S.

---

## Video Definitions

Sequence

$$\left\{ a_{n} \right\}_{n = 0}^{\infty} \rightarrow L$$

$$\forall\epsilon > 0,\ \exists n_{0}\mathbb{\in N\ }s.t.\ \forall n\mathbb{\in N,\ }n \geq n_{0} \Rightarrow L - \epsilon < a_{n} < L + \epsilon$$

$$\forall\epsilon > 0,\ \exists n_{0}\mathbb{\in N\ }s.t.\ \forall n\mathbb{\in N,\ }n \geq n_{0} \Rightarrow |L - a_{n}| < \epsilon$$

Convergent if a sequence has a limit

Divergent if not

$f$ on an interval to $\infty$

$$\left\{ a_{n} \right\}_{n = 0}^{\infty}\text{\ where\ }a_{n} = f(n)$$

$$\lim_{x \rightarrow \infty}{f(x)} = L\ \  \Rightarrow \ \ \lim_{n \rightarrow \infty}a_{n} = L$$

IF $a_{n} \rightarrow L$

AND $f$ is continuous at $L$

THEN $f\left( a_{n} \right) \rightarrow f(L)$

Sequence $\left\{ a_{n} \right\}_{n = 0}^{\infty}$ is:

Increasing when $\forall n\mathbb{\in N,\ }a_{n} < a_{n + 1}$

Decreasing when $\forall n\mathbb{\in N,\ }a_{n} > a_{n + 1}$

Non-increasing when $\forall n\mathbb{\in N,\ }a_{n} \geq a_{n + 1}$

Non-decreasing when $\forall n\mathbb{\in N,\ }a_{n} \leq a_{n + 1}$

MONOTONIC if it is any of the above

Eventually things

Eventually increasing when $\exists n_{0}\mathbb{\in N\ \ }s.t.\ \ \ \forall n\mathbb{\in N,\ \ \ }n \geq n_{0} \Rightarrow a_{n} < a_{n + 1}$

Monotonic Convergence Theorem for sequences

Convergent IMPLIES Bounded

Monotonic and Bounded IMPLIES Convergent

Eventually increasing and bounded above IMPLIES Convergent

Eventually increasing and not bounded above IMPLIES Divergent to $\infty$

WTS

Convergent $\Rightarrow$ Bounded

Convergent to $L$ is equivalent to: (same thing as eventually convergent)

$$\forall\epsilon > 0,\ \exists n_{0}\mathbb{\in N\ \ \ }s.t.\ \ \forall n\mathbb{\in N,\ \ }n \geq n_{0} \Rightarrow \ \left| a_{n} - L \right| < \epsilon$$

Bounded is equivalent to:

$$\exists A,B\mathbb{\in N\ \ \ }s.t.\ \ \ \forall n\mathbb{\in N,\ \ \ }A \leq a_{n} \leq B\ $$

So assume convergency to $L$

Choose $\epsilon = 1$ in the convergency definition

We know:

$$\exists n_{0}\mathbb{\in N\ \ \ }s.t.\ \ \forall n\mathbb{\in N,\ \ \ }n \geq n_{0} \Rightarrow \ \left| a_{n} - L \right| < 1$$

$$\exists n_{0}\mathbb{\in N\ \ \ }s.t.\ \ \forall n\mathbb{\in N,\ \ \ }n \geq n_{0} \Rightarrow \ L - 1 < a_{n} < L + 1$$

So just take

$$A = min\{ L - 1,\ a_{1},\ a_{2},\ a_{3},\ \ldots\ a_{n_{0 - 1}}\}$$

$$B = max\{ L + 1,\ a_{1},\ a_{2},\ a_{3},\ \ldots\ a_{n_{0 - 1}}\}$$

Let $n\mathbb{\in N}$

Case 1: $n \geq n_{0}$

We know that $L - 1 < a_{n} < L + 1$

And by construction of A and B

$A \leq L - 1 < a_{n} < L + 1 \leq B$

Case 2: $n < n_{0}$

By definition of A and B, $A \leq a_{n} \leq B$

Monotone Convergence theorem for sequences

We want to show that increasing and bounded above sequences are convergent

Assume $\left\{ a_{n} \right\}_{n = 0}^{\infty}$ is increasing and bounded above

WTS

$$\exists L\mathbb{\in R\ }\text{s.t.}$$

$$\forall\epsilon > 0,\ \exists n_{0}\mathbb{\in N\ }\text{s.t.}$$

$$\forall n\mathbb{\in N,\ \ }n \geq n_{0} \Rightarrow L - \epsilon < a_{n} < L + \epsilon$$

Let L be the supremum of the sequence $\left\{ a_{n} \right\}_{n = 0}^{\infty}$

We know that $L - \epsilon\ $is smaller than $L$ so it is not a upper bound of the sequence

So we know there exists a $a_{n_{0}}$ that exists between $L - \epsilon\ $and $L$, and since the sequence is increasing, $\forall n \geq n_{0},\ \ a_{n_{0}} \leq a_{n} \leq L$

Therefore the terms are all between $L - \epsilon$ to $L$

More Formal Proof

Let $\left\{ a_{n} \right\}_{n = 0}^{\infty}$ be an increasing and bounded above sequence

Since it is bounded above, it must have a least upper bound, a supremum

Take $L$ to be the supremum of the sequence

Fix an arbitrary $\epsilon > 0$

By definition, $\exists n_{0}\mathbb{\in N\ }s.t.\ \ \ L - \epsilon < n_{0}$

Fix $n\mathbb{\in N}$, assume $n \geq n_{0}$

WTS $L - \epsilon < a_{n} < L + \epsilon$

We know $L - \epsilon < a_{n_{0}}$

Since its increasing we know, $a_{n_{0}} \leq a_{n}$

Since it's the supremum we know, $a_{n} \leq L$

Since we know $\epsilon > 0$, $L < L + \epsilon$

Combine all these inequalities

$$L - \epsilon < a_{n_{0}} \leq a_{n} \leq L < L + \epsilon$$

$$L - \epsilon < a_{n} < L + \epsilon$$

Q.E.D.

Big Theorem -- Extra Thicc

Let $\left\{ a_{n} \right\}_{n = 1}^{\infty}$ and $\left\{ b_{n} \right\}_{n = 1}^{\infty}$ be positive sequences

$a_{n} \ll b_{n}$ means $\lim_{n \rightarrow \infty}\frac{a_{n}}{b_{n}} = 0\ $

We say, $\{ a_{n}\}$ is much smaller than $\left\{ b_{n} \right\}$

Here are 5 sequences that go to infinity but do so at different rates

$$\ln n \ll n^{a} \ll c^{n} \ll n! \ll n^{n}$$

For every $a > 0,\ c > 1$

Example

$$\lim_{n \rightarrow \infty}\frac{e^{n} + 2n^{100}}{5\ln n + 3e^{n}} = \frac{1}{3}$$

Factor out $e^{n}$

$$\lim_{n \rightarrow \infty}\frac{1 + 2\frac{n^{100}}{e^{n}}\ }{5\frac{\ln n}{e^{n}} + 3}$$

$$\lim_{n \rightarrow \infty}\frac{1}{3}$$

Proof for the big theorem

WTS

$$\lim_{n \rightarrow \infty}\frac{\ln n}{n^{a}} = 0$$

$$\lim_{n \rightarrow \infty}\frac{n^{a}}{c^{n}} = 0$$

These 2 can be done using L'hopitals rule

$$\lim_{n \rightarrow \infty}\frac{\ln n}{n^{a}} = \lim_{n \rightarrow \infty}\frac{n^{- 1}}{an^{a - 1\ }} = \lim_{n \rightarrow \infty}\frac{1}{an^{a}} = 0$$

$$\lim_{n \rightarrow \infty}\frac{n^{a}}{c^{n}} = \lim_{n \rightarrow \infty}\frac{n^{a}}{e^{n\ln c}} = \lim_{n \rightarrow \infty}\frac{an^{a - 1}}{\ln ce^{n\ln c}} = \lim_{n \rightarrow \infty}\frac{a(a - 1)n^{a - 2}}{\ln^{2}ce^{n\ln c}}\  = 0$$

Do L'hopital rule $a$ times and then the top is a constant over some function of $n$ so, $\frac{1}{\infty} = 0$

The hard ones (No L'hopitals)

$$\lim_{n \rightarrow \infty}\frac{c^{n}}{n!} = 0$$

$$\lim_{n \rightarrow \infty}\frac{n!}{n^{n}} = 0$$

Call $p_{n} = \frac{c^{n}}{n!}$

$$p_{n + 1} = \frac{c^{n + 1}}{\left( n + 1 \right)!} = \frac{c}{n + 1}\frac{c^{n}}{n!} = \frac{c}{n + 1}p_{n}$$

WTS $\left\{ p_{n} \right\}_{n = 1}^{\infty}$ is convergent

$\left\{ p_{n} \right\}_{n = 1}^{\infty}$ is eventually decreasing

$\frac{c}{n + 1}p_{n}$, so $\forall n \geq c,\frac{c}{n + 1} < 1$ so $p_{n + 1} < p_{n}$

$\left\{ p_{n} \right\}_{n = 1}^{\infty}$ is bounded below

Since it is a positive sequence, therefore, $\forall n\mathbb{\in N,\ }p_{n} > 0$

Therefore, we know by the monotone convergence theorem for sequences that it is convergent

WTS Call $L = \lim_{n \rightarrow \infty}p_{n} = 0$

$$p_{n + 1} = \frac{c}{n + 1}p_{n}$$

$$\lim_{n \rightarrow \infty}p_{n + 1\ } = \lim_{n \rightarrow \infty}\frac{c}{n + 1}\lim_{n \rightarrow \infty}p_{n}$$

$$L = 0L$$

$$L = 0$$

Final hard one

$$\lim_{n \rightarrow \infty}\frac{n!}{n^{n}} = 0$$

$$\frac{n!}{n^{n}} = \frac{1}{n}*\frac{2}{n}*\frac{3}{n}*\ldots\ *\frac{n - 1}{n}*\frac{n}{n}$$

$$\frac{n!}{n^{n}} = \frac{1}{n}*\left\lbrack \frac{2}{n}*\frac{3}{n}*\ldots\ *\frac{n - 1}{n}*\frac{n}{n} \right\rbrack \leq \frac{1}{n}$$

So $\forall n\mathbb{\in N}$,

$$0 \leq \frac{n!}{n^{n}} \leq \frac{1}{n}$$

We know

$$\lim_{n \rightarrow \infty}\frac{1}{n} = 0$$

$$\lim_{n \rightarrow \infty}0 = 0$$

So by squeeze theorem

$$\lim_{n \rightarrow \infty}\frac{n!}{n^{n}} = 0$$

---

## Mean Value Theorem

Mean Value Theorem

Define

1.  $\text{f\ is\ increasing\ on\ I}$

$$\forall x_{1},\ x_{2} \in I,\ \ \ x_{1} < x_{2} \Rightarrow f\left( x_{1} \right) < f(x_{2})$$

2.  $\text{f\ is\ }non - decreasing\text{\ on\ I}$

$$\forall x_{1},\ x_{2} \in I,\ \ \ x_{1} < x_{2} \Rightarrow f\left( x_{1} \right) \leq f(x_{2})$$

3.  $\text{f\ is\ }\text{not\ decreasing}\text{\ on\ I}$

$$\exists x_{1},\ x_{2} \in I\text{\ \ \ s.t.}\text{\ \ \ }x_{1} < x_{2}\text{\ AND\ }f\left( x_{1} \right) \leq f(x_{2})$$

Misconception

There is a c

Definition MVT

Given a function $f$ defined on the interval $\lbrack a,\ b\rbrack$

$f$ cts on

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

K.M.S.

Claim:

Suppose f is diffble on $(a,\ b)$

If f is increasing on $(a,\ b)$

Then $\forall x \in \left( a,\ b \right),\ f^{'}\left( x \right) > 0$

Proof:

Given $x \in (a,\ b)$

X is diffble

$\lim_{y \rightarrow x}\frac{f\left( y \right) - f(x)}{y - x}$ exists

Since f is increasing

$\frac{f\left( y \right) - f(x)}{y - x}$\>0

Therefore $\lim_{y \rightarrow x}\frac{f\left( y \right) - f(x)}{y - x} \geq 0$