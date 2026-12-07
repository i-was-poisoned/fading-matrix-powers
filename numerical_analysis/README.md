# Numerical analysis

This page works through the numbers by hand, in order, with exact fractions: first it computes $A^2 = A \cdot A$ entry by entry and compares it with $A$, then it computes $A^3 = A^2 \cdot A$ entry by entry and compares it with $A^2$. Finally, it takes $A^4$ from an online calculator and compares it with $A^3$.

## 1. The rule

Write the entries of $A$ as $a_{ij}$ (row $i$, column $j$):

```math
A = \begin{pmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{pmatrix}
  = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

The entry in row $i$ and column $j$ of $A^2$ is **row $i$ of $A$ times column $j$ of $A$**: multiply the entries term by term and add the products.

```math
(A^2)_{ij} = a_{i1}\,a_{1j} + a_{i2}\,a_{2j} + a_{i3}\,a_{3j}
```

In each product, the first index of the first factor is $i$ (the row), the second index of the second factor is $j$ (the column), and the middle indices are equal (1, 2, then 3).

## 2. The nine entries of $A^2$

### Entry (1, 1): row 1 of $A$ times column 1 of $A$

```math
\begin{aligned}
(A^2)_{11} &= a_{11}\,a_{11} + a_{12}\,a_{21} + a_{13}\,a_{31} \\
&= 0 \cdot 0 + \tfrac{1}{2} \cdot \tfrac{1}{4} + \tfrac{1}{3} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{8} + \tfrac{1}{18} \\
&= \tfrac{13}{72} \approx 0.180556
\end{aligned}
```

### Entry (1, 2): row 1 of $A$ times column 2 of $A$

```math
\begin{aligned}
(A^2)_{12} &= a_{11}\,a_{12} + a_{12}\,a_{22} + a_{13}\,a_{32} \\
&= 0 \cdot \tfrac{1}{2} + \tfrac{1}{2} \cdot 0 + \tfrac{1}{3} \cdot \tfrac{1}{7} \\
&= 0 + 0 + \tfrac{1}{21} \\
&= \tfrac{1}{21} \approx 0.047619
\end{aligned}
```

### Entry (1, 3): row 1 of $A$ times column 3 of $A$

```math
\begin{aligned}
(A^2)_{13} &= a_{11}\,a_{13} + a_{12}\,a_{23} + a_{13}\,a_{33} \\
&= 0 \cdot \tfrac{1}{3} + \tfrac{1}{2} \cdot \tfrac{1}{5} + \tfrac{1}{3} \cdot 0 \\
&= 0 + \tfrac{1}{10} + 0 \\
&= \tfrac{1}{10} \approx 0.100000
\end{aligned}
```

### Entry (2, 1): row 2 of $A$ times column 1 of $A$

```math
\begin{aligned}
(A^2)_{21} &= a_{21}\,a_{11} + a_{22}\,a_{21} + a_{23}\,a_{31} \\
&= \tfrac{1}{4} \cdot 0 + 0 \cdot \tfrac{1}{4} + \tfrac{1}{5} \cdot \tfrac{1}{6} \\
&= 0 + 0 + \tfrac{1}{30} \\
&= \tfrac{1}{30} \approx 0.033333
\end{aligned}
```

### Entry (2, 2): row 2 of $A$ times column 2 of $A$

```math
\begin{aligned}
(A^2)_{22} &= a_{21}\,a_{12} + a_{22}\,a_{22} + a_{23}\,a_{32} \\
&= \tfrac{1}{4} \cdot \tfrac{1}{2} + 0 \cdot 0 + \tfrac{1}{5} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{8} + 0 + \tfrac{1}{35} \\
&= \tfrac{43}{280} \approx 0.153571
\end{aligned}
```

### Entry (2, 3): row 2 of $A$ times column 3 of $A$

```math
\begin{aligned}
(A^2)_{23} &= a_{21}\,a_{13} + a_{22}\,a_{23} + a_{23}\,a_{33} \\
&= \tfrac{1}{4} \cdot \tfrac{1}{3} + 0 \cdot \tfrac{1}{5} + \tfrac{1}{5} \cdot 0 \\
&= \tfrac{1}{12} + 0 + 0 \\
&= \tfrac{1}{12} \approx 0.083333
\end{aligned}
```

### Entry (3, 1): row 3 of $A$ times column 1 of $A$

```math
\begin{aligned}
(A^2)_{31} &= a_{31}\,a_{11} + a_{32}\,a_{21} + a_{33}\,a_{31} \\
&= \tfrac{1}{6} \cdot 0 + \tfrac{1}{7} \cdot \tfrac{1}{4} + 0 \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{28} + 0 \\
&= \tfrac{1}{28} \approx 0.035714
\end{aligned}
```

### Entry (3, 2): row 3 of $A$ times column 2 of $A$

```math
\begin{aligned}
(A^2)_{32} &= a_{31}\,a_{12} + a_{32}\,a_{22} + a_{33}\,a_{32} \\
&= \tfrac{1}{6} \cdot \tfrac{1}{2} + \tfrac{1}{7} \cdot 0 + 0 \cdot \tfrac{1}{7} \\
&= \tfrac{1}{12} + 0 + 0 \\
&= \tfrac{1}{12} \approx 0.083333
\end{aligned}
```

### Entry (3, 3): row 3 of $A$ times column 3 of $A$

```math
\begin{aligned}
(A^2)_{33} &= a_{31}\,a_{13} + a_{32}\,a_{23} + a_{33}\,a_{33} \\
&= \tfrac{1}{6} \cdot \tfrac{1}{3} + \tfrac{1}{7} \cdot \tfrac{1}{5} + 0 \cdot 0 \\
&= \tfrac{1}{18} + \tfrac{1}{35} + 0 \\
&= \tfrac{53}{630} \approx 0.084127
\end{aligned}
```

## 3. Result

With exact fractions:

```math
A^2 = \begin{pmatrix} \tfrac{13}{72} & \tfrac{1}{21} & \tfrac{1}{10} \\ \tfrac{1}{30} & \tfrac{43}{280} & \tfrac{1}{12} \\ \tfrac{1}{28} & \tfrac{1}{12} & \tfrac{53}{630} \end{pmatrix}
```

In decimals:

```math
A^2 \approx \begin{pmatrix} 0.180556 & 0.047619 & 0.100000 \\ 0.033333 & 0.153571 & 0.083333 \\ 0.035714 & 0.083333 & 0.084127 \end{pmatrix}
```

These values match the output of `scripts/matrix_power.py` for $n = 2$, saved in [results/A_power_2.txt](../results/A_power_2.txt).

## 4. Comparing $A$ and $A^2$

### The values side by side

| Entry | $A$ | $A^2$ | Change |
|---|---|---|---|
| (1, 1) | $0$ | $\tfrac{13}{72} \approx 0.180556$ | bigger |
| (1, 2) | $\tfrac12 = 0.5$ | $\tfrac{1}{21} \approx 0.047619$ | smaller |
| (1, 3) | $\tfrac13 \approx 0.333333$ | $\tfrac{1}{10} = 0.1$ | smaller |
| (2, 1) | $\tfrac14 = 0.25$ | $\tfrac{1}{30} \approx 0.033333$ | smaller |
| (2, 2) | $0$ | $\tfrac{43}{280} \approx 0.153571$ | bigger |
| (2, 3) | $\tfrac15 = 0.2$ | $\tfrac{1}{12} \approx 0.083333$ | smaller |
| (3, 1) | $\tfrac16 \approx 0.166667$ | $\tfrac{1}{28} \approx 0.035714$ | smaller |
| (3, 2) | $\tfrac17 \approx 0.142857$ | $\tfrac{1}{12} \approx 0.083333$ | smaller |
| (3, 3) | $0$ | $\tfrac{53}{630} \approx 0.084127$ | bigger |

### Observations

**1. Every entry off the main diagonal got smaller.** All six off-diagonal entries of $A^2$ are smaller than the corresponding entries of $A$.

**2. The entries on the main diagonal, which were $0$ in $A$, became positive in $A^2$.**

The reason is that an entry of a product does not depend only on the entry in the same position. The entry $(i, j)$ of $A^2$ is row $i$ of $A$ times column $j$ of $A$, which is a sum of products:

```math
(A^2)_{ij} = a_{i1}\,a_{1j} + a_{i2}\,a_{2j} + a_{i3}\,a_{3j}
```

For a diagonal entry ($j = i$), the term $a_{ii}\,a_{ii}$ is $0$, because $a_{ii} = 0$. The two other terms are products of two off-diagonal entries of $A$, which are all positive. For example:

```math
(A^2)_{11} = \underbrace{a_{11}\,a_{11}}_{= 0} + \underbrace{a_{12}\,a_{21}}_{> 0} + \underbrace{a_{13}\,a_{31}}_{> 0} > 0
```

So every diagonal entry of $A^2$ is a sum of positive numbers, and is therefore positive.

Note that the entries of $A$ are **nonnegative** (the diagonal entries are $0$), not all positive. Only the off-diagonal entries are positive, and those are the ones that make the diagonal of $A^2$ positive.

## 5. The rule for $A^3 = A^2 \cdot A$

$A^3$ is computed from the result of section 3: $A^3 = A^2 \cdot A$. Write the entries of $A^2$ as $b_{ij}$:

```math
A^2 = \begin{pmatrix} b_{11} & b_{12} & b_{13} \\ b_{21} & b_{22} & b_{23} \\ b_{31} & b_{32} & b_{33} \end{pmatrix}
  = \begin{pmatrix} \tfrac{13}{72} & \tfrac{1}{21} & \tfrac{1}{10} \\ \tfrac{1}{30} & \tfrac{43}{280} & \tfrac{1}{12} \\ \tfrac{1}{28} & \tfrac{1}{12} & \tfrac{53}{630} \end{pmatrix}
