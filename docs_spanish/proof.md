# Demostración: $A^k$ tiende a la matriz nula

Esta página demuestra que las potencias de

```math
A = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

tienden a la matriz nula cuando $k \to +\infty$. Continúa el [análisis numérico](numerical_analysis.md), que calculó las primeras potencias de $A$ y mostró, como indicio, que su entrada más grande disminuye. Comprobar las potencias una por una no puede cubrir todos los $k$, así que el razonamiento aquí es teórico.

## 1. La idea: acotar la entrada más grande

Sea $m_k$ la entrada más grande de $A^k$. Cada entrada de $A^k$ está entre $0$ y $m_k$, así que si $m_k$ tiende a $0$, todas las entradas quedan atrapadas y tienden a $0$ con ella: un solo número que controlar en lugar de nueve. Centrarse en la entrada más grande es, por tanto, una estrategia que elegimos. No es todavía un hecho conocido, y aún hay que demostrarlo para $A$.

El plan es encontrar un número $x$ con $0 \leq x < 1$ tal que, en cada multiplicación $A^k = A^{k-1} \cdot A$, la nueva entrada más grande sea como mucho $x$ veces la anterior:

```math
m_k \leq x \, m_{k-1} \quad \text{para todo } k \geq 2
```

Si tal $x$ existe, aplicar esta cota una y otra vez da

```math
m_k \leq x \, m_{k-1} \leq x^2 \, m_{k-2} \leq \cdots \leq x^{k-1} \, m_1
```

### Por qué la potencia de $x$ es $k - 1$

La cota $m_k \leq x \, m_{k-1}$ se cumple en cada paso, así que se puede aplicar de nuevo a $m_{k-1}$, luego a $m_{k-2}$, y así sucesivamente. Cada vez que se aplica, aparece un factor $x$ más.

Por ejemplo, con $k = 4$, la cota da una desigualdad para cada paso:

```math
m_4 \leq x \, m_3, \qquad m_3 \leq x \, m_2, \qquad m_2 \leq x \, m_1
```

Sustituyendo cada una en la anterior:

```math
m_4 \leq x \, m_3 \leq x \, (x \, m_2) = x^2 \, m_2 \leq x^2 \, (x \, m_1) = x^3 \, m_1
```

1. $m_4 \leq x \, m_3$: un factor $x$.
2. $m_3$ se sustituye por el valor mayor $x \, m_2$: dos factores, $x^2$.
3. $m_2$ se sustituye por el valor mayor $x \, m_1$: tres factores, $x^3$.

Bajar de $m_k$ a $m_1$ lleva $k - 1$ pasos ($k \to k-1 \to \cdots \to 1$), y cada paso añade un factor $x$. Esto da $x^{k-1}$. La cadena se detiene en $m_1$ porque es un número conocido: $m_1 = \tfrac12$, la entrada más grande de $A$. Así, $m_k \leq \tfrac12 \, x^{k-1}$.

Sustituir $m_3$ por el valor mayor $x \, m_2$ dentro de $x \, m_3$ mantiene la desigualdad solo porque $x \geq 0$: multiplicar ambos lados de una desigualdad por un número negativo la invertiría. Por eso se exige $0 \leq x < 1$. La condición $x < 1$ es lo que hace que $x^{k-1}$ tienda a $0$ cuando $k$ crece: por ejemplo, $0{,}6^{10} \approx 0{,}006$ y $0{,}6^{50} \approx 8 \times 10^{-12}$.

### Conclusión del plan

Como $0 \leq x < 1$, $x^{k-1} \to 0$, así que $m_k \to 0$. Cada entrada de $A^k$ está entre $0$ y $m_k$, así que cada entrada tiende a $0$.

Dos puntos importan en cómo se enuncia esto:

- **La cota es sobre la entrada más grande, no sobre cada entrada.** Una entrada puede crecer de una potencia a la siguiente: $(1, 2)$ creció de $A^2$ a $A^3$, y $(1, 1)$ y $(2, 2)$ crecieron de $A^3$ a $A^4$. Esto no importa: una entrada que crece sigue siendo como mucho la nueva entrada más grande $m_k$, que a su vez es como mucho $x \, m_{k-1}$. Lo que no debe crecer es la entrada más grande.
- **$x$ debe ser el mismo en cada paso.** Si el factor dependiera de $k$ y se acercara cada vez más a $1$, las entradas podrían disminuir cada vez menos y quedarse antes de llegar a $0$.

## 2. El enfoque: una potencia cualquiera

Para demostrar la cota para todo $k$, tomamos una potencia cualquiera $A^{k-1}$ y usamos solo dos hechos sobre ella:

1. todas sus entradas son no negativas;
2. su entrada más grande es $m_{k-1}$.

Solo a partir de estos dos hechos, hay que mostrar que la entrada más grande de la potencia siguiente, $A^k = A^{k-1} \cdot A$, cumple

```math
m_k \leq x \, m_{k-1}
```

para un número fijo $x$ con $0 \leq x < 1$, el mismo para todo $k$.

Como $k$ es cualquiera, este único razonamiento cubre todos los pasos a la vez. Convierte «cierto para las cuatro primeras potencias» en «cierto para todo $k$».

## 3. Paso 1: las entradas de $A^k$ en función de $A^{k-1}$

Sean $c_{ij}$ las entradas de la potencia cualquiera $A^{k-1}$, y sea $A$ la matriz original:

```math
A^{k-1} = \begin{pmatrix} c_{11} & c_{12} & c_{13} \\ c_{21} & c_{22} & c_{23} \\ c_{31} & c_{32} & c_{33} \end{pmatrix},
\qquad
A = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

