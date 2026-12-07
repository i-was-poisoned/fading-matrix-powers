# Fading matrix powers: project guide (English)

This guide explains the whole project in English, in the order it should be read. The main folders of the project are in English, so sections 6 and 7 link to them directly.

**Reading order:**

1. [Definitions](#1-definitions) and [the problem](#2-the-problem)
2. [The script](#4-a-script-to-compute-an) ([function-by-function explanation](scripts.md)) and its [results](../results/)
3. [Numerical observations](#5-numerical-observations)
4. [Numerical analysis](../numerical_analysis/): the first powers worked out by hand
5. [Proof](../proof/): $A^k$ tends to the zero matrix
6. [Result](#8-result)

Other languages: [Français](../docs_french/) · [Español](../docs_spanish/)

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
- It saves each result to `results/A_power_<n>.txt`, in the [results/](../results/) folder of the project.
- It follows the definition: it starts from $I_3$ and multiplies by $A$ a total of $n$ times.
- It stores $A$ as exact fractions, so no rounding errors build up. The results are printed as decimals.
- $n = 0$ returns the identity matrix. A negative $n$ is rejected.

Check: the top-left entry of $A^2$ is $\frac{1}{2} \cdot \frac{1}{4} + \frac{1}{3} \cdot \frac{1}{6} = \frac{1}{8} + \frac{1}{18} \approx 0.1806$, which matches the script's output.

A function-by-function explanation of every script is in [scripts.md](scripts.md).

## 5. Numerical observations

Output of `scripts/matrix_power.py` for a few values of $n$. The same results are saved in the [results/](../results/) folder.

**$n = 0$: the identity matrix $I_3$**

```
A^0 =
  1.000000e+00    0.000000e+00    0.000000e+00
  0.000000e+00    1.000000e+00    0.000000e+00
  0.000000e+00    0.000000e+00    1.000000e+00
```

**$n = 1$: the matrix $A$ itself**

```
A^1 =
  0.000000e+00    5.000000e-01    3.333333e-01
  2.500000e-01    0.000000e+00    2.000000e-01
  1.666667e-01    1.428571e-01    0.000000e+00
```

**$n = 2$**

```
A^2 =
  1.805556e-01    4.761905e-02    1.000000e-01
  3.333333e-02    1.535714e-01    8.333333e-02
  3.571429e-02    8.333333e-02    8.412698e-02
```

**$n = 3$**

```
A^3 =
  2.857143e-02    1.045635e-01    6.970899e-02
  5.228175e-02    2.857143e-02    4.182540e-02
  3.485450e-02    2.987528e-02    2.857143e-02
```

**$n = 10$**

```
A^10 =
  5.449184e-04    6.497568e-04    5.986747e-04
  3.479719e-04    4.794868e-04    4.157839e-04
  2.646971e-04    3.547223e-04    3.110966e-04
```

**$n = 50$**

```
A^50 =
  1.490760e-15    1.924893e-15    1.714238e-15
  1.022582e-15    1.320374e-15    1.175876e-15
  7.669146e-16    9.902520e-16    8.818815e-16
```

## 6. Numerical analysis

The [numerical analysis](../numerical_analysis/) works through the first powers of $A$ by hand, with exact fractions:

- $A^2$ and $A^3$ entry by entry, each compared with the previous power;
- $A^4$ from an online calculator, compared with $A^3$;
- the largest entry of each computed power.

It ends by explaining why the numbers are evidence but not a proof, and points to the proof.

## 7. Proof

The [proof](../proof/) shows that the largest entry $m_k$ of $A^k$ satisfies

```math
m_k \leq \frac{9}{14} \, m_{k-1}
```

at every step, using only the facts that the entries of $A^{k-1}$ are nonnegative and that its largest entry is $m_{k-1}$. The factor $\tfrac{9}{14}$ is the largest column sum of $A$.

## 8. Result

```math
0 \leq (A^k)_{ij} \leq \frac12 \left(\frac{9}{14}\right)^{k-1} \xrightarrow[k \to +\infty]{} 0
```

so $A^k$ tends to the zero matrix as $k \to +\infty$.
