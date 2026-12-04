# Fading matrix powers: what we have done so far

## 1. Definitions

A **matrix** is a rectangular array of numbers arranged in rows and columns. A matrix with $m$ rows and $n$ columns is an $m \times n$ matrix. It is **square** when $m = n$.

The **identity matrix** $I_n$ is the $n \times n$ matrix with $1$ on the main diagonal and $0$ everywhere else:

```math
I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}
```

For any $n \times n$ matrix $A$, we have $A I_n = I_n A = A$.

**Powers of a square matrix.** Let $A$ be an $n \times n$ matrix.

```math
A^0 = I_n, \qquad A^k = \underbrace{A \cdot A \cdots A}_{k \text{ times}} = A \cdot A^{k-1} \quad \text{for } k \geq 1
```

Negative powers $A^{-k} = (A^{-1})^k$ exist only when $A$ is invertible.

The full definitions are in [definitions/matrices.md](../definitions/matrices.md).

## 2. The problem

Let $A$ be the following $3 \times 3$ matrix:

```math
A = \begin{pmatrix}
0 & \frac{1}{2} & \frac{1}{3} \\
\frac{1}{4} & 0 & \frac{1}{5} \\
\frac{1}{6} & \frac{1}{7} & 0
\end{pmatrix}
```

**Goal:** describe the behaviour of $A^k$ as $k \to +\infty$.

## 3. First step of the analysis: $A^k$ is well defined

$A$ is square and $k$ is a positive integer, so $A^k$ is simply the product of $k$ copies of $A$. No invertibility is needed: this is true for every square matrix and every positive integer $k$.

## 4. A script to compute $A^n$

The script [scripts/matrix_power.py](../scripts/matrix_power.py) computes $A^n$ for any non-negative integer $n$:

```
python scripts/matrix_power.py
```

- It asks for $n$ once it is running. If the answer is not a non-negative integer, it asks again.
- It follows the definition: it starts from $I_3$ and multiplies by $A$ a total of $n$ times.
- It stores $A$ as exact fractions, so no rounding errors build up. The results are printed as decimals.
- $n = 0$ returns the identity matrix. A negative $n$ is rejected.

Check: the top-left entry of $A^2$ is $\frac{1}{2} \cdot \frac{1}{4} + \frac{1}{3} \cdot \frac{1}{6} = \frac{1}{8} + \frac{1}{18} \approx 0.1806$, which matches the script's output.

A function-by-function explanation of every script is in [scripts.md](scripts.md).