Los únicos hechos que se usan sobre $A^{k-1}$ son los dos de la sección 2. Como $m_{k-1}$ es la entrada más grande, cada entrada es como mucho $m_{k-1}$, esté donde esté la entrada más grande:

```math
0 \leq c_{ij} \leq m_{k-1} \quad \text{para todos } i, j
```

No hace falta saber qué entrada es la más grande: solo se usa que ninguna entrada es mayor que $m_{k-1}$.

Multiplicando $A^{k-1}$ por $A$ (fila $i$ de $A^{k-1}$ por columna $j$ de $A$) se obtiene la potencia siguiente:

```math
A^k = A^{k-1} \cdot A =
\begin{pmatrix}
\dfrac{c_{12}}{4} + \dfrac{c_{13}}{6} & \dfrac{c_{11}}{2} + \dfrac{c_{13}}{7} & \dfrac{c_{11}}{3} + \dfrac{c_{12}}{5} \\[2mm]
\dfrac{c_{22}}{4} + \dfrac{c_{23}}{6} & \dfrac{c_{21}}{2} + \dfrac{c_{23}}{7} & \dfrac{c_{21}}{3} + \dfrac{c_{22}}{5} \\[2mm]
\dfrac{c_{32}}{4} + \dfrac{c_{33}}{6} & \dfrac{c_{31}}{2} + \dfrac{c_{33}}{7} & \dfrac{c_{31}}{3} + \dfrac{c_{32}}{5}
\end{pmatrix}
```

Cada entrada tiene dos términos en lugar de tres, porque las entradas diagonales de $A$ valen $0$. Por ejemplo, la entrada $(1, 1)$ es $c_{11} \cdot 0 + c_{12} \cdot \tfrac14 + c_{13} \cdot \tfrac16$.

El mismo paso, hecho a mano:

![Paso 1 hecho en el cuaderno](../proof/images/proof_step1_notebook.png)

## 4. Paso 2: acotar cada entrada de $A^k$

Cada $c_{ij}$ es como mucho $m_{k-1}$, y cada $c_{ij}$ está dividido por un número positivo, así que cada término se puede sustituir por el mismo término con $m_{k-1}$ en lugar de $c_{ij}$ sin romper la desigualdad. En cada columna de $A^k$, los denominadores son los mismos en las tres filas, lo que da una cota por columna:

