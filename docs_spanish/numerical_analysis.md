# Análisis numérico

Esta página hace los cálculos a mano, en orden, con fracciones exactas: primero calcula $A^2 = A \cdot A$ entrada por entrada y lo compara con $A$, después calcula $A^3 = A^2 \cdot A$ entrada por entrada y lo compara con $A^2$. Luego toma $A^4$ de una calculadora en línea, lo compara con $A^3$ y observa cómo cambia la entrada más grande de $A^k$. Termina donde los números ya no bastan y hace falta una demostración: la demostración está en [proof.md](proof.md).

## 1. La regla

Escribimos las entradas de $A$ como $a_{ij}$ (fila $i$, columna $j$):

```math
A = \begin{pmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{pmatrix}
  = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

La entrada de la fila $i$ y la columna $j$ de $A^2$ es **la fila $i$ de $A$ por la columna $j$ de $A$**: se multiplican las entradas término a término y se suman los productos.

```math
(A^2)_{ij} = a_{i1}\,a_{1j} + a_{i2}\,a_{2j} + a_{i3}\,a_{3j}
```

En cada producto, el primer índice del primer factor es $i$ (la fila), el segundo índice del segundo factor es $j$ (la columna), y los índices del medio son iguales (1, 2 y luego 3).

## 2. Las nueve entradas de $A^2$

### Entrada (1, 1): fila 1 de $A$ por columna 1 de $A$

```math
\begin{aligned}
(A^2)_{11} &= a_{11}\,a_{11} + a_{12}\,a_{21} + a_{13}\,a_{31} \\
&= 0 \cdot 0 + \tfrac{1}{2} \cdot \tfrac{1}{4} + \tfrac{1}{3} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{8} + \tfrac{1}{18} \\
&= \tfrac{13}{72} \approx 0{,}180556
\end{aligned}
```

### Entrada (1, 2): fila 1 de $A$ por columna 2 de $A$

```math
\begin{aligned}
(A^2)_{12} &= a_{11}\,a_{12} + a_{12}\,a_{22} + a_{13}\,a_{32} \\
&= 0 \cdot \tfrac{1}{2} + \tfrac{1}{2} \cdot 0 + \tfrac{1}{3} \cdot \tfrac{1}{7} \\
&= 0 + 0 + \tfrac{1}{21} \\
&= \tfrac{1}{21} \approx 0{,}047619
\end{aligned}
```

### Entrada (1, 3): fila 1 de $A$ por columna 3 de $A$

```math
\begin{aligned}
(A^2)_{13} &= a_{11}\,a_{13} + a_{12}\,a_{23} + a_{13}\,a_{33} \\
&= 0 \cdot \tfrac{1}{3} + \tfrac{1}{2} \cdot \tfrac{1}{5} + \tfrac{1}{3} \cdot 0 \\
&= 0 + \tfrac{1}{10} + 0 \\
&= \tfrac{1}{10} \approx 0{,}100000
\end{aligned}
```

### Entrada (2, 1): fila 2 de $A$ por columna 1 de $A$

```math
\begin{aligned}
(A^2)_{21} &= a_{21}\,a_{11} + a_{22}\,a_{21} + a_{23}\,a_{31} \\
&= \tfrac{1}{4} \cdot 0 + 0 \cdot \tfrac{1}{4} + \tfrac{1}{5} \cdot \tfrac{1}{6} \\
&= 0 + 0 + \tfrac{1}{30} \\
&= \tfrac{1}{30} \approx 0{,}033333
\end{aligned}
```

### Entrada (2, 2): fila 2 de $A$ por columna 2 de $A$

```math
\begin{aligned}
(A^2)_{22} &= a_{21}\,a_{12} + a_{22}\,a_{22} + a_{23}\,a_{32} \\
&= \tfrac{1}{4} \cdot \tfrac{1}{2} + 0 \cdot 0 + \tfrac{1}{5} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{8} + 0 + \tfrac{1}{35} \\
&= \tfrac{43}{280} \approx 0{,}153571
\end{aligned}
```

### Entrada (2, 3): fila 2 de $A$ por columna 3 de $A$

```math
\begin{aligned}
(A^2)_{23} &= a_{21}\,a_{13} + a_{22}\,a_{23} + a_{23}\,a_{33} \\
&= \tfrac{1}{4} \cdot \tfrac{1}{3} + 0 \cdot \tfrac{1}{5} + \tfrac{1}{5} \cdot 0 \\
&= \tfrac{1}{12} + 0 + 0 \\
&= \tfrac{1}{12} \approx 0{,}083333
\end{aligned}
```

### Entrada (3, 1): fila 3 de $A$ por columna 1 de $A$

```math
\begin{aligned}
(A^2)_{31} &= a_{31}\,a_{11} + a_{32}\,a_{21} + a_{33}\,a_{31} \\
&= \tfrac{1}{6} \cdot 0 + \tfrac{1}{7} \cdot \tfrac{1}{4} + 0 \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{28} + 0 \\
&= \tfrac{1}{28} \approx 0{,}035714
\end{aligned}
```

### Entrada (3, 2): fila 3 de $A$ por columna 2 de $A$

```math
\begin{aligned}
(A^2)_{32} &= a_{31}\,a_{12} + a_{32}\,a_{22} + a_{33}\,a_{32} \\
&= \tfrac{1}{6} \cdot \tfrac{1}{2} + \tfrac{1}{7} \cdot 0 + 0 \cdot \tfrac{1}{7} \\
&= \tfrac{1}{12} + 0 + 0 \\
&= \tfrac{1}{12} \approx 0{,}083333
\end{aligned}
```

### Entrada (3, 3): fila 3 de $A$ por columna 3 de $A$

```math
\begin{aligned}
(A^2)_{33} &= a_{31}\,a_{13} + a_{32}\,a_{23} + a_{33}\,a_{33} \\
&= \tfrac{1}{6} \cdot \tfrac{1}{3} + \tfrac{1}{7} \cdot \tfrac{1}{5} + 0 \cdot 0 \\
&= \tfrac{1}{18} + \tfrac{1}{35} + 0 \\
&= \tfrac{53}{630} \approx 0{,}084127
\end{aligned}
```

## 3. Resultado

Con fracciones exactas:

```math
A^2 = \begin{pmatrix} \tfrac{13}{72} & \tfrac{1}{21} & \tfrac{1}{10} \\ \tfrac{1}{30} & \tfrac{43}{280} & \tfrac{1}{12} \\ \tfrac{1}{28} & \tfrac{1}{12} & \tfrac{53}{630} \end{pmatrix}
```

En decimales:

```math
A^2 \approx \begin{pmatrix} 0{,}180556 & 0{,}047619 & 0{,}100000 \\ 0{,}033333 & 0{,}153571 & 0{,}083333 \\ 0{,}035714 & 0{,}083333 & 0{,}084127 \end{pmatrix}
```

Estos valores coinciden con la salida de `scripts/matrix_power.py` para $n = 2$, guardada en [results/A_power_2.txt](../results/A_power_2.txt).

## 4. Comparación de $A$ y $A^2$

### Los valores lado a lado

| Entrada | $A$ | $A^2$ | Cambio |
|---|---|---|---|
| (1, 1) | $0$ | $\tfrac{13}{72} \approx 0{,}180556$ | aumenta |
| (1, 2) | $\tfrac12 = 0{,}5$ | $\tfrac{1}{21} \approx 0{,}047619$ | disminuye |
| (1, 3) | $\tfrac13 \approx 0{,}333333$ | $\tfrac{1}{10} = 0{,}1$ | disminuye |
| (2, 1) | $\tfrac14 = 0{,}25$ | $\tfrac{1}{30} \approx 0{,}033333$ | disminuye |
| (2, 2) | $0$ | $\tfrac{43}{280} \approx 0{,}153571$ | aumenta |
| (2, 3) | $\tfrac15 = 0{,}2$ | $\tfrac{1}{12} \approx 0{,}083333$ | disminuye |
| (3, 1) | $\tfrac16 \approx 0{,}166667$ | $\tfrac{1}{28} \approx 0{,}035714$ | disminuye |
| (3, 2) | $\tfrac17 \approx 0{,}142857$ | $\tfrac{1}{12} \approx 0{,}083333$ | disminuye |
| (3, 3) | $0$ | $\tfrac{53}{630} \approx 0{,}084127$ | aumenta |

### Observaciones

**1. Todas las entradas fuera de la diagonal principal disminuyeron.** Las seis entradas fuera de la diagonal de $A^2$ son menores que las entradas correspondientes de $A$.

**2. Las entradas de la diagonal principal, que valían $0$ en $A$, se volvieron positivas en $A^2$.**

La razón es que una entrada de un producto no depende solo de la entrada en la misma posición. La entrada $(i, j)$ de $A^2$ es la fila $i$ de $A$ por la columna $j$ de $A$, es decir, una suma de productos:

```math
(A^2)_{ij} = a_{i1}\,a_{1j} + a_{i2}\,a_{2j} + a_{i3}\,a_{3j}
```

Para una entrada diagonal ($j = i$), el término $a_{ii}\,a_{ii}$ vale $0$, porque $a_{ii} = 0$. Los otros dos términos son productos de dos entradas fuera de la diagonal de $A$, que son todas positivas. Por ejemplo:

```math
(A^2)_{11} = \underbrace{a_{11}\,a_{11}}_{= 0} + \underbrace{a_{12}\,a_{21}}_{> 0} + \underbrace{a_{13}\,a_{31}}_{> 0} > 0
```

Así, cada entrada diagonal de $A^2$ es una suma de números positivos y, por lo tanto, es positiva.

Nota: las entradas de $A$ son **no negativas** (las entradas diagonales valen $0$), no todas positivas. Solo las entradas fuera de la diagonal son positivas, y son ellas las que hacen positiva la diagonal de $A^2$.

## 5. La regla para $A^3 = A^2 \cdot A$

$A^3$ se calcula a partir del resultado de la sección 3: $A^3 = A^2 \cdot A$. Escribimos las entradas de $A^2$ como $b_{ij}$:

```math
A^2 = \begin{pmatrix} b_{11} & b_{12} & b_{13} \\ b_{21} & b_{22} & b_{23} \\ b_{31} & b_{32} & b_{33} \end{pmatrix}
  = \begin{pmatrix} \tfrac{13}{72} & \tfrac{1}{21} & \tfrac{1}{10} \\ \tfrac{1}{30} & \tfrac{43}{280} & \tfrac{1}{12} \\ \tfrac{1}{28} & \tfrac{1}{12} & \tfrac{53}{630} \end{pmatrix}
