# Comparing $A$ and $A^2$

This page compares the entries of $A$ with the entries of $A^2$. The values of $A^2$ come from [A_squared_entry_by_entry.md](A_squared_entry_by_entry.md).

## The values side by side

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

## Observations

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
