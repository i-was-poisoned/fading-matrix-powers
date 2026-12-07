# Potencias evanescentes de una matriz: guía del proyecto (español)

Esta guía explica todo el proyecto en español, en el orden en que debe leerse.

**Orden de lectura:**

1. [Definiciones](#1-definiciones) y [el problema](#2-el-problema)
2. [El script](#4-un-script-para-calcular-an) ([explicación función por función](scripts.md)) y sus [resultados](../results/)
3. [Observaciones numéricas](#5-observaciones-numéricas)
4. [Análisis numérico](numerical_analysis.md): las primeras potencias calculadas a mano
5. [Demostración](proof.md): $A^k$ tiende a la matriz nula
6. [Resultado](#8-resultado)

Otros idiomas: [English](../docs_english/) · [Français](../docs_french/)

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
- Guarda cada resultado en `results/A_power_<n>.txt`, en la carpeta [results/](../results/) del proyecto.
- Sigue la definición: parte de $I_3$ y multiplica por $A$ un total de $n$ veces.
- Guarda $A$ como fracciones exactas, así que no se acumulan errores de redondeo. Los resultados se muestran en decimal.
- $n = 0$ devuelve la matriz identidad. Un $n$ negativo se rechaza.

Comprobación: la entrada superior izquierda de $A^2$ es $\frac{1}{2} \cdot \frac{1}{4} + \frac{1}{3} \cdot \frac{1}{6} = \frac{1}{8} + \frac{1}{18} \approx 0{,}1806$, que coincide con la salida del script.

Una explicación detallada de cada script, función por función, está en [scripts.md](scripts.md).

## 5. Observaciones numéricas

Salida de `scripts/matrix_power.py` para algunos valores de $n$. Los mismos resultados están guardados en la carpeta [results/](../results/).

**$n = 0$: la matriz identidad $I_3$**

```
A^0 =
  1.000000e+00    0.000000e+00    0.000000e+00
  0.000000e+00    1.000000e+00    0.000000e+00
  0.000000e+00    0.000000e+00    1.000000e+00
```

**$n = 1$: la propia matriz $A$**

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

## 6. Análisis numérico

El [análisis numérico](numerical_analysis.md) calcula a mano las primeras potencias de $A$, con fracciones exactas:

- $A^2$ y $A^3$ entrada por entrada, cada una comparada con la potencia anterior;
- $A^4$ obtenida con una calculadora en línea, comparada con $A^3$;
- la entrada más grande de cada potencia calculada.

Termina explicando por qué los números son indicios pero no una demostración, y remite a la demostración.

## 7. Demostración

La [demostración](proof.md) muestra que la entrada más grande $m_k$ de $A^k$ cumple

```math
m_k \leq \frac{9}{14} \, m_{k-1}
```

en cada paso, usando solo que las entradas de $A^{k-1}$ son no negativas y que su entrada más grande es $m_{k-1}$. El factor $\tfrac{9}{14}$ es la mayor suma de una columna de $A$.

## 8. Resultado

```math
0 \leq (A^k)_{ij} \leq \frac12 \left(\frac{9}{14}\right)^{k-1} \xrightarrow[k \to +\infty]{} 0
```

así que $A^k$ tiende a la matriz nula cuando $k \to +\infty$.
