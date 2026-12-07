"""Compute A^n for the problem matrix A, using the definition A^n = A * A^(n-1).

Usage:
    python matrix_power.py

The script asks for n once it is running, prints A^n, and saves it to
results/A_power_<n>.txt in the project folder.
"""

from fractions import Fraction
from pathlib import Path

# The project folder (the parent of scripts/) and the folder where results are saved.
PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "results"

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


def format_matrix(M):
    """Return a matrix as text, one row per line, with its entries as decimals."""
    return "\n".join("  ".join(f"{float(x):>14.6e}" for x in row) for row in M)


def save_result(n, text):
    """Write text to results/A_power_<n>.txt and return the file's path."""
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / f"A_power_{n}.txt"
    path.write_text(text + "\n", encoding="utf-8")
    return path


def ask_n():
    """Ask the user for n until they enter a non-negative integer."""
    while True:
        answer = input("Choose n (a non-negative integer): ").strip()
        try:
            n = int(answer)
        except ValueError:
            print(f"'{answer}' is not an integer, please try again.")
            continue
        if n < 0:
            print("n must be non-negative, please try again.")
            continue
        return n


def main():
    n = ask_n()
    text = f"A^{n} =\n" + format_matrix(power(A, n))
    print(text)
    path = save_result(n, text)
    print(f"Saved to {path.relative_to(PROJECT_DIR).as_posix()}")


if __name__ == "__main__":
    main()
