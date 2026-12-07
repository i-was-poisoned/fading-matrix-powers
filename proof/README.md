# Proof: $A^k$ tends to the zero matrix

This page proves that the powers of

```math
A = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

tend to the zero matrix as $k \to +\infty$. It follows on from the [numerical analysis](../numerical_analysis/), which computed the first powers of $A$ and showed, as evidence, that their largest entry decreases. Checking powers one by one cannot cover every $k$, so the argument here is theoretical.

## 1. The idea: bound the largest entry

Let $m_k$ be the largest entry of $A^k$. Every entry of $A^k$ is between $0$ and $m_k$, so if $m_k$ tends to $0$, all the entries are squeezed to $0$ with it: one number to control instead of nine. Focusing on the largest entry is therefore a strategy we choose. It is not a fact we know yet, and it still has to be proved for $A$.

The plan is to find a number $x$ with $0 \leq x < 1$ such that, at every multiplication $A^k = A^{k-1} \cdot A$, the new largest entry is at most $x$ times the previous one:

```math
m_k \leq x \, m_{k-1} \quad \text{for every } k \geq 2
```

If such an $x$ exists, then applying this bound again and again gives

```math
m_k \leq x \, m_{k-1} \leq x^2 \, m_{k-2} \leq \cdots \leq x^{k-1} \, m_1
```

### Why the power of $x$ is $k - 1$

The bound $m_k \leq x \, m_{k-1}$ holds at every step, so it can be applied again to $m_{k-1}$, then to $m_{k-2}$, and so on. Each time it is applied, one more factor $x$ appears.

For example, with $k = 4$, the bound gives one inequality for each step:

```math
m_4 \leq x \, m_3, \qquad m_3 \leq x \, m_2, \qquad m_2 \leq x \, m_1
```

Substituting each one into the previous one:

```math
m_4 \leq x \, m_3 \leq x \, (x \, m_2) = x^2 \, m_2 \leq x^2 \, (x \, m_1) = x^3 \, m_1
```

1. $m_4 \leq x \, m_3$: one factor $x$.
2. $m_3$ is replaced by the larger value $x \, m_2$: two factors, $x^2$.
3. $m_2$ is replaced by the larger value $x \, m_1$: three factors, $x^3$.

Going from $m_k$ down to $m_1$ takes $k - 1$ steps ($k \to k-1 \to \cdots \to 1$), and each step adds one factor $x$. This gives $x^{k-1}$. The chain stops at $m_1$ because it is a known number: $m_1 = \tfrac12$, the largest entry of $A$. So $m_k \leq \tfrac12 \, x^{k-1}$.

Replacing $m_3$ by the larger value $x \, m_2$ inside $x \, m_3$ keeps the inequality true only because $x \geq 0$: multiplying both sides of an inequality by a negative number would reverse it. This is why $x$ is required to satisfy $0 \leq x < 1$. The condition $x < 1$ is what makes $x^{k-1}$ tend to $0$ as $k$ grows: for example, $0.6^{10} \approx 0.006$ and $0.6^{50} \approx 8 \times 10^{-12}$.

### Conclusion of the plan

Since $0 \leq x < 1$, $x^{k-1} \to 0$, so $m_k \to 0$. Every entry of $A^k$ is between $0$ and $m_k$, so every entry tends to $0$.

Two points matter in how this is stated:

- **The bound is on the largest entry, not on each entry.** A single entry can grow from one power to the next: $(1, 2)$ grew from $A^2$ to $A^3$, and $(1, 1)$ and $(2, 2)$ grew from $A^3$ to $A^4$. This does not matter: an entry that grows is still at most the new largest entry $m_k$, which is itself at most $x \, m_{k-1}$. What must not grow is the largest entry.
- **$x$ must be the same at every step.** If the factor depended on $k$ and got closer and closer to $1$, the entries could shrink less and less and stop short of $0$.

## 2. The approach: a general power

To prove the bound for every $k$, we take a general power $A^{k-1}$ and use only two facts about it:

1. all its entries are nonnegative;
2. its largest entry is $m_{k-1}$.

From these two facts alone, we must show that the largest entry of the next power, $A^k = A^{k-1} \cdot A$, satisfies

```math
m_k \leq x \, m_{k-1}
```

for one fixed number $x$ with $0 \leq x < 1$, the same for every $k$.

Because $k$ is arbitrary, this single argument covers every step at once. It turns "true for the first four powers" into "true for every $k$".

## 3. Step 1: the entries of $A^k$ in terms of $A^{k-1}$

Let the entries of the general power $A^{k-1}$ be $c_{ij}$, and let $A$ be the original matrix:

```math
A^{k-1} = \begin{pmatrix} c_{11} & c_{12} & c_{13} \\ c_{21} & c_{22} & c_{23} \\ c_{31} & c_{32} & c_{33} \end{pmatrix},
\qquad
A = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

The only facts used about $A^{k-1}$ are the two from section 2. Since $m_{k-1}$ is the largest entry, every entry is at most $m_{k-1}$, wherever the largest entry is:

```math
0 \leq c_{ij} \leq m_{k-1} \quad \text{for all } i, j
```

There is no need to know which entry is the largest: only the fact that no entry is bigger than $m_{k-1}$ is used.

Multiplying $A^{k-1}$ by $A$ (row $i$ of $A^{k-1}$ times column $j$ of $A$) gives the next power:

