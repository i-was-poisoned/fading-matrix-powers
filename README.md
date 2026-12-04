# fading-matrix-powers
Exploring a matrix whose powers A^k converge to the zero matrix as k → ∞.

## Matrices

A **matrix** is a rectangular array of numbers arranged in rows and columns.
A matrix with $m$ rows and $n$ columns is called an $m \times n$ matrix.

A matrix is **square** when it has the same number of rows and columns, that is, when it is $n \times n$.
For example, here is a $2 \times 2$ square matrix:

$$
A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}
$$

Only square matrices can be multiplied by themselves, so only square matrices have powers.

## The identity matrix

The **identity matrix** $I_n$ is the $n \times n$ matrix with $1$ on the main diagonal and $0$ everywhere else:

$$
I_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \qquad
I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}
$$

It plays the role of the number $1$ in multiplication: for any $n \times n$ matrix $A$,

$$
A I_n = I_n A = A
$$

## Matrix powers

Let $A$ be an $n \times n$ square matrix and let $k$ be a non-negative integer. The power $A^k$ is defined as follows.

**Zero power.** By convention,

$$
A^0 = I_n
$$

**Positive powers.** For $k \geq 1$, $A^k$ is the product of $k$ copies of $A$:

$$
A^k = \underbrace{A \cdot A \cdot A \cdots A}_{k \text{ times}}
$$

Equivalently, using the recursive definition:

$$
A^0 = I_n, \qquad A^{k} = A \cdot A^{k-1} \quad \text{for } k \geq 1
$$

**Negative powers.** When $A$ is invertible, negative powers are also defined:

$$
A^{-k} = (A^{-1})^k \quad \text{for } k \geq 1
$$

If $A$ is not invertible, $A^{-k}$ is not defined. So $A^k$ exists for every non-negative integer $k$, and for every integer $k$ only when $A$ is invertible.
