---
course: "CSC236"
title: "CSC236 - Notes"
tags: [undergrad, notes]
---

## Lec Oct 4

Normalize processing time of 1 line to 1 unit

Consider max runtime for worst case

Don't know if T(n) is faster or slower for larger or smaller n

Must show T is monotonic increasing to simplify

$$T\left( n \right) = c^{'},\ if\ n = 1,\ or = 1 + T\left( \text{ceiling}\left\{ \frac{n}{2} \right\} \right)$$

Special Case: $\exists k\mathbb{\in N,\ }2^{k} = n$

$$T\left( n \right) = T\left( 2^{k} \right) = 1 + T\left( 2^{k - 1} \right) = 1 + 1 + T\left( 2^{k - 2} \right) = \ldots = k + T\left( 2^{k - k} \right) = k + c^{'} = \log_{2}n + c'$$

Conjecture: $T \in \Theta(\log n)$

Must show:

$$\exists c_{1},c_{2} \in \mathbb{R}^{+},\exists b\mathbb{\in N,\ \forall}n \geq b,\ \ \ c_{1}\log\left( n \right) \leq T\left( n \right) \leq c_{2}log(n)$$

Lets start with lower bound

$$\exists c_{1} \in \mathbb{R}^{+},\exists b\mathbb{\in N,\ \forall}n \geq b,\ \ \ c_{1}\log\left( n \right) \leq T\left( n \right)$$

Let $c = ???$ Then $c \in \mathbb{R}^{+}$

Let $b = ???$ Then $b\mathbb{\in N}$

WTS $\forall n \geq b,\ \ \ c\log_{2}\left( n \right) \leq T\left( n \right)$

Let $n\mathbb{\in N,\ }n \geq b$

Assume $\forall b \leq i < n,\ T\left( i \right) \geq c\log_{2}i$

WTS $c\log_{2}\left( n \right) \leq T\left( n \right)$

Case: $n = ???$

$$T\left( n \right) = 1 + T\left( \text{ceiling}\left( \frac{n}{2} \right) \right)$$

Where $n > 1\ $, and by our inductive hypothesis

$$T\left( n \right) \geq 1 + c\log_{2}{\text{celing}\left( \frac{n}{2} \right)}\ $$

Since $b \leq ceiling\left( \frac{n}{2} \right) < n$ (given that $n \geq 2)$

$$T\left( n \right) \geq 1 + c\log_{2}\frac{n}{2}$$

$$T\left( n \right) \geq 1 + c\left( \log_{2}n - 1 \right)$$

$$T\left( n \right) \geq 1 - c + c\log_{2}n$$

So must have $c \leq 1$

$$T\left( n \right) \geq c\log_{2}n$$

We know $b \geq 2$

Take the base cases to see constraints on $c$, gives $c = 1$

So take $n > 2$ and the base case $n = 2$

Lets do upper bound (Much harder^tm^)

$$\exists c_{2} \in \mathbb{R}^{+},\exists b\mathbb{\in N,\ \forall}n \geq b,\ \ \ T\left( n \right) \leq c_{2}log(n)$$

Let $c = ???$ Then $c \in \mathbb{R}^{+}$

Let $b = ???$ Then $b\mathbb{\in N}$

WTS $\forall n \geq b,\ \ \ c\log_{2}\left( n \right) \geq T\left( n \right)$

Let $n\mathbb{\in N,\ }n \geq b$

Assume $\forall b \leq i < n,\ T\left( i \right) \leq c\log_{2}i$

WTS $c\log_{2}\left( n \right) \geq T\left( n \right)$

Case: $n = ???$

$$T\left( n \right) = 1 + T\left( \text{ceiling}\left( \frac{n}{2} \right) \right)$$

Where $n > 1\ $, and by our inductive hypothesis

$$T\left( n \right) \leq 1 + c\log_{2}{\text{celing}\left( \frac{n}{2} \right)}\ $$

Since $b \leq ceiling\left( \frac{n}{2} \right) < n$ (given that $n \geq 2)$

$$T\left( n \right) \leq 1 + c\log_{2}\left( \frac{n + 1}{2} \right)$$

$$T\left( n \right) \leq 1 + c\left( \log_{2}{(n + 1)} - 1 \right)$$

$$T\left( n \right) \leq 1 - c + c\log_{2}{(n + 1)}$$

Strengthen to

$$T\left( n \right) \leq c\log_{2}{(n - 1)}$$

WTS $\forall n \geq b,\ \ \ c\log_{2}\left( n - 1 \right) \geq T\left( n \right)$

Let $n\mathbb{\in N,\ }n \geq b$

Assume $\forall b \leq i < n,\ T\left( i \right) \leq c\log_{2}{(i - 1)}$

WTS $c\log_{2}\left( n - 1 \right) \geq T\left( n \right)$

Case: $n = ???$

$$T\left( n \right) = 1 + T\left( \text{ceiling}\left( \frac{n}{2} \right) \right)$$

Where $n > 1\ $, and by our inductive hypothesis

$$T\left( n \right) \leq 1 + c\log_{2}\left( \text{celing}\left( \frac{n}{2} \right) - 1 \right)\ $$

Since $b \leq ceiling\left( \frac{n}{2} \right) < n$ (given that $n \geq 2)$

$$T\left( n \right) \leq 1 + c\log_{2}\left( \frac{n - 1}{2} \right)$$

$$T\left( n \right) \leq 1 + c\left( \log_{2}{(n - 1)} - 1 \right)$$

$$T\left( n \right) \leq 1 - c + c\log_{2}\left( n - 1 \right)$$

$c \geq 1$

$$T\left( n \right) \leq c\log_{2}\left( n - 1 \right) \Rightarrow T\left( n \right) \leq c\log_{2}\left( n \right)$$

Let $b = 3$, let $c =$

Inductive step is $n = 5$

---

## Lec Oct 22

$$1101x1011 =$$

$$\ \ \ \ \ \ \ \ \ 1101$$

$$\ \ \ \ \ 1101$$

$$0000$$

$$1101\ \ \ \ $$

$$\ $$

$$\ 10001111$$

Need $n$ copies, $\theta\left( n^{2} \right)$, and $n$ column wise additions, $\theta\left( n^{2} \right)$

Divide and conquer

$$1101 = \left( 1100 + 01 \right) = \left( 11x2^{2} + 01 \right)$$

$$1011 = \left( 1000 + 11 \right) = \left( 10x2^{2} + 11 \right)$$

$$1101x1011 = 2^{4}x11x10 + 2^{2}\left( 11x11 + 01x10 \right) + 01x11$$

Compare costs

$n$ $n$-bits additions versus:

Divide each factor roughly in half: $b = 2$

Multiply the halves $(recursively\ is\ they^{'}re\ too\ big)$ $a = 4$

Combine the products with shifts and adds $d = 1$

$$a = 4,b = 2,d = 1$$

So by the master theorem $\theta(n^{2})$

Not different, use gauss to simplify

$$xy = 2^{n}x_{1}y_{1} + 2^{n/2}x_{1}y_{1} + 2^{n/2}\left( \left( x_{1} - x_{0} \right)\left( y_{1} - y_{0} \right) + x_{0}y_{0} \right) + x_{0}y_{0}$$

Less multiplications but more additions but additions are less expensive

Divide each factor in half: $b = 2$

Subtract the halves $d = 1$

Multiply the difference and halves gausswise $a = 3$

By master theorem $\theta(n^{\log_{2}3})$

Closest point pairs

Brute force gives $\theta(n^{2})$

Before recursion sort into $P_{x},P_{y}$, ordered by $x$, ordered by $y$

Cost of which is $n\log n$

Sort the points into 2 groups split down the middle by walking through $P_{x}$, then sort again using $P_{y}$

Then again find the $\delta =$ minimum distance of both $L,R$

Find the minimum of these 2

Divide and conquer:

$b = 2,a = 2,d = ?$

We know any $d$ higher than $1$ will blow shit up

Create a vertical space of width $\delta$ cause anything farther away doesn't matter

Go up $P_{y}$ to construct this area,

Only have to look at 7 points look up closed pairs

---

## Lec Oct 24

Recursive Binary Search

$A$: List of nondecreasing comparable elements

$x$: value to search for, must be comparable

$b$: beginning index of search

$e:\ $end index of search

Post conditions

Returns $p$

$p:$ position index where $x$ is or should be inserted

Aside from boundaries:

1.  $b \leq p \leq e + 1$

2.  $b < p \Rightarrow A\left( p - 1 \right) < x$

3.  $p < e + 1 \Rightarrow A\left( p \right) \geq x$

Base case:

$n = 1 \Rightarrow n = b = e = p + 1 = 1$

Then all the post conditions are true

Inductive step:

Assume $n > 1$

And that post conditions are satisfies for inputs of size $1 \leq k < n$

Since $b < e$, it goes to the else function

So $b \leq m < e$

There are 2 cases: $x \leq A\left\lbrack m \right\rbrack$ and $x > A\left\lbrack m \right\rbrack$

The post conditions can become the Inductive Hypothesis

Case 1: $x \leq A\left\lbrack m \right\rbrack$

$0 \leq m - b + 1 < e - b + 1 = n$

Since $b \leq m < e$

New Post conditions

1.  $b \leq p \leq m + 1$ \#by post condition

2.  $b < p \Rightarrow A\lbrack p - 1\rbrack < x$

3.  $p \leq m \Rightarrow A\lbrack p\rbrack \geq x$

$$p \leq e + 1 \Rightarrow p = m + 1 \vee p \leq m$$

> The first case never occurs, since $p = m + 1 \Rightarrow A\left\lbrack p - 1 \right\rbrack = A\left\lbrack m \right\rbrack \Rightarrow A\left\lbrack m \right\rbrack < x$ but we assumed that $x \leq A\left\lbrack m \right\rbrack$

Case 2: $x > A\lbrack m\rbrack$

Show that IH applies, i.e. $b \leq e - \left( m + 1 \right) + 1 < e - b + 1 = n$

$1 \leq e - m < e - b + 1 = n$

True since $b \leq m < e$

Post conditions:

1.  $m + 1 \leq p \leq e + 1$

2.  $m + 1 < p \Rightarrow A\left\lbrack p - 1 \right\rbrack < x$

3.  $p \leq e + 1 \Rightarrow A\left\lbrack p \right\rbrack \geq x$

> Fiddling:

1.  $p \leq e + 1\text{\ and\ }b \leq m + 1 \leq p\ since\ b \leq m$

```{=html}
<!-- -->
```
4.  $p \leq e + 1 \Rightarrow A\left\lbrack p \right\rbrack \geq x$ by IH

5.  $m + 1 < p \Rightarrow A\left\lbrack p - 1 \right\rbrack < x$

> $b < p$ since $p \geq m + 1 > b$
>
> Either $p = m + 1$ or $p > m + 1$
>
> Case $p > m + 1 \Rightarrow A\left\lbrack p - 1 \right\rbrack < x$ by 2. Of IH
>
> Case $p = m + 1 \Rightarrow A\left\lbrack p - 1 \right\rbrack = A\left\lbrack m \right\rbrack < x$ by the assumption in the case

---

## Midterm #1 Prep

Prove

$$\forall n > 0 \in \mathbb{N,\ }\sum_{i = 0}^{n}2^{i} = 2^{n + 1\ } - 1$$

Define

$$P\left( n \right):\sum_{i = 0}^{n}2^{i} = 2^{n + 1\ } - 1$$

Base Case:

Let $n = 1$

WTS $P(1)$

We know that:

$$\sum_{i = 0}^{1}2^{i} = 2^{0} + 2^{1} = 3$$

And that:

$$2^{1 + 1\ } - 1 = 3$$

Inductive Step:

Assume $P\left( n - 1 \right):$

$$\sum_{i = 0}^{n - 1}2^{i} = 2^{(n - 1) + 1\ } - 1$$

WTS $P\left( n \right):$

$$\sum_{i = 0}^{n}2^{i} = 2^{n + 1\ } - 1$$

We know that:

$$\sum_{i = 0}^{n}2^{i} = 2^{n} + \sum_{i = 0}^{n - 1}2^{i}$$

By our inductive step

$$\sum_{i = 0}^{n}2^{i} = 2^{n} + 2^{\left( n - 1 \right) + 1\ } - 1 = 2^{n + 1\ } - 1$$

$$F\left( n \right) = F\left( n - 2 \right) + F\left( n - 1 \right)$$

Prove

$$\forall n \in \mathbb{N,\ }\sum_{i = 0}^{n}{F\left( 2i + 1 \right)} = F\left( 2n + 2 \right)$$

Define

$$P\left( n \right):\sum_{i = 0}^{n}{F\left( 2i + 1 \right)} = F\left( 2n + 2 \right)$$

Base Cases: $n = 0,\ n = 1$

Trivial

Inductive Step:

Assume $P\left( n \right):$

$$\sum_{i = 0}^{n}{F\left( 2i + 1 \right)} = F\left( 2n + 2 \right)$$

WTS $P\left( n + 1 \right):$

$$\sum_{i = 0}^{n + 1}{F\left( 2i + 1 \right)} = F\left( 2\left( n + 1 \right) + 2 \right) = F\left( 2n + 4 \right)$$

We know that

$$\sum_{i = 0}^{n + 1}{F\left( 2i + 1 \right)} = F\left( 2\left( n + 1 \right) + 1 \right) + \sum_{i = 0}^{n}{F\left( 2i + 1 \right)}$$

By inductive Hypothesis

$$\sum_{i = 0}^{n + 1}{F\left( 2i + 1 \right)} = F\left( 2n + 3 \right) + \ F\left( 2n + 2 \right)$$

By Definition

$$\sum_{i = 0}^{n + 1}{F\left( 2i + 1 \right)} = F\left( 2n + 4 \right)$$

Q.E.D.