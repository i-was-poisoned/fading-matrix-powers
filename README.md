# fading-matrix-powers
Exploring a matrix whose powers A^k converge to the zero matrix as k → ∞.

The definitions used here (square matrices, the identity matrix, matrix powers) are in [definitions/matrices.md](definitions/matrices.md).

## The problem

Let $A$ be the following $3 \times 3$ matrix:

```math
A = \begin{pmatrix}
0 & \frac{1}{2} & \frac{1}{3} \\
\frac{1}{4} & 0 & \frac{1}{5} \\
\frac{1}{6} & \frac{1}{7} & 0
\end{pmatrix}
```

**Goal:** describe the behaviour of $A^k$ as $k$ increases indefinitely, that is, as $k \to +\infty$.
