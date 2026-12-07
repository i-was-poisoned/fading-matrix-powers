# Analyse numérique

Cette page fait les calculs à la main, dans l'ordre, avec des fractions exactes : elle calcule d'abord $A^2 = A \cdot A$ coefficient par coefficient et le compare à $A$, puis elle calcule $A^3 = A^2 \cdot A$ coefficient par coefficient et le compare à $A^2$. Ensuite, elle prend $A^4$ dans un calculateur en ligne, le compare à $A^3$ et regarde comment évolue le plus grand coefficient de $A^k$. Elle s'arrête là où les nombres ne suffisent plus et où une démonstration est nécessaire : la démonstration se trouve dans [proof.md](proof.md).

## 1. La règle

Notons $a_{ij}$ les coefficients de $A$ (ligne $i$, colonne $j$) :

```math
A = \begin{pmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{pmatrix}
  = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

Le coefficient de la ligne $i$ et de la colonne $j$ de $A^2$ est **la ligne $i$ de $A$ multipliée par la colonne $j$ de $A$** : on multiplie les coefficients terme à terme et on additionne les produits.

```math
(A^2)_{ij} = a_{i1}\,a_{1j} + a_{i2}\,a_{2j} + a_{i3}\,a_{3j}
```

Dans chaque produit, le premier indice du premier facteur est $i$ (la ligne), le second indice du second facteur est $j$ (la colonne), et les indices du milieu sont égaux (1, 2, puis 3).

## 2. Les neuf coefficients de $A^2$

### Coefficient (1, 1) : ligne 1 de $A$ multipliée par la colonne 1 de $A$

```math
\begin{aligned}
(A^2)_{11} &= a_{11}\,a_{11} + a_{12}\,a_{21} + a_{13}\,a_{31} \\
&= 0 \cdot 0 + \tfrac{1}{2} \cdot \tfrac{1}{4} + \tfrac{1}{3} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{8} + \tfrac{1}{18} \\
&= \tfrac{13}{72} \approx 0{,}180556
\end{aligned}
```

### Coefficient (1, 2) : ligne 1 de $A$ multipliée par la colonne 2 de $A$

```math
\begin{aligned}
(A^2)_{12} &= a_{11}\,a_{12} + a_{12}\,a_{22} + a_{13}\,a_{32} \\
&= 0 \cdot \tfrac{1}{2} + \tfrac{1}{2} \cdot 0 + \tfrac{1}{3} \cdot \tfrac{1}{7} \\
&= 0 + 0 + \tfrac{1}{21} \\
&= \tfrac{1}{21} \approx 0{,}047619
\end{aligned}
```

### Coefficient (1, 3) : ligne 1 de $A$ multipliée par la colonne 3 de $A$

```math
\begin{aligned}
(A^2)_{13} &= a_{11}\,a_{13} + a_{12}\,a_{23} + a_{13}\,a_{33} \\
&= 0 \cdot \tfrac{1}{3} + \tfrac{1}{2} \cdot \tfrac{1}{5} + \tfrac{1}{3} \cdot 0 \\
&= 0 + \tfrac{1}{10} + 0 \\
&= \tfrac{1}{10} \approx 0{,}100000
\end{aligned}
```

### Coefficient (2, 1) : ligne 2 de $A$ multipliée par la colonne 1 de $A$

```math
\begin{aligned}
(A^2)_{21} &= a_{21}\,a_{11} + a_{22}\,a_{21} + a_{23}\,a_{31} \\
&= \tfrac{1}{4} \cdot 0 + 0 \cdot \tfrac{1}{4} + \tfrac{1}{5} \cdot \tfrac{1}{6} \\
&= 0 + 0 + \tfrac{1}{30} \\
&= \tfrac{1}{30} \approx 0{,}033333
\end{aligned}
```

### Coefficient (2, 2) : ligne 2 de $A$ multipliée par la colonne 2 de $A$

```math
\begin{aligned}
(A^2)_{22} &= a_{21}\,a_{12} + a_{22}\,a_{22} + a_{23}\,a_{32} \\
&= \tfrac{1}{4} \cdot \tfrac{1}{2} + 0 \cdot 0 + \tfrac{1}{5} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{8} + 0 + \tfrac{1}{35} \\
&= \tfrac{43}{280} \approx 0{,}153571
\end{aligned}
```

### Coefficient (2, 3) : ligne 2 de $A$ multipliée par la colonne 3 de $A$

```math
\begin{aligned}
(A^2)_{23} &= a_{21}\,a_{13} + a_{22}\,a_{23} + a_{23}\,a_{33} \\
&= \tfrac{1}{4} \cdot \tfrac{1}{3} + 0 \cdot \tfrac{1}{5} + \tfrac{1}{5} \cdot 0 \\
&= \tfrac{1}{12} + 0 + 0 \\
&= \tfrac{1}{12} \approx 0{,}083333
\end{aligned}
```

### Coefficient (3, 1) : ligne 3 de $A$ multipliée par la colonne 1 de $A$

```math
\begin{aligned}
(A^2)_{31} &= a_{31}\,a_{11} + a_{32}\,a_{21} + a_{33}\,a_{31} \\
&= \tfrac{1}{6} \cdot 0 + \tfrac{1}{7} \cdot \tfrac{1}{4} + 0 \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{28} + 0 \\
&= \tfrac{1}{28} \approx 0{,}035714
\end{aligned}
```

### Coefficient (3, 2) : ligne 3 de $A$ multipliée par la colonne 2 de $A$

```math
\begin{aligned}
(A^2)_{32} &= a_{31}\,a_{12} + a_{32}\,a_{22} + a_{33}\,a_{32} \\
&= \tfrac{1}{6} \cdot \tfrac{1}{2} + \tfrac{1}{7} \cdot 0 + 0 \cdot \tfrac{1}{7} \\
&= \tfrac{1}{12} + 0 + 0 \\
&= \tfrac{1}{12} \approx 0{,}083333
\end{aligned}
```

### Coefficient (3, 3) : ligne 3 de $A$ multipliée par la colonne 3 de $A$

```math
\begin{aligned}
(A^2)_{33} &= a_{31}\,a_{13} + a_{32}\,a_{23} + a_{33}\,a_{33} \\
&= \tfrac{1}{6} \cdot \tfrac{1}{3} + \tfrac{1}{7} \cdot \tfrac{1}{5} + 0 \cdot 0 \\
&= \tfrac{1}{18} + \tfrac{1}{35} + 0 \\
&= \tfrac{53}{630} \approx 0{,}084127
\end{aligned}
```

## 3. Résultat

En fractions exactes :

```math
A^2 = \begin{pmatrix} \tfrac{13}{72} & \tfrac{1}{21} & \tfrac{1}{10} \\ \tfrac{1}{30} & \tfrac{43}{280} & \tfrac{1}{12} \\ \tfrac{1}{28} & \tfrac{1}{12} & \tfrac{53}{630} \end{pmatrix}
```

En décimal :

```math
A^2 \approx \begin{pmatrix} 0{,}180556 & 0{,}047619 & 0{,}100000 \\ 0{,}033333 & 0{,}153571 & 0{,}083333 \\ 0{,}035714 & 0{,}083333 & 0{,}084127 \end{pmatrix}
```

Ces valeurs correspondent à la sortie de `scripts/matrix_power.py` pour $n = 2$, enregistrée dans [results/A_power_2.txt](../results/A_power_2.txt).

## 4. Comparaison de $A$ et $A^2$

### Les valeurs côte à côte

| Coefficient | $A$ | $A^2$ | Évolution |
|---|---|---|---|
| (1, 1) | $0$ | $\tfrac{13}{72} \approx 0{,}180556$ | hausse |
| (1, 2) | $\tfrac12 = 0{,}5$ | $\tfrac{1}{21} \approx 0{,}047619$ | baisse |
| (1, 3) | $\tfrac13 \approx 0{,}333333$ | $\tfrac{1}{10} = 0{,}1$ | baisse |
| (2, 1) | $\tfrac14 = 0{,}25$ | $\tfrac{1}{30} \approx 0{,}033333$ | baisse |
| (2, 2) | $0$ | $\tfrac{43}{280} \approx 0{,}153571$ | hausse |
| (2, 3) | $\tfrac15 = 0{,}2$ | $\tfrac{1}{12} \approx 0{,}083333$ | baisse |
| (3, 1) | $\tfrac16 \approx 0{,}166667$ | $\tfrac{1}{28} \approx 0{,}035714$ | baisse |
| (3, 2) | $\tfrac17 \approx 0{,}142857$ | $\tfrac{1}{12} \approx 0{,}083333$ | baisse |
| (3, 3) | $0$ | $\tfrac{53}{630} \approx 0{,}084127$ | hausse |

### Observations

**1. Tous les coefficients hors de la diagonale principale ont diminué.** Les six coefficients hors diagonale de $A^2$ sont plus petits que les coefficients correspondants de $A$.

**2. Les coefficients de la diagonale principale, qui valaient $0$ dans $A$, sont devenus positifs dans $A^2$.**

La raison est qu'un coefficient d'un produit ne dépend pas seulement du coefficient à la même position. Le coefficient $(i, j)$ de $A^2$ est la ligne $i$ de $A$ multipliée par la colonne $j$ de $A$, c'est-à-dire une somme de produits :

```math
(A^2)_{ij} = a_{i1}\,a_{1j} + a_{i2}\,a_{2j} + a_{i3}\,a_{3j}
```

Pour un coefficient diagonal ($j = i$), le terme $a_{ii}\,a_{ii}$ vaut $0$, car $a_{ii} = 0$. Les deux autres termes sont des produits de deux coefficients hors diagonale de $A$, qui sont tous positifs. Par exemple :

```math
(A^2)_{11} = \underbrace{a_{11}\,a_{11}}_{= 0} + \underbrace{a_{12}\,a_{21}}_{> 0} + \underbrace{a_{13}\,a_{31}}_{> 0} > 0
```

Chaque coefficient diagonal de $A^2$ est donc une somme de nombres positifs, et il est donc positif.

Remarque : les coefficients de $A$ sont **positifs ou nuls** (les coefficients diagonaux valent $0$), pas tous strictement positifs. Seuls les coefficients hors diagonale sont strictement positifs, et ce sont eux qui rendent la diagonale de $A^2$ positive.

## 5. La règle pour $A^3 = A^2 \cdot A$

$A^3$ se calcule à partir du résultat de la section 3 : $A^3 = A^2 \cdot A$. Notons $b_{ij}$ les coefficients de $A^2$ :

```math
A^2 = \begin{pmatrix} b_{11} & b_{12} & b_{13} \\ b_{21} & b_{22} & b_{23} \\ b_{31} & b_{32} & b_{33} \end{pmatrix}
  = \begin{pmatrix} \tfrac{13}{72} & \tfrac{1}{21} & \tfrac{1}{10} \\ \tfrac{1}{30} & \tfrac{43}{280} & \tfrac{1}{12} \\ \tfrac{1}{28} & \tfrac{1}{12} & \tfrac{53}{630} \end{pmatrix}
