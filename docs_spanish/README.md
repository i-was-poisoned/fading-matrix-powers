# Potencias evanescentes de una matriz: lo que hemos hecho hasta ahora

## 1. Definiciones

Una **matriz** es una disposición rectangular de números en filas y columnas. Una matriz con $m$ filas y $n$ columnas es una matriz $m \times n$. Es **cuadrada** cuando $m = n$.

La **matriz identidad** $I_n$ es la matriz $n \times n$ con $1$ en la diagonal principal y $0$ en todas las demás posiciones:

```math
I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}
```

Para toda matriz $A$ de tamaño $n \times n$, se cumple $A I_n = I_n A = A$.

**Potencias de una matriz cuadrada.** Sea $A$ una matriz $n \times n$.

```math
A^0 = I_n, \qquad A^k = \underbrace{A \cdot A \cdots A}_{k \text{ veces}} = A \cdot A^{k-1} \quad \text{para } k \geq 1
```

Las potencias negativas $A^{-k} = (A^{-1})^k$ solo existen si $A$ es invertible.

Las definiciones completas (en inglés) están en [definitions/matrices.md](../definitions/matrices.md).

## 2. El problema

Sea $A$ la siguiente matriz $3 \times 3$:

```math
A = \begin{pmatrix}
0 & \frac{1}{2} & \frac{1}{3} \\
\frac{1}{4} & 0 & \frac{1}{5} \\
\frac{1}{6} & \frac{1}{7} & 0
\end{pmatrix}
```

**Objetivo:** describir el comportamiento de $A^k$ cuando $k \to +\infty$.

## 3. Primer paso del análisis: $A^k$ está bien definida

$A$ es cuadrada y $k$ es un entero positivo, así que $A^k$ es simplemente el producto de $k$ copias de $A$. No hace falta que $A$ sea invertible: esto vale para toda matriz cuadrada y todo entero positivo $k$.

## 4. Un script para calcular $A^n$

El script [scripts/matrix_power.py](../scripts/matrix_power.py) calcula $A^n$ para cualquier entero $n \geq 0$:

```
python scripts/matrix_power.py
```

- Pide $n$ una vez en ejecución. Si la respuesta no es un entero mayor o igual que 0, la vuelve a pedir.
- Sigue la definición: parte de $I_3$ y multiplica por $A$ un total de $n$ veces.
- Guarda $A$ como fracciones exactas, así que no se acumulan errores de redondeo. Los resultados se muestran en decimal.
- $n = 0$ devuelve la matriz identidad. Un $n$ negativo se rechaza.

Comprobación: la entrada superior izquierda de $A^2$ es $\frac{1}{2} \cdot \frac{1}{4} + \frac{1}{3} \cdot \frac{1}{6} = \frac{1}{8} + \frac{1}{18} \approx 0{,}1806$, que coincide con la salida del script.

Una explicación detallada de cada script, función por función, está en [scripts.md](scripts.md).
