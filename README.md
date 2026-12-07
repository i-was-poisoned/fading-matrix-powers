# fading-matrix-powers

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

## Project structure

- [definitions/](definitions/): the definitions used in the project (matrices, identity matrix, matrix powers).
- [scripts/](scripts/): the Python scripts.
- [results/](results/): the numerical results saved by the scripts.
- [numerical_analysis/](numerical_analysis/): calculations worked out by hand, step by step (for example $A^2$ entry by entry).
- [docs_english/](docs_english/), [docs_french/](docs_french/), [docs_spanish/](docs_spanish/): explanations of the project and the scripts in English, French and Spanish.

## How to run the project

You need Python 3. No extra packages are required.

From the project folder, run the scripts in the order below. Each script asks for its input once it is running.

### 1. `matrix_power.py`

```
python scripts/matrix_power.py
```

The script asks you to choose a non-negative integer $n$, then prints $A^n$ and saves it to `results/A_power_<n>.txt`:

```
Choose n (a non-negative integer): 5
A^5 =
...
Saved to results/A_power_5.txt
```

Run it several times, choosing a larger $n$ each time (for example 1, 5, 10, 50, 100), and compare the outputs to see how the entries of $A^n$ change as $n$ grows. Every result is kept in [results/](results/), so you can compare them later too.

A function-by-function explanation of the scripts is available in [English](docs_english/scripts.md), [French](docs_french/scripts.md) and [Spanish](docs_spanish/scripts.md).
