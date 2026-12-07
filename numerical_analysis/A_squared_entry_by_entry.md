# Computing $A^2$ entry by entry

This page computes $A^2 = A \cdot A$ by hand, one entry at a time, using exact fractions.

## The rule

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

## The nine entries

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

## Result

With exact fractions:

```math
A^2 = \begin{pmatrix} \tfrac{13}{72} & \tfrac{1}{21} & \tfrac{1}{10} \\ \tfrac{1}{30} & \tfrac{43}{280} & \tfrac{1}{12} \\ \tfrac{1}{28} & \tfrac{1}{12} & \tfrac{53}{630} \end{pmatrix}
```

In decimals:

```math
A^2 \approx \begin{pmatrix} 0.180556 & 0.047619 & 0.100000 \\ 0.033333 & 0.153571 & 0.083333 \\ 0.035714 & 0.083333 & 0.084127 \end{pmatrix}
```

These values match the output of `scripts/matrix_power.py` for $n = 2$, saved in [results/A_power_2.txt](../results/A_power_2.txt).

## Sources

- The product $A \cdot A$ was also computed with the online calculator [Matrix multiplication (matrix.reshish.com)](https://matrix.reshish.com/matrix-multiplication/), which gives the same result.