```math
A^k = A^{k-1} \cdot A =
\begin{pmatrix}
\dfrac{c_{12}}{4} + \dfrac{c_{13}}{6} & \dfrac{c_{11}}{2} + \dfrac{c_{13}}{7} & \dfrac{c_{11}}{3} + \dfrac{c_{12}}{5} \\[2mm]
\dfrac{c_{22}}{4} + \dfrac{c_{23}}{6} & \dfrac{c_{21}}{2} + \dfrac{c_{23}}{7} & \dfrac{c_{21}}{3} + \dfrac{c_{22}}{5} \\[2mm]
\dfrac{c_{32}}{4} + \dfrac{c_{33}}{6} & \dfrac{c_{31}}{2} + \dfrac{c_{33}}{7} & \dfrac{c_{31}}{3} + \dfrac{c_{32}}{5}
\end{pmatrix}
```

Each entry has two terms instead of three, because the diagonal entries of $A$ are $0$. For example, entry $(1, 1)$ is $c_{11} \cdot 0 + c_{12} \cdot \tfrac14 + c_{13} \cdot \tfrac16$.

The same step, worked out by hand:

![Step 1 worked out in the notebook](images/proof_step1_notebook.png)

## 4. Step 2: bounding every entry of $A^k$

Every $c_{ij}$ is at most $m_{k-1}$, and every $c_{ij}$ is divided by a positive number, so each term can be replaced by the same term with $m_{k-1}$ in place of $c_{ij}$ without breaking the inequality. In each column of $A^k$, the denominators are the same in all three rows, which gives one bound per column:

```math
\begin{aligned}
\text{column 1:} \quad & \frac{c_{i2}}{4} + \frac{c_{i3}}{6} \leq \frac{m_{k-1}}{4} + \frac{m_{k-1}}{6} = \frac{5}{12} \, m_{k-1} \\[2mm]
\text{column 2:} \quad & \frac{c_{i1}}{2} + \frac{c_{i3}}{7} \leq \frac{m_{k-1}}{2} + \frac{m_{k-1}}{7} = \frac{9}{14} \, m_{k-1} \\[2mm]
\text{column 3:} \quad & \frac{c_{i1}}{3} + \frac{c_{i2}}{5} \leq \frac{m_{k-1}}{3} + \frac{m_{k-1}}{5} = \frac{8}{15} \, m_{k-1}
\end{aligned}
```

for every row $i = 1, 2, 3$. The three factors are the column sums of $A$:

```math
\frac{5}{12} \approx 0.417, \qquad \frac{9}{14} \approx 0.643, \qquad \frac{8}{15} \approx 0.533
```

The largest of the three is $\tfrac{9}{14}$, so every entry of $A^k$, in any column, is at most $\tfrac{9}{14} \, m_{k-1}$.

The same step, worked out by hand for row 1 (the same logic applies to the other two rows):

![Step 2 worked out in the notebook](images/proof_step2_notebook.png)

## 5. Step 3: conclusion of the bound

$m_k$ is the largest entry of $A^k$, so it is one of these nine entries. By Step 2, it satisfies the same bound:

```math
m_k \leq \frac{9}{14} \, m_{k-1}
```

This was shown for an arbitrary $k$, using only the two facts about $A^{k-1}$ (its entries are nonnegative, and its largest entry is $m_{k-1}$). So the bound holds for every $k \geq 2$, with the same factor $\tfrac{9}{14}$ at every step.

This is exactly the bound required in section 1, with $x = \tfrac{9}{14}$, which satisfies $0 \leq x < 1$.

## 6. Step 4: $A^k$ tends to the zero matrix

Applying the bound of Step 3 again and again, as explained in section 1 ("Why the power of $x$ is $k - 1$"), and using $m_1 = \tfrac12$:

```math
m_k \leq \left(\frac{9}{14}\right)^{k-1} m_1 = \frac12 \left(\frac{9}{14}\right)^{k-1} \quad \text{for every } k \geq 1
```

**$\left(\tfrac{9}{14}\right)^{k-1}$ tends to $0$.** Since $0 \leq \tfrac{9}{14} < 1$, the powers of $\tfrac{9}{14}$ tend to $0$ as $k \to +\infty$.

**Every entry tends to $0$.** Every entry of $A^k$ is between $0$ and $m_k$, so

```math
0 \leq (A^k)_{ij} \leq m_k \leq \frac12 \left(\frac{9}{14}\right)^{k-1} \xrightarrow[k \to +\infty]{} 0
```

The left side is $0$ and the right side tends to $0$, so each entry $(A^k)_{ij}$, squeezed between them, tends to $0$ as well.

**Conclusion.** All nine entries of $A^k$ tend to $0$, so

```math
\lim_{k \to +\infty} A^k = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}
```

$A^k$ tends to the zero matrix as $k \to +\infty$. This also shows how fast: the largest entry of $A^k$ is at most $\tfrac12 \left(\tfrac{9}{14}\right)^{k-1}$, which is in line with the numbers computed in the [numerical analysis](../numerical_analysis/) (for example, $\tfrac12 \left(\tfrac{9}{14}\right)^{49} \approx 2.0 \times 10^{-10}$, and the actual largest entry of $A^{50}$ is about $1.9 \times 10^{-15}$).
