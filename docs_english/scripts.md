# Scripts

This page explains every script in the [scripts/](../scripts/) folder, function by function.

## `matrix_power.py`

Computes $A^n$ for the problem matrix $A$ and a non-negative integer $n$ chosen by the user.

```
python scripts/matrix_power.py <n>
```

It uses only Python's standard library. The only import besides `sys` (used to read the command-line argument) is `Fraction` from the `fractions` module.

### The matrix `A`

```python
A = [
    [Fraction(0), Fraction(1, 2), Fraction(1, 3)],
    [Fraction(1, 4), Fraction(0), Fraction(1, 5)],
    [Fraction(1, 6), Fraction(1, 7), Fraction(0)],
]
```

The matrix is stored as a list of rows, and each row is a list of numbers, so `A[i][j]` is the entry in row `i` and column `j` (counting from 0).

Each entry is a `Fraction`, which means an exact rational number. With ordinary decimal numbers (`float`), $\frac{1}{3}$ would be stored as $0.333\ldots$ rounded to about 16 digits, and those small errors would add up over many multiplications. With `Fraction`, every computed entry of $A^n$ is exact.

### `identity(size)`

```python
def identity(size):
    return [[Fraction(1 if i == j else 0) for j in range(size)] for i in range(size)]
```

Returns the identity matrix $I_{\text{size}}$. For each position `(i, j)` it puts `1` if `i == j` (the main diagonal) and `0` otherwise. `identity(3)` gives $I_3$.

### `multiply(X, Y)`

```python
def multiply(X, Y):
    rows, inner, cols = len(X), len(Y), len(Y[0])
    return [
        [sum(X[i][t] * Y[t][j] for t in range(inner)) for j in range(cols)]
        for i in range(rows)
    ]
```

Returns the matrix product $XY$. It applies the definition of matrix multiplication directly:

```math
(XY)_{ij} = \sum_{t} X_{it} \, Y_{tj}
```

- `rows` is the number of rows of `X`, `cols` is the number of columns of `Y`, and `inner` is the shared dimension (columns of `X` = rows of `Y`).
- For each entry `(i, j)` of the result, it multiplies row `i` of `X` with column `j` of `Y` term by term and adds the products.

For two $3 \times 3$ matrices, each of the 9 entries is a sum of 3 products.

### `power(M, n)`

```python
def power(M, n):
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    result = identity(len(M))
    for _ in range(n):
        result = multiply(M, result)
    return result
```

Returns $M^n$, following the recursive definition $M^0 = I$ and $M^k = M \cdot M^{k-1}$:

1. If `n` is negative, it stops with an error, since negative powers are not handled.
2. It starts with `result` $= I = M^0$.
3. It repeats `n` times: `result = M * result`. After the first step `result` is $M^1$, after the second $M^2$, and so on, until it is $M^n$.

If `n = 0` the loop does not run and the identity matrix is returned, as the definition requires.

### `print_matrix(M)`

```python
def print_matrix(M):
    for row in M:
        print("  ".join(f"{float(x):>14.6e}" for x in row))
```

Prints the matrix one row per line. Each exact `Fraction` is converted to a decimal (`float`) only for display, in scientific notation with 6 digits after the decimal point (for example `1.805556e-01` means $0.1805556$). The format `>14` right-aligns each number in a 14-character column so the columns line up.

Scientific notation is used because the entries can become very small or very large, and plain decimals would show them badly.

### `main()`

```python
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
```

The entry point when the script is run from the command line:

1. It checks that exactly one argument was given. If not, it prints the usage text (the docstring at the top of the file) and exits.
2. It converts the argument to an integer `n`. If the argument isn't an integer or is negative, it prints an error message and exits.
3. It computes `power(A, n)` and prints the result with `print_matrix`.

The final lines `if __name__ == "__main__": main()` mean `main()` runs only when the file is executed directly, not when another script imports its functions.

### Example

```
$ python scripts/matrix_power.py 2
A^2 =
  1.805556e-01    4.761905e-02    1.000000e-01
  3.333333e-02    1.535714e-01    8.333333e-02
  3.571429e-02    8.333333e-02    8.412698e-02
```