```

Le coefficient de la ligne $i$ et de la colonne $j$ de $A^3$ est **la ligne $i$ de $A^2$ multipliée par la colonne $j$ de $A$** :

```math
(A^3)_{ij} = b_{i1}\,a_{1j} + b_{i2}\,a_{2j} + b_{i3}\,a_{3j}
```

Le script `scripts/matrix_power.py` calcule plutôt $A^3 = A \cdot A^2$. Les deux donnent la même matrice, car $A^2 \cdot A = (A \cdot A) \cdot A = A \cdot (A \cdot A) = A \cdot A^2$ (le produit matriciel est associatif).

## 6. Les neuf coefficients de $A^3$

### Coefficient (1, 1) : ligne 1 de $A^2$ multipliée par la colonne 1 de $A$

```math
\begin{aligned}
(A^3)_{11} &= b_{11}\,a_{11} + b_{12}\,a_{21} + b_{13}\,a_{31} \\
&= \tfrac{13}{72} \cdot 0 + \tfrac{1}{21} \cdot \tfrac{1}{4} + \tfrac{1}{10} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{84} + \tfrac{1}{60} \\
&= \tfrac{1}{35} \approx 0{,}028571
\end{aligned}
```

### Coefficient (1, 2) : ligne 1 de $A^2$ multipliée par la colonne 2 de $A$

```math
\begin{aligned}
(A^3)_{12} &= b_{11}\,a_{12} + b_{12}\,a_{22} + b_{13}\,a_{32} \\
&= \tfrac{13}{72} \cdot \tfrac{1}{2} + \tfrac{1}{21} \cdot 0 + \tfrac{1}{10} \cdot \tfrac{1}{7} \\
&= \tfrac{13}{144} + 0 + \tfrac{1}{70} \\
&= \tfrac{527}{5040} \approx 0{,}104563
\end{aligned}
```

### Coefficient (1, 3) : ligne 1 de $A^2$ multipliée par la colonne 3 de $A$

```math
\begin{aligned}
(A^3)_{13} &= b_{11}\,a_{13} + b_{12}\,a_{23} + b_{13}\,a_{33} \\
&= \tfrac{13}{72} \cdot \tfrac{1}{3} + \tfrac{1}{21} \cdot \tfrac{1}{5} + \tfrac{1}{10} \cdot 0 \\
&= \tfrac{13}{216} + \tfrac{1}{105} + 0 \\
&= \tfrac{527}{7560} \approx 0{,}069709
\end{aligned}
```

### Coefficient (2, 1) : ligne 2 de $A^2$ multipliée par la colonne 1 de $A$

```math
\begin{aligned}
(A^3)_{21} &= b_{21}\,a_{11} + b_{22}\,a_{21} + b_{23}\,a_{31} \\
&= \tfrac{1}{30} \cdot 0 + \tfrac{43}{280} \cdot \tfrac{1}{4} + \tfrac{1}{12} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{43}{1120} + \tfrac{1}{72} \\
&= \tfrac{527}{10080} \approx 0{,}052282
\end{aligned}
```

### Coefficient (2, 2) : ligne 2 de $A^2$ multipliée par la colonne 2 de $A$

```math
\begin{aligned}
(A^3)_{22} &= b_{21}\,a_{12} + b_{22}\,a_{22} + b_{23}\,a_{32} \\
&= \tfrac{1}{30} \cdot \tfrac{1}{2} + \tfrac{43}{280} \cdot 0 + \tfrac{1}{12} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{60} + 0 + \tfrac{1}{84} \\
&= \tfrac{1}{35} \approx 0{,}028571
\end{aligned}
```

### Coefficient (2, 3) : ligne 2 de $A^2$ multipliée par la colonne 3 de $A$

```math
\begin{aligned}
(A^3)_{23} &= b_{21}\,a_{13} + b_{22}\,a_{23} + b_{23}\,a_{33} \\
&= \tfrac{1}{30} \cdot \tfrac{1}{3} + \tfrac{43}{280} \cdot \tfrac{1}{5} + \tfrac{1}{12} \cdot 0 \\
&= \tfrac{1}{90} + \tfrac{43}{1400} + 0 \\
&= \tfrac{527}{12600} \approx 0{,}041825
\end{aligned}
```

### Coefficient (3, 1) : ligne 3 de $A^2$ multipliée par la colonne 1 de $A$

```math
\begin{aligned}
(A^3)_{31} &= b_{31}\,a_{11} + b_{32}\,a_{21} + b_{33}\,a_{31} \\
&= \tfrac{1}{28} \cdot 0 + \tfrac{1}{12} \cdot \tfrac{1}{4} + \tfrac{53}{630} \cdot \tfrac{1}{6} \\
&= 0 + \tfrac{1}{48} + \tfrac{53}{3780} \\
&= \tfrac{527}{15120} \approx 0{,}034854
\end{aligned}
```

### Coefficient (3, 2) : ligne 3 de $A^2$ multipliée par la colonne 2 de $A$

```math
\begin{aligned}
(A^3)_{32} &= b_{31}\,a_{12} + b_{32}\,a_{22} + b_{33}\,a_{32} \\
&= \tfrac{1}{28} \cdot \tfrac{1}{2} + \tfrac{1}{12} \cdot 0 + \tfrac{53}{630} \cdot \tfrac{1}{7} \\
&= \tfrac{1}{56} + 0 + \tfrac{53}{4410} \\
&= \tfrac{527}{17640} \approx 0{,}029875
\end{aligned}
```

### Coefficient (3, 3) : ligne 3 de $A^2$ multipliée par la colonne 3 de $A$

```math
\begin{aligned}
(A^3)_{33} &= b_{31}\,a_{13} + b_{32}\,a_{23} + b_{33}\,a_{33} \\
&= \tfrac{1}{28} \cdot \tfrac{1}{3} + \tfrac{1}{12} \cdot \tfrac{1}{5} + \tfrac{53}{630} \cdot 0 \\
&= \tfrac{1}{84} + \tfrac{1}{60} + 0 \\
&= \tfrac{1}{35} \approx 0{,}028571
\end{aligned}
```

## 7. Résultat

En fractions exactes :

```math
A^3 = \begin{pmatrix} \tfrac{1}{35} & \tfrac{527}{5040} & \tfrac{527}{7560} \\ \tfrac{527}{10080} & \tfrac{1}{35} & \tfrac{527}{12600} \\ \tfrac{527}{15120} & \tfrac{527}{17640} & \tfrac{1}{35} \end{pmatrix}
```

En décimal :

```math
A^3 \approx \begin{pmatrix} 0{,}028571 & 0{,}104563 & 0{,}069709 \\ 0{,}052282 & 0{,}028571 & 0{,}041825 \\ 0{,}034854 & 0{,}029875 & 0{,}028571 \end{pmatrix}
```

Ces valeurs correspondent à la sortie de `scripts/matrix_power.py` pour $n = 3$, enregistrée dans [results/A_power_3.txt](../results/A_power_3.txt).

## 8. Comparaison de $A^2$ et $A^3$

### Les valeurs côte à côte

| Coefficient | $A^2$ | $A^3$ | Évolution |
|---|---|---|---|
| (1, 1) | $\tfrac{13}{72} \approx 0{,}180556$ | $\tfrac{1}{35} \approx 0{,}028571$ | baisse |
| (1, 2) | $\tfrac{1}{21} \approx 0{,}047619$ | $\tfrac{527}{5040} \approx 0{,}104563$ | hausse |
| (1, 3) | $\tfrac{1}{10} \approx 0{,}100000$ | $\tfrac{527}{7560} \approx 0{,}069709$ | baisse |
| (2, 1) | $\tfrac{1}{30} \approx 0{,}033333$ | $\tfrac{527}{10080} \approx 0{,}052282$ | hausse |
| (2, 2) | $\tfrac{43}{280} \approx 0{,}153571$ | $\tfrac{1}{35} \approx 0{,}028571$ | baisse |
| (2, 3) | $\tfrac{1}{12} \approx 0{,}083333$ | $\tfrac{527}{12600} \approx 0{,}041825$ | baisse |
| (3, 1) | $\tfrac{1}{28} \approx 0{,}035714$ | $\tfrac{527}{15120} \approx 0{,}034854$ | baisse |
| (3, 2) | $\tfrac{1}{12} \approx 0{,}083333$ | $\tfrac{527}{17640} \approx 0{,}029875$ | baisse |
| (3, 3) | $\tfrac{53}{630} \approx 0{,}084127$ | $\tfrac{1}{35} \approx 0{,}028571$ | baisse |

## 9. $A^4$ obtenu avec le calculateur en ligne

$A^4 = A^3 \cdot A$ n'a pas été calculé à la main ici. Il a été obtenu avec le calculateur en ligne [Matrix multiplication (matrix.reshish.com)](https://matrix.reshish.com/matrix-multiplication/) :

![A^4 calculé avec le calculateur de matrices en ligne](../numerical_analysis/images/A_power_4_calculator.png)

En fractions exactes :

```math
A^4 = \begin{pmatrix} \tfrac{6851}{181440} & \tfrac{1283}{52920} & \tfrac{767}{25200} \\ \tfrac{1067}{75600} & \tfrac{22661}{705600} & \tfrac{3499}{151200} \\ \tfrac{863}{70560} & \tfrac{4553}{211680} & \tfrac{27931}{1587600} \end{pmatrix}
```

En décimal :

```math
A^4 \approx \begin{pmatrix} 0{,}037759 & 0{,}024244 & 0{,}030437 \\ 0{,}014114 & 0{,}032116 & 0{,}023142 \\ 0{,}012231 & 0{,}021509 & 0{,}017593 \end{pmatrix}
```

## 10. Comparaison de $A^3$ et $A^4$

### Les valeurs côte à côte

| Coefficient | $A^3$ | $A^4$ | Évolution |
|---|---|---|---|
| (1, 1) | $\tfrac{1}{35} \approx 0{,}028571$ | $\tfrac{6851}{181440} \approx 0{,}037759$ | hausse |
| (1, 2) | $\tfrac{527}{5040} \approx 0{,}104563$ | $\tfrac{1283}{52920} \approx 0{,}024244$ | baisse |
| (1, 3) | $\tfrac{527}{7560} \approx 0{,}069709$ | $\tfrac{767}{25200} \approx 0{,}030437$ | baisse |
| (2, 1) | $\tfrac{527}{10080} \approx 0{,}052282$ | $\tfrac{1067}{75600} \approx 0{,}014114$ | baisse |
| (2, 2) | $\tfrac{1}{35} \approx 0{,}028571$ | $\tfrac{22661}{705600} \approx 0{,}032116$ | hausse |
| (2, 3) | $\tfrac{527}{12600} \approx 0{,}041825$ | $\tfrac{3499}{151200} \approx 0{,}023142$ | baisse |
| (3, 1) | $\tfrac{527}{15120} \approx 0{,}034854$ | $\tfrac{863}{70560} \approx 0{,}012231$ | baisse |
| (3, 2) | $\tfrac{527}{17640} \approx 0{,}029875$ | $\tfrac{4553}{211680} \approx 0{,}021509$ | baisse |
| (3, 3) | $\tfrac{1}{35} \approx 0{,}028571$ | $\tfrac{27931}{1587600} \approx 0{,}017593$ | baisse |

## 11. Ce que montrent les nombres

En lançant `scripts/matrix_power.py` avec un grand $n$, on voit les coefficients devenir très proches de $0$ : pour $n = 50$, ils sont tous de l'ordre de $10^{-15}$ (voir [results/A_power_50.txt](../results/A_power_50.txt)). C'est un indice, pas une démonstration : calculer $A^n$ pour quelques valeurs de $n$ ne peut pas montrer ce qui se passe pour tout $n$.

Ce qu'il faut démontrer, c'est que $A^k$ tend vers la matrice nulle, c'est-à-dire que chaque coefficient de $A^k$ tend vers $0$ lorsque $k \to +\infty$.

### Le plus grand coefficient de chaque puissance calculée

Le tableau ci-dessous donne le plus grand coefficient $m_k$ de chaque puissance calculée jusqu'ici : $k = 0, 1, 2, 3, 10, 50$ à partir du dossier [results/](../results/), et $k = 4$ à partir du calculateur en ligne (section 9). La dernière colonne montre de combien le plus grand coefficient diminue d'une puissance à la suivante.

| $k$ | Plus grand coefficient $m_k$ | Position | Décimal | Rapport $m_k / m_{k-1}$ |
|---|---|---|---|---|
| 0 | $1$ | (1, 1), (2, 2), (3, 3) | $1$ | – |
| 1 | $\tfrac{1}{2}$ | (1, 2) | $0{,}5$ | $0{,}5$ |
| 2 | $\tfrac{13}{72}$ | (1, 1) | $\approx 0{,}180556$ | $\approx 0{,}361$ |
| 3 | $\tfrac{527}{5040}$ | (1, 2) | $\approx 0{,}104563$ | $\approx 0{,}579$ |
| 4 | $\tfrac{6851}{181440}$ | (1, 1) | $\approx 0{,}037759$ | $\approx 0{,}361$ |
| 10 | – | (1, 2) | $\approx 6{,}497568 \times 10^{-4}$ | – |
| 50 | – | (1, 2) | $\approx 1{,}924893 \times 10^{-15}$ | – |

- Pour $k = 0$, $A^0$ est la matrice identité, donc le plus grand coefficient est $1$, sur les trois positions diagonales.
- Pour $k = 10$ et $k = 50$, les fractions exactes sont très longues, donc seules les valeurs décimales sont données.
- Le rapport nécessite la puissance précédente, et $A^9$ et $A^{49}$ n'ont pas été calculés, donc le rapport est laissé vide pour $k = 10$ et $k = 50$.

## 12. Sources

- Le produit $A \cdot A$ a aussi été calculé avec le calculateur en ligne [Matrix multiplication (matrix.reshish.com)](https://matrix.reshish.com/matrix-multiplication/), qui donne le même résultat. $A^4$, dans la section 9, provient du même calculateur.

## 13. Des indices à la démonstration

Jusqu'ici, nous avons réuni des indices et posé les bases. Le tableau de la section 11 montre que le plus grand coefficient diminue pour les puissances calculées, mais vérifier les puissances une par une ne pourra jamais les couvrir toutes : il y a une infinité de valeurs de $k$. À partir d'ici, le raisonnement doit être théorique.

La démonstration que $A^k$ tend vers la matrice nulle continue dans [proof.md](proof.md).
