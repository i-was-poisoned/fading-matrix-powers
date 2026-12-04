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

## How to run the project

You need Python 3. No extra packages are required.

Run the script [scripts/matrix_power.py](scripts/matrix_power.py) from the project folder and choose a non-negative integer $n$. The script prints $A^n$:

```
python scripts/matrix_power.py 1
python scripts/matrix_power.py 5
python scripts/matrix_power.py 10
python scripts/matrix_power.py 50
python scripts/matrix_power.py 100
```

Run it again with a larger $n$ each time and compare the outputs to see how the entries of $A^n$ change as $n$ grows.

A function-by-function explanation of the script is available in [English](docs_english/scripts.md), [French](docs_french/scripts.md) and [Spanish](docs_spanish/scripts.md).