```

La entrada de la fila $i$ y la columna $j$ de $A^3$ es **la fila $i$ de $A^2$ por la columna $j$ de $A$**:

```math
(A^3)_{ij} = b_{i1}\,a_{1j} + b_{i2}\,a_{2j} + b_{i3}\,a_{3j}
```

El script `scripts/matrix_power.py` calcula en cambio $A^3 = A \cdot A^2$. Ambos dan la misma matriz, porque $A^2 \cdot A = (A \cdot A) \cdot A = A \cdot (A \cdot A) = A \cdot A^2$ (el producto de matrices es asociativo).

## 6. Las nueve entradas de $A^3$

### Entrada (1, 1): fila 1 de $A^2$ por columna 1 de $A$

```math
\begin{aligned}
(A^3)_{11} &= b_{11}\,a_{11} + b_{12}\,a_{21} + b_{13}\,a_{31} \\
&= \tfrac{13}{72} \cdot 0 + \tfrac{1}{21} \cdot \tfrac{1}{4} + \tfrac{1}{10} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{84} + \tfrac{1}{60} \\
&= \tfrac{1}{35} \approx 0{,}028571
\end{aligned}
```

### Entrada (1, 2): fila 1 de $A^2$ por columna 2 de $A$

```math
\begin{aligned}
(A^3)_{12} &= b_{11}\,a_{12} + b_{12}\,a_{22} + b_{13}\,a_{32} \\
&= \tfrac{13}{72} \cdot \tfrac{1}{2} + \tfrac{1}{21} \cdot 0 + \tfrac{1}{10} \cdot \tfrac{1}{7} \\
&= \tfrac{13}{144} + 0 + \tfrac{1}{70} \\
&= \tfrac{527}{5040} \approx 0{,}104563
\end{aligned}
```

### Entrada (1, 3): fila 1 de $A^2$ por columna 3 de $A$

```math
\begin{aligned}
(A^3)_{13} &= b_{11}\,a_{13} + b_{12}\,a_{23} + b_{13}\,a_{33} \\
&= \tfrac{13}{72} \cdot \tfrac{1}{3} + \tfrac{1}{21} \cdot \tfrac{1}{5} + \tfrac{1}{10} \cdot 0 \\
&= \tfrac{13}{216} + \tfrac{1}{105} + 0 \\
&= \tfrac{527}{7560} \approx 0{,}069709
\end{aligned}
```

### Entrada (2, 1): fila 2 de $A^2$ por columna 1 de $A$

```math
\begin{aligned}
(A^3)_{21} &= b_{21}\,a_{11} + b_{22}\,a_{21} + b_{23}\,a_{31} \\
&= \tfrac{1}{30} \cdot 0 + \tfrac{43}{280} \cdot \tfrac{1}{4} + \tfrac{1}{12} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{43}{1120} + \tfrac{1}{72} \\
&= \tfrac{527}{10080} \approx 0{,}052282
\end{aligned}
```

### Entrada (2, 2): fila 2 de $A^2$ por columna 2 de $A$

```math
\begin{aligned}
(A^3)_{22} &= b_{21}\,a_{12} + b_{22}\,a_{22} + b_{23}\,a_{32} \\
&= \tfrac{1}{30} \cdot \tfrac{1}{2} + \tfrac{43}{280} \cdot 0 + \tfrac{1}{12} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{60} + 0 + \tfrac{1}{84} \\
&= \tfrac{1}{35} \approx 0{,}028571
\end{aligned}
```

### Entrada (2, 3): fila 2 de $A^2$ por columna 3 de $A$

```math
\begin{aligned}
(A^3)_{23} &= b_{21}\,a_{13} + b_{22}\,a_{23} + b_{23}\,a_{33} \\
&= \tfrac{1}{30} \cdot \tfrac{1}{3} + \tfrac{43}{280} \cdot \tfrac{1}{5} + \tfrac{1}{12} \cdot 0 \\
&= \tfrac{1}{90} + \tfrac{43}{1400} + 0 \\
&= \tfrac{527}{12600} \approx 0{,}041825
\end{aligned}
```

### Entrada (3, 1): fila 3 de $A^2$ por columna 1 de $A$

```math
\begin{aligned}
(A^3)_{31} &= b_{31}\,a_{11} + b_{32}\,a_{21} + b_{33}\,a_{31} \\
&= \tfrac{1}{28} \cdot 0 + \tfrac{1}{12} \cdot \tfrac{1}{4} + \tfrac{53}{630} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{48} + \tfrac{53}{3780} \\
&= \tfrac{527}{15120} \approx 0{,}034854
\end{aligned}
```

### Entrada (3, 2): fila 3 de $A^2$ por columna 2 de $A$

```math
\begin{aligned}
(A^3)_{32} &= b_{31}\,a_{12} + b_{32}\,a_{22} + b_{33}\,a_{32} \\
&= \tfrac{1}{28} \cdot \tfrac{1}{2} + \tfrac{1}{12} \cdot 0 + \tfrac{53}{630} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{56} + 0 + \tfrac{53}{4410} \\
&= \tfrac{527}{17640} \approx 0{,}029875
\end{aligned}
```

### Entrada (3, 3): fila 3 de $A^2$ por columna 3 de $A$

```math
\begin{aligned}
(A^3)_{33} &= b_{31}\,a_{13} + b_{32}\,a_{23} + b_{33}\,a_{33} \\
&= \tfrac{1}{28} \cdot \tfrac{1}{3} + \tfrac{1}{12} \cdot \tfrac{1}{5} + \tfrac{53}{630} \cdot 0 \\
&= \tfrac{1}{84} + \tfrac{1}{60} + 0 \\
&= \tfrac{1}{35} \approx 0{,}028571
\end{aligned}
```

## 7. Resultado

Con fracciones exactas:

```math
A^3 = \begin{pmatrix} \tfrac{1}{35} & \tfrac{527}{5040} & \tfrac{527}{7560} \\ \tfrac{527}{10080} & \tfrac{1}{35} & \tfrac{527}{12600} \\ \tfrac{527}{15120} & \tfrac{527}{17640} & \tfrac{1}{35} \end{pmatrix}
```

En decimales:

```math
A^3 \approx \begin{pmatrix} 0{,}028571 & 0{,}104563 & 0{,}069709 \\ 0{,}052282 & 0{,}028571 & 0{,}041825 \\ 0{,}034854 & 0{,}029875 & 0{,}028571 \end{pmatrix}
```

Estos valores coinciden con la salida de `scripts/matrix_power.py` para $n = 3$, guardada en [results/A_power_3.txt](../results/A_power_3.txt).

## 8. Comparación de $A^2$ y $A^3$

### Los valores lado a lado

| Entrada | $A^2$ | $A^3$ | Cambio |
|---|---|---|---|
| (1, 1) | $\tfrac{13}{72} \approx 0{,}180556$ | $\tfrac{1}{35} \approx 0{,}028571$ | disminuye |
| (1, 2) | $\tfrac{1}{21} \approx 0{,}047619$ | $\tfrac{527}{5040} \approx 0{,}104563$ | aumenta |
| (1, 3) | $\tfrac{1}{10} \approx 0{,}100000$ | $\tfrac{527}{7560} \approx 0{,}069709$ | disminuye |
| (2, 1) | $\tfrac{1}{30} \approx 0{,}033333$ | $\tfrac{527}{10080} \approx 0{,}052282$ | aumenta |
| (2, 2) | $\tfrac{43}{280} \approx 0{,}153571$ | $\tfrac{1}{35} \approx 0{,}028571$ | disminuye |
| (2, 3) | $\tfrac{1}{12} \approx 0{,}083333$ | $\tfrac{527}{12600} \approx 0{,}041825$ | disminuye |
| (3, 1) | $\tfrac{1}{28} \approx 0{,}035714$ | $\tfrac{527}{15120} \approx 0{,}034854$ | disminuye |
| (3, 2) | $\tfrac{1}{12} \approx 0{,}083333$ | $\tfrac{527}{17640} \approx 0{,}029875$ | disminuye |
| (3, 3) | $\tfrac{53}{630} \approx 0{,}084127$ | $\tfrac{1}{35} \approx 0{,}028571$ | disminuye |

## 9. $A^4$ obtenida con la calculadora en línea

$A^4 = A^3 \cdot A$ no se calculó a mano aquí. Se obtuvo con la calculadora en línea [Matrix multiplication (matrix.reshish.com)](https://matrix.reshish.com/matrix-multiplication/):

![A^4 calculada con la calculadora de matrices en línea](../numerical_analysis/images/A_power_4_calculator.png)

Con fracciones exactas:

```math
A^4 = \begin{pmatrix} \tfrac{6851}{181440} & \tfrac{1283}{52920} & \tfrac{767}{25200} \\ \tfrac{1067}{75600} & \tfrac{22661}{705600} & \tfrac{3499}{151200} \\ \tfrac{863}{70560} & \tfrac{4553}{211680} & \tfrac{27931}{1587600} \end{pmatrix}
```

En decimales:

```math
A^4 \approx \begin{pmatrix} 0{,}037759 & 0{,}024244 & 0{,}030437 \\ 0{,}014114 & 0{,}032116 & 0{,}023142 \\ 0{,}012231 & 0{,}021509 & 0{,}017593 \end{pmatrix}
```

## 10. Comparación de $A^3$ y $A^4$

### Los valores lado a lado

| Entrada | $A^3$ | $A^4$ | Cambio |
|---|---|---|---|
| (1, 1) | $\tfrac{1}{35} \approx 0{,}028571$ | $\tfrac{6851}{181440} \approx 0{,}037759$ | aumenta |
| (1, 2) | $\tfrac{527}{5040} \approx 0{,}104563$ | $\tfrac{1283}{52920} \approx 0{,}024244$ | disminuye |
| (1, 3) | $\tfrac{527}{7560} \approx 0{,}069709$ | $\tfrac{767}{25200} \approx 0{,}030437$ | disminuye |
| (2, 1) | $\tfrac{527}{10080} \approx 0{,}052282$ | $\tfrac{1067}{75600} \approx 0{,}014114$ | disminuye |
| (2, 2) | $\tfrac{1}{35} \approx 0{,}028571$ | $\tfrac{22661}{705600} \approx 0{,}032116$ | aumenta |
| (2, 3) | $\tfrac{527}{12600} \approx 0{,}041825$ | $\tfrac{3499}{151200} \approx 0{,}023142$ | disminuye |
| (3, 1) | $\tfrac{527}{15120} \approx 0{,}034854$ | $\tfrac{863}{70560} \approx 0{,}012231$ | disminuye |
| (3, 2) | $\tfrac{527}{17640} \approx 0{,}029875$ | $\tfrac{4553}{211680} \approx 0{,}021509$ | disminuye |
| (3, 3) | $\tfrac{1}{35} \approx 0{,}028571$ | $\tfrac{27931}{1587600} \approx 0{,}017593$ | disminuye |

## 11. Lo que muestran los números

Al ejecutar `scripts/matrix_power.py` con un $n$ grande, se ve que las entradas se acercan mucho a $0$: para $n = 50$ son todas del orden de $10^{-15}$ (ver [results/A_power_50.txt](../results/A_power_50.txt)). Esto es un indicio, no una demostración: calcular $A^n$ para algunos valores de $n$ no puede mostrar lo que pasa para todo $n$.

Lo que hay que demostrar es que $A^k$ tiende a la matriz nula, es decir, que cada entrada de $A^k$ tiende a $0$ cuando $k \to +\infty$.

### La entrada más grande de cada potencia calculada

La tabla siguiente da la entrada más grande $m_k$ de cada potencia calculada hasta ahora: $k = 0, 1, 2, 3, 10, 50$ a partir de la carpeta [results/](../results/), y $k = 4$ a partir de la calculadora en línea (sección 9). La última columna muestra cuánto disminuye la entrada más grande de una potencia a la siguiente.

| $k$ | Entrada más grande $m_k$ | Posición | Decimal | Cociente $m_k / m_{k-1}$ |
|---|---|---|---|---|
| 0 | $1$ | (1, 1), (2, 2), (3, 3) | $1$ | – |
| 1 | $\tfrac{1}{2}$ | (1, 2) | $0{,}5$ | $0{,}5$ |
| 2 | $\tfrac{13}{72}$ | (1, 1) | $\approx 0{,}180556$ | $\approx 0{,}361$ |
| 3 | $\tfrac{527}{5040}$ | (1, 2) | $\approx 0{,}104563$ | $\approx 0{,}579$ |
| 4 | $\tfrac{6851}{181440}$ | (1, 1) | $\approx 0{,}037759$ | $\approx 0{,}361$ |
| 10 | – | (1, 2) | $\approx 6{,}497568 \times 10^{-4}$ | – |
| 50 | – | (1, 2) | $\approx 1{,}924893 \times 10^{-15}$ | – |

- Para $k = 0$, $A^0$ es la matriz identidad, así que la entrada más grande es $1$, en las tres posiciones diagonales.
- Para $k = 10$ y $k = 50$, las fracciones exactas son muy largas, así que solo se dan los decimales.
- El cociente necesita la potencia anterior, y $A^9$ y $A^{49}$ no se calcularon, así que el cociente queda vacío para $k = 10$ y $k = 50$.

## 12. Fuentes

- El producto $A \cdot A$ también se calculó con la calculadora en línea [Matrix multiplication (matrix.reshish.com)](https://matrix.reshish.com/matrix-multiplication/), que da el mismo resultado. $A^4$, en la sección 9, se tomó de la misma calculadora.

## 13. De los indicios a la demostración

Hasta aquí, hemos reunido indicios y sentado las bases. La tabla de la sección 11 muestra que la entrada más grande disminuye para las potencias calculadas, pero comprobar las potencias una por una nunca podrá cubrirlas todas: hay infinitos valores de $k$. A partir de aquí, el razonamiento tiene que ser teórico.

La demostración de que $A^k$ tiende a la matriz nula continúa en [proof.md](proof.md).
