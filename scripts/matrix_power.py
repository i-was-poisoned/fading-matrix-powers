"""Compute A^n for the problem matrix A, using the definition A^n = A * A^(n-1).

Usage:
    python matrix_power.py <n>

Example:
    python matrix_power.py 5
"""

import sys
from fractions import Fraction

# The matrix A from the problem statement (exact fractions).
A = [
    [Fraction(0), Fraction(1, 2), Fraction(1, 3)],
    [Fraction(1, 4), Fraction(0), Fraction(1, 5)],
    [Fraction(1, 6), Fraction(1, 7), Fraction(0)],
]


def identity(size):
    """Return the size x size identity matrix."""
    return [[Fraction(1 if i == j else 0) for j in range(size)] for i in range(size)]


def multiply(X, Y):
    """Return the matrix product X * Y."""
    rows, inner, cols = len(X), len(Y), len(Y[0])
    return [
        [sum(X[i][t] * Y[t][j] for t in range(inner)) for j in range(cols)]
        for i in range(rows)
    ]


def power(M, n):
    """Return M^n for a non-negative integer n: M^0 = I, M^n = M * M^(n-1)."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    result = identity(len(M))
    for _ in range(n):
        result = multiply(M, result)
    return result


def print_matrix(M):
    """Print a matrix with its entries as decimals."""
    for row in M:
        print("  ".join(f"{float(x):>14.6e}" for x in row))


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    try:
        n = int(sys.argv[1])
        if n < 0:
            raise ValueError
    except ValueError:
        print("n must be a non-negative integer, for example: python matrix_power.py 5")
        sys.exit(1)

    print(f"A^{n} =")
    print_matrix(power(A, n))


if __name__ == "__main__":
    main()