```math
\begin{aligned}
\text{columna 1:} \quad & \frac{c_{i2}}{4} + \frac{c_{i3}}{6} \leq \frac{m_{k-1}}{4} + \frac{m_{k-1}}{6} = \frac{5}{12} \, m_{k-1} \\[2mm]
\text{columna 2:} \quad & \frac{c_{i1}}{2} + \frac{c_{i3}}{7} \leq \frac{m_{k-1}}{2} + \frac{m_{k-1}}{7} = \frac{9}{14} \, m_{k-1} \\[2mm]
\text{columna 3:} \quad & \frac{c_{i1}}{3} + \frac{c_{i2}}{5} \leq \frac{m_{k-1}}{3} + \frac{m_{k-1}}{5} = \frac{8}{15} \, m_{k-1}
\end{aligned}
```

para cada fila $i = 1, 2, 3$. Los tres factores son las sumas de las columnas de $A$:

```math
\frac{5}{12} \approx 0{,}417, \qquad \frac{9}{14} \approx 0{,}643, \qquad \frac{8}{15} \approx 0{,}533
```

El mayor de los tres es $\tfrac{9}{14}$, así que cada entrada de $A^k$, en cualquier columna, es como mucho $\tfrac{9}{14} \, m_{k-1}$.

El mismo paso, hecho a mano para la fila 1 (el mismo razonamiento se aplica a las otras dos filas):

![Paso 2 hecho en el cuaderno](../proof/images/proof_step2_notebook.png)

## 5. Paso 3: conclusión de la cota

$m_k$ es la entrada más grande de $A^k$, así que es una de estas nueve entradas. Por el paso 2, cumple la misma cota:

```math
m_k \leq \frac{9}{14} \, m_{k-1}
```

Esto se mostró para un $k$ cualquiera, usando solo los dos hechos sobre $A^{k-1}$ (sus entradas son no negativas, y su entrada más grande es $m_{k-1}$). Así que la cota se cumple para todo $k \geq 2$, con el mismo factor $\tfrac{9}{14}$ en cada paso.

Es exactamente la cota pedida en la sección 1, con $x = \tfrac{9}{14}$, que cumple $0 \leq x < 1$.

## 6. Paso 4: $A^k$ tiende a la matriz nula

Aplicando la cota del paso 3 una y otra vez, como se explica en la sección 1 («Por qué la potencia de $x$ es $k - 1$»), y usando $m_1 = \tfrac12$:

```math
m_k \leq \left(\frac{9}{14}\right)^{k-1} m_1 = \frac12 \left(\frac{9}{14}\right)^{k-1} \quad \text{para todo } k \geq 1
```

**$\left(\tfrac{9}{14}\right)^{k-1}$ tiende a $0$.** Como $0 \leq \tfrac{9}{14} < 1$, las potencias de $\tfrac{9}{14}$ tienden a $0$ cuando $k \to +\infty$.

**Cada entrada tiende a $0$.** Cada entrada de $A^k$ está entre $0$ y $m_k$, así que

```math
0 \leq (A^k)_{ij} \leq m_k \leq \frac12 \left(\frac{9}{14}\right)^{k-1} \xrightarrow[k \to +\infty]{} 0
```

El lado izquierdo vale $0$ y el derecho tiende a $0$, así que cada entrada $(A^k)_{ij}$, atrapada entre ambos, también tiende a $0$.

**Conclusión.** Las nueve entradas de $A^k$ tienden a $0$, así que

```math
\lim_{k \to +\infty} A^k = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}
```

$A^k$ tiende a la matriz nula cuando $k \to +\infty$. Esto también muestra a qué velocidad: la entrada más grande de $A^k$ es como mucho $\tfrac12 \left(\tfrac{9}{14}\right)^{k-1}$, lo que concuerda con los números calculados en el [análisis numérico](numerical_analysis.md) (por ejemplo, $\tfrac12 \left(\tfrac{9}{14}\right)^{49} \approx 2{,}0 \times 10^{-10}$, y la entrada más grande real de $A^{50}$ es de aproximadamente $1{,}9 \times 10^{-15}$).
