# Scripts

Esta página explica cada script de la carpeta [scripts/](../scripts/), función por función.

## `matrix_power.py`

Calcula $A^n$ para la matriz $A$ del problema y un entero $n \geq 0$ elegido por el usuario.

```
python scripts/matrix_power.py
```

Una vez en ejecución, el script pide $n$.

Solo usa la biblioteca estándar de Python. El único import es `Fraction`, del módulo `fractions`.

### La matriz `A`

```python
A = [
    [Fraction(0), Fraction(1, 2), Fraction(1, 3)],
    [Fraction(1, 4), Fraction(0), Fraction(1, 5)],
    [Fraction(1, 6), Fraction(1, 7), Fraction(0)],
]
```

La matriz se guarda como una lista de filas, y cada fila es una lista de números, así que `A[i][j]` es la entrada de la fila `i` y la columna `j` (contando desde 0).

Cada entrada es una `Fraction`, es decir, un número racional exacto. Con números decimales normales (`float`), $\frac{1}{3}$ se guardaría como $0{,}333\ldots$ redondeado a unas 16 cifras, y esos pequeños errores se acumularían tras muchas multiplicaciones. Con `Fraction`, cada entrada calculada de $A^n$ es exacta.

### `identity(size)`

```python
def identity(size):
    return [[Fraction(1 if i == j else 0) for j in range(size)] for i in range(size)]
```

Devuelve la matriz identidad $I_{\text{size}}$. En cada posición `(i, j)` pone `1` si `i == j` (la diagonal principal) y `0` en caso contrario. `identity(3)` da $I_3$.

### `multiply(X, Y)`

```python
def multiply(X, Y):
    rows, inner, cols = len(X), len(Y), len(Y[0])
    return [
        [sum(X[i][t] * Y[t][j] for t in range(inner)) for j in range(cols)]
        for i in range(rows)
    ]
```

Devuelve el producto de matrices $XY$. Aplica directamente la definición del producto de matrices:

```math
(XY)_{ij} = \sum_{t} X_{it} \, Y_{tj}
```

- `rows` es el número de filas de `X`, `cols` el número de columnas de `Y`, e `inner` la dimensión común (columnas de `X` = filas de `Y`).
- Para cada entrada `(i, j)` del resultado, multiplica término a término la fila `i` de `X` por la columna `j` de `Y` y suma los productos.

Para dos matrices $3 \times 3$, cada una de las 9 entradas es una suma de 3 productos.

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

Devuelve $M^n$ siguiendo la definición recursiva $M^0 = I$ y $M^k = M \cdot M^{k-1}$:

1. Si `n` es negativo, se detiene con un error, porque las potencias negativas no se tratan.
2. Empieza con `result` $= I = M^0$.
3. Repite `n` veces: `result = M * result`. Tras el primer paso `result` es $M^1$, tras el segundo $M^2$, y así sucesivamente hasta $M^n$.

Si `n = 0`, el bucle no se ejecuta y se devuelve la matriz identidad, tal como exige la definición.

### `print_matrix(M)`

```python
def print_matrix(M):
    for row in M:
        print("  ".join(f"{float(x):>14.6e}" for x in row))
```

Muestra la matriz, una fila por línea. Cada `Fraction` exacta se convierte a decimal (`float`) solo para mostrarla, en notación científica con 6 cifras decimales (por ejemplo, `1.805556e-01` significa $0{,}1805556$). El formato `>14` alinea cada número a la derecha en una columna de 14 caracteres para que las columnas queden alineadas.

Se usa notación científica porque las entradas pueden volverse muy pequeñas o muy grandes, y los decimales normales las mostrarían mal.

Nota: Python muestra los decimales con punto, no con coma.

### `ask_n()`

```python
def ask_n():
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
```

Pide al usuario que escriba $n$ y lo devuelve como entero:

1. `input(...)` muestra la pregunta y espera a que el usuario escriba una respuesta y pulse Intro. `.strip()` quita los espacios sobrantes alrededor.
2. `int(answer)` convierte el texto en un entero. Si falla (por ejemplo, si el usuario escribió `abc` o `2.5`), muestra un mensaje y `continue` vuelve al principio del bucle para preguntar de nuevo.
3. Si el entero es negativo, muestra un mensaje y pregunta de nuevo, porque las potencias negativas no se tratan.
4. Si no, devuelve `n`.

Gracias al bucle `while True`, la función sigue preguntando hasta obtener una respuesta válida.

### `main()`

```python
def main():
    n = ask_n()
    print(f"A^{n} =")
    print_matrix(power(A, n))
```

El punto de entrada cuando se ejecuta el script:

1. Pide $n$ con `ask_n()`.
2. Calcula `power(A, n)` y muestra el resultado con `print_matrix`.

Las últimas líneas `if __name__ == "__main__": main()` hacen que `main()` solo se ejecute cuando el archivo se lanza directamente, y no cuando otro script importa sus funciones.

### Ejemplo

```
$ python scripts/matrix_power.py
Choose n (a non-negative integer): abc
'abc' is not an integer, please try again.
Choose n (a non-negative integer): 2
A^2 =
  1.805556e-01    4.761905e-02    1.000000e-01
  3.333333e-02    1.535714e-01    8.333333e-02
  3.571429e-02    8.333333e-02    8.412698e-02
```

Los mensajes del script están en inglés.