```

The entry in row $i$ and column $j$ of $A^3$ is **row $i$ of $A^2$ times column $j$ of $A$**:

```math
(A^3)_{ij} = b_{i1}\,a_{1j} + b_{i2}\,a_{2j} + b_{i3}\,a_{3j}
```

The script `scripts/matrix_power.py` computes $A^3 = A \cdot A^2$ instead. Both give the same matrix, because $A^2 \cdot A = (A \cdot A) \cdot A = A \cdot (A \cdot A) = A \cdot A^2$ (matrix multiplication is associative).

## 6. The nine entries of $A^3$

### Entry (1, 1): row 1 of $A^2$ times column 1 of $A$

```math
\begin{aligned}
(A^3)_{11} &= b_{11}\,a_{11} + b_{12}\,a_{21} + b_{13}\,a_{31} \\
&= \tfrac{13}{72} \cdot 0 + \tfrac{1}{21} \cdot \tfrac{1}{4} + \tfrac{1}{10} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{84} + \tfrac{1}{60} \\
&= \tfrac{1}{35} \approx 0.028571
\end{aligned}
```

### Entry (1, 2): row 1 of $A^2$ times column 2 of $A$

```math
\begin{aligned}
(A^3)_{12} &= b_{11}\,a_{12} + b_{12}\,a_{22} + b_{13}\,a_{32} \\
&= \tfrac{13}{72} \cdot \tfrac{1}{2} + \tfrac{1}{21} \cdot 0 + \tfrac{1}{10} \cdot \tfrac{1}{7} \\
&= \tfrac{13}{144} + 0 + \tfrac{1}{70} \\
&= \tfrac{527}{5040} \approx 0.104563
\end{aligned}
```

### Entry (1, 3): row 1 of $A^2$ times column 3 of $A$

```math
\begin{aligned}
(A^3)_{13} &= b_{11}\,a_{13} + b_{12}\,a_{23} + b_{13}\,a_{33} \\
&= \tfrac{13}{72} \cdot \tfrac{1}{3} + \tfrac{1}{21} \cdot \tfrac{1}{5} + \tfrac{1}{10} \cdot 0 \\
&= \tfrac{13}{216} + \tfrac{1}{105} + 0 \\
&= \tfrac{527}{7560} \approx 0.069709
\end{aligned}
```

### Entry (2, 1): row 2 of $A^2$ times column 1 of $A$

```math
\begin{aligned}
(A^3)_{21} &= b_{21}\,a_{11} + b_{22}\,a_{21} + b_{23}\,a_{31} \\
&= \tfrac{1}{30} \cdot 0 + \tfrac{43}{280} \cdot \tfrac{1}{4} + \tfrac{1}{12} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{43}{1120} + \tfrac{1}{72} \\
&= \tfrac{527}{10080} \approx 0.052282
\end{aligned}
```

### Entry (2, 2): row 2 of $A^2$ times column 2 of $A$

```math
\begin{aligned}
(A^3)_{22} &= b_{21}\,a_{12} + b_{22}\,a_{22} + b_{23}\,a_{32} \\
&= \tfrac{1}{30} \cdot \tfrac{1}{2} + \tfrac{43}{280} \cdot 0 + \tfrac{1}{12} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{60} + 0 + \tfrac{1}{84} \\
&= \tfrac{1}{35} \approx 0.028571
\end{aligned}
```

### Entry (2, 3): row 2 of $A^2$ times column 3 of $A$

```math
\begin{aligned}
(A^3)_{23} &= b_{21}\,a_{13} + b_{22}\,a_{23} + b_{23}\,a_{33} \\
&= \tfrac{1}{30} \cdot \tfrac{1}{3} + \tfrac{43}{280} \cdot \tfrac{1}{5} + \tfrac{1}{12} \cdot 0 \\
&= \tfrac{1}{90} + \tfrac{43}{1400} + 0 \\
&= \tfrac{527}{12600} \approx 0.041825
\end{aligned}
```

### Entry (3, 1): row 3 of $A^2$ times column 1 of $A$

```math
\begin{aligned}
(A^3)_{31} &= b_{31}\,a_{11} + b_{32}\,a_{21} + b_{33}\,a_{31} \\
&= \tfrac{1}{28} \cdot 0 + \tfrac{1}{12} \cdot \tfrac{1}{4} + \tfrac{53}{630} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{48} + \tfrac{53}{3780} \\
&= \tfrac{527}{15120} \approx 0.034854
\end{aligned}
```

### Entry (3, 2): row 3 of $A^2$ times column 2 of $A$

```math
\begin{aligned}
(A^3)_{32} &= b_{31}\,a_{12} + b_{32}\,a_{22} + b_{33}\,a_{32} \\
&= \tfrac{1}{28} \cdot \tfrac{1}{2} + \tfrac{1}{12} \cdot 0 + \tfrac{53}{630} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{56} + 0 + \tfrac{53}{4410} \\
&= \tfrac{527}{17640} \approx 0.029875
\end{aligned}
```

### Entry (3, 3): row 3 of $A^2$ times column 3 of $A$

```math
\begin{aligned}
(A^3)_{33} &= b_{31}\,a_{13} + b_{32}\,a_{23} + b_{33}\,a_{33} \\
&= \tfrac{1}{28} \cdot \tfrac{1}{3} + \tfrac{1}{12} \cdot \tfrac{1}{5} + \tfrac{53}{630} \cdot 0 \\
&= \tfrac{1}{84} + \tfrac{1}{60} + 0 \\
&= \tfrac{1}{35} \approx 0.028571
\end{aligned}
```

## 7. Result

With exact fractions:

```math
A^3 = \begin{pmatrix} \tfrac{1}{35} & \tfrac{527}{5040} & \tfrac{527}{7560} \\ \tfrac{527}{10080} & \tfrac{1}{35} & \tfrac{527}{12600} \\ \tfrac{527}{15120} & \tfrac{527}{17640} & \tfrac{1}{35} \end{pmatrix}
```

In decimals:

```math
A^3 \approx \begin{pmatrix} 0.028571 & 0.104563 & 0.069709 \\ 0.052282 & 0.028571 & 0.041825 \\ 0.034854 & 0.029875 & 0.028571 \end{pmatrix}
```

These values match the output of `scripts/matrix_power.py` for $n = 3$, saved in [results/A_power_3.txt](../results/A_power_3.txt).

## 8. Comparing $A^2$ and $A^3$

### The values side by side

| Entry | $A^2$ | $A^3$ | Change |
|---|---|---|---|
| (1, 1) | $\tfrac{13}{72} \approx 0.180556$ | $\tfrac{1}{35} \approx 0.028571$ | smaller |
| (1, 2) | $\tfrac{1}{21} \approx 0.047619$ | $\tfrac{527}{5040} \approx 0.104563$ | bigger |
| (1, 3) | $\tfrac{1}{10} \approx 0.100000$ | $\tfrac{527}{7560} \approx 0.069709$ | smaller |
| (2, 1) | $\tfrac{1}{30} \approx 0.033333$ | $\tfrac{527}{10080} \approx 0.052282$ | bigger |
| (2, 2) | $\tfrac{43}{280} \approx 0.153571$ | $\tfrac{1}{35} \approx 0.028571$ | smaller |
| (2, 3) | $\tfrac{1}{12} \approx 0.083333$ | $\tfrac{527}{12600} \approx 0.041825$ | smaller |
| (3, 1) | $\tfrac{1}{28} \approx 0.035714$ | $\tfrac{527}{15120} \approx 0.034854$ | smaller |
| (3, 2) | $\tfrac{1}{12} \approx 0.083333$ | $\tfrac{527}{17640} \approx 0.029875$ | smaller |
| (3, 3) | $\tfrac{53}{630} \approx 0.084127$ | $\tfrac{1}{35} \approx 0.028571$ | smaller |

## 9. $A^4$ from the online calculator

$A^4 = A^3 \cdot A$ was not computed by hand here. It was obtained with the online calculator [Matrix multiplication (matrix.reshish.com)](https://matrix.reshish.com/matrix-multiplication/):

![A^4 computed with the online matrix calculator](images/A_power_4_calculator.png)

With exact fractions:

```math
A^4 = \begin{pmatrix} \tfrac{6851}{181440} & \tfrac{1283}{52920} & \tfrac{767}{25200} \\ \tfrac{1067}{75600} & \tfrac{22661}{705600} & \tfrac{3499}{151200} \\ \tfrac{863}{70560} & \tfrac{4553}{211680} & \tfrac{27931}{1587600} \end{pmatrix}
```

In decimals:

```math
A^4 \approx \begin{pmatrix} 0.037759 & 0.024244 & 0.030437 \\ 0.014114 & 0.032116 & 0.023142 \\ 0.012231 & 0.021509 & 0.017593 \end{pmatrix}
```

## 10. Comparing $A^3$ and $A^4$

### The values side by side

| Entry | $A^3$ | $A^4$ | Change |
|---|---|---|---|
| (1, 1) | $\tfrac{1}{35} \approx 0.028571$ | $\tfrac{6851}{181440} \approx 0.037759$ | bigger |
| (1, 2) | $\tfrac{527}{5040} \approx 0.104563$ | $\tfrac{1283}{52920} \approx 0.024244$ | smaller |
| (1, 3) | $\tfrac{527}{7560} \approx 0.069709$ | $\tfrac{767}{25200} \approx 0.030437$ | smaller |
| (2, 1) | $\tfrac{527}{10080} \approx 0.052282$ | $\tfrac{1067}{75600} \approx 0.014114$ | smaller |
| (2, 2) | $\tfrac{1}{35} \approx 0.028571$ | $\tfrac{22661}{705600} \approx 0.032116$ | bigger |
| (2, 3) | $\tfrac{527}{12600} \approx 0.041825$ | $\tfrac{3499}{151200} \approx 0.023142$ | smaller |
| (3, 1) | $\tfrac{527}{15120} \approx 0.034854$ | $\tfrac{863}{70560} \approx 0.012231$ | smaller |
| (3, 2) | $\tfrac{527}{17640} \approx 0.029875$ | $\tfrac{4553}{211680} \approx 0.021509$ | smaller |
| (3, 3) | $\tfrac{1}{35} \approx 0.028571$ | $\tfrac{27931}{1587600} \approx 0.017593$ | smaller |

## 11. Towards a proof: bounding the entries

### What the numbers show

Running `scripts/matrix_power.py` with a large $n$ shows the entries getting very close to $0$: for $n = 50$ they are all around $10^{-15}$ (see [results/A_power_50.txt](../results/A_power_50.txt)). This is evidence, not a proof: computing $A^n$ for some values of $n$ cannot show what happens for every $n$.

What has to be proved is that $A^k$ tends to the zero matrix, that is, every entry of $A^k$ tends to $0$ as $k \to +\infty$.

### The largest entry of each computed power

The table below gives the largest entry $m_k$ of every power computed so far: $k = 0, 1, 2, 3, 10, 50$ from the [results/](../results/) folder, and $k = 4$ from the online calculator (section 9). The last column shows how much the largest entry shrinks from one power to the next.

| $k$ | Largest entry $m_k$ | Position | Decimal | Ratio $m_k / m_{k-1}$ |
|---|---|---|---|---|
| 0 | $1$ | (1, 1), (2, 2), (3, 3) | $1$ | – |
| 1 | $\tfrac{1}{2}$ | (1, 2) | $0.5$ | $0.5$ |
| 2 | $\tfrac{13}{72}$ | (1, 1) | $\approx 0.180556$ | $\approx 0.361$ |
| 3 | $\tfrac{527}{5040}$ | (1, 2) | $\approx 0.104563$ | $\approx 0.579$ |
| 4 | $\tfrac{6851}{181440}$ | (1, 1) | $\approx 0.037759$ | $\approx 0.361$ |
| 10 | – | (1, 2) | $\approx 6.497568 \times 10^{-4}$ | – |
| 50 | – | (1, 2) | $\approx 1.924893 \times 10^{-15}$ | – |

- For $k = 0$, $A^0$ is the identity matrix, so the largest entry is $1$, on the three diagonal positions.
- For $k = 10$ and $k = 50$, the exact fractions are very long, so only the decimals are given.
- The ratio needs the previous power, and $A^9$ and $A^{49}$ were not computed, so the ratio is left empty for $k = 10$ and $k = 50$.

### The idea: bound the entries

Let $m_k$ be the largest entry of $A^k$. Every entry of $A^k$ is between $0$ and $m_k$, so if $m_k$ tends to $0$, all the entries are squeezed to $0$ with it: one number to control instead of nine. Focusing on the largest entry is therefore a strategy we choose. It is not a fact we know yet, and it still has to be proved for $A$.

The plan is to find a number $x$ with $0 \leq x < 1$ such that, at every multiplication $A^k = A^{k-1} \cdot A$, the new largest entry is at most $x$ times the previous one:

```math
m_k \leq x \, m_{k-1} \quad \text{for every } k \geq 2
```

If such an $x$ exists, then applying this bound again and again gives

```math
m_k \leq x \, m_{k-1} \leq x^2 \, m_{k-2} \leq \cdots \leq x^{k-1} \, m_1
```

#### Why the power of $x$ is $k - 1$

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

#### Conclusion of the plan

Since $0 \leq x < 1$, $x^{k-1} \to 0$, so $m_k \to 0$. Every entry of $A^k$ is between $0$ and $m_k$, so every entry tends to $0$.

Two points matter in how this is stated:

- **The bound is on the largest entry, not on each entry.** A single entry can grow from one power to the next: $(1, 2)$ grew from $A^2$ to $A^3$, and $(1, 1)$ and $(2, 2)$ grew from $A^3$ to $A^4$. This does not matter: an entry that grows is still at most the new largest entry $m_k$, which is itself at most $x \, m_{k-1}$. What must not grow is the largest entry.
- **$x$ must be the same at every step.** If the factor depended on $k$ and got closer and closer to $1$, the entries could shrink less and less and stop short of $0$.

### Next step: from evidence to proof

So far, we have gathered evidence and laid the foundations. The table above shows that the largest entry decreases for the powers we computed, but checking the powers one by one can never cover all of them: there are infinitely many values of $k$. From here on, the argument has to be theoretical.

To prove the bound for every $k$, we take a general power $A^{k-1}$ and use only two facts about it:

1. all its entries are nonnegative;
2. its largest entry is $m_{k-1}$.

From these two facts alone, we must show that the largest entry of the next power, $A^k = A^{k-1} \cdot A$, satisfies

```math
m_k \leq x \, m_{k-1}
```

for one fixed number $x$ with $0 \leq x < 1$, the same for every $k$.

Because $k$ is arbitrary, this single argument covers every step at once. It turns "true for the first four powers" into "true for every $k$".

### Step 1: the entries of $A^k$ in terms of $A^{k-1}$

Let the entries of the general power $A^{k-1}$ be $c_{ij}$, and let $A$ be the original matrix:

```math
A^{k-1} = \begin{pmatrix} c_{11} & c_{12} & c_{13} \\ c_{21} & c_{22} & c_{23} \\ c_{31} & c_{32} & c_{33} \end{pmatrix},
\qquad
A = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

The only facts used about $A^{k-1}$ are the two from the previous subsection. Since $m_{k-1}$ is the largest entry, every entry is at most $m_{k-1}$, wherever the largest entry is:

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

### Step 2: bounding every entry of $A^k$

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

### Step 3: conclusion of the bound

$m_k$ is the largest entry of $A^k$, so it is one of these nine entries. By Step 2, it satisfies the same bound:

```math
m_k \leq \frac{9}{14} \, m_{k-1}
```

This was shown for an arbitrary $k$, using only the two facts about $A^{k-1}$ (its entries are nonnegative, and its largest entry is $m_{k-1}$). So the bound holds for every $k \geq 2$, with the same factor $\tfrac{9}{14}$ at every step.

This is exactly the bound required in "The idea: bound the entries", with $x = \tfrac{9}{14}$, which satisfies $0 \leq x < 1$.

## 12. Sources

- The product $A \cdot A$ was also computed with the online calculator [Matrix multiplication (matrix.reshish.com)](https://matrix.reshish.com/matrix-multiplication/), which gives the same result. $A^4$ in section 9 was taken from the same calculator.
