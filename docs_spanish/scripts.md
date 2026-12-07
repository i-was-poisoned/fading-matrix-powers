# Scripts

Esta página explica cada script de la carpeta [scripts/](../scripts/), función por función.

## `matrix_power.py`

Calcula $A^n$ para la matriz $A$ del problema y un entero $n \geq 0$ elegido por el usuario.

```
python scripts/matrix_power.py
```

Una vez en ejecución, el script pide $n$, muestra $A^n$ y lo guarda en `results/A_power_<n>.txt`.

Solo usa la biblioteca estándar de Python: `Fraction`, del módulo `fractions`, y `Path`, del módulo `pathlib` (para trabajar con carpetas y archivos).

### Las carpetas `PROJECT_DIR` y `RESULTS_DIR`

```python
PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "results"
```

- `Path(__file__)` es la ruta del propio script, `scripts/matrix_power.py`. `.resolve()` la convierte en una ruta completa.
- El primer `.parent` es la carpeta `scripts/`, y el segundo `.parent` es la carpeta del proyecto.
- `RESULTS_DIR` es la carpeta `results/` dentro de la carpeta del proyecto.

Como estas rutas se calculan a partir de la ubicación del script, los resultados siempre van a la misma carpeta `results/`, sea cual sea la carpeta desde la que se ejecute el script.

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

### `format_matrix(M)`

```python
def format_matrix(M):
    return "\n".join("  ".join(f"{float(x):>14.6e}" for x in row) for row in M)
```

Devuelve la matriz como texto, una fila por línea: las entradas de una fila se separan con espacios, y las filas con saltos de línea (`\n`). Cada `Fraction` exacta se convierte a decimal (`float`) solo para mostrarla, en notación científica con 6 cifras decimales (por ejemplo, `1.805556e-01` significa $0{,}1805556$). El formato `>14` alinea cada número a la derecha en una columna de 14 caracteres para que las columnas queden alineadas.

Se usa notación científica porque las entradas pueden volverse muy pequeñas o muy grandes, y los decimales normales las mostrarían mal.

Nota: Python muestra los decimales con punto, no con coma.

### `save_result(n, text)`

```python
def save_result(n, text):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / f"A_power_{n}.txt"
    path.write_text(text + "\n", encoding="utf-8")
    return path
```

Guarda un resultado en un archivo de texto y devuelve la ruta del archivo:

1. `RESULTS_DIR.mkdir(exist_ok=True)` crea la carpeta `results/` si todavía no existe. `exist_ok=True` evita un error si ya existe.
2. El nombre del archivo contiene $n$, por ejemplo `A_power_10.txt` para $n = 10$.
3. `write_text` escribe el texto en el archivo. Si el archivo ya existe (el mismo $n$ ya se calculó antes), se sustituye por el nuevo resultado, que es idéntico.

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
    text = f"A^{n} =\n" + format_matrix(power(A, n))
    print(text)
    path = save_result(n, text)
    print(f"Saved to {path.relative_to(PROJECT_DIR).as_posix()}")
```

El punto de entrada cuando se ejecuta el script:

1. Pide $n$ con `ask_n()`.
2. Calcula `power(A, n)`, lo convierte en texto con `format_matrix` y lo muestra.
3. Guarda ese mismo texto con `save_result` y muestra dónde se guardó el archivo.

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
Saved to results/A_power_2.txt
```

Los mensajes del script están en inglés.
