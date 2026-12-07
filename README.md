# fading-matrix-powers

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

## How to read this project

Read the folders in this order. Each step builds on the previous one.

1. **[definitions/](definitions/)**: start here. The definitions used in the project: matrices, the identity matrix and matrix powers.
2. **[scripts/](scripts/)**: run the script `matrix_power.py` (see [How to run the script](#how-to-run-the-script) below) to compute $A^n$ for any $n$ and see how the entries change as $n$ grows.
3. **[results/](results/)**: the outputs saved by the script, one file per $n$. Check them after running the script.
4. **[numerical_analysis/](numerical_analysis/)**: the first powers of $A$ worked out by hand, step by step: $A^2$ and $A^3$ entry by entry, $A^4$ from an online calculator, the comparison between consecutive powers, and the numerical evidence.
5. **[proof/](proof/)**: the proof that $A^k$ tends to the zero matrix, for every $k$.

## Result

$A^k$ tends to the zero matrix as $k \to +\infty$. The largest entry of $A^k$ is at most $\tfrac12 \left(\tfrac{9}{14}\right)^{k-1}$, which tends to $0$. The full argument is in [proof/](proof/).

## How to run the script

You need Python 3. No extra packages are required.

From the project folder, run:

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

Run it several times, choosing a larger $n$ each time (for example 1, 5, 10, 50, 100), and compare the outputs to see how the entries of $A^n$ change as $n$ grows. Every result is kept in [results/](results/).

## Other languages

The whole project is also explained, in the same reading order, in:

- **English:** [docs_english/](docs_english/)
- **Français :** [docs_french/](docs_french/)
- **Español:** [docs_spanish/](docs_spanish/)

Each of these folders also explains the script function by function (`scripts.md`).

## Sources and acknowledgements

- **Howard Anton and Chris Rorres**, *Elementary Linear Algebra*, used as a linear algebra reference.
- [Matrix multiplication calculator](https://matrix.reshish.com/matrix-multiplication/), used for the matrix $A^4$ calculation checked in [numerical_analysis/](numerical_analysis/).
- AI assistance was used to improve styling and wording and to suggest a few hints. The mathematical ideas and conclusions are the author's own, and the resulting calculations and proof should be checked independently.
