# Puissances évanescentes d'une matrice : guide du projet (français)

Ce guide explique tout le projet en français, dans l'ordre où il doit être lu.

**Ordre de lecture :**

1. [Définitions](#1-définitions) et [le problème](#2-le-problème)
2. [Le script](#4-un-script-pour-calculer-an) ([explication fonction par fonction](scripts.md)) et ses [résultats](../results/)
3. [Observations numériques](#5-observations-numériques)
4. [Analyse numérique](numerical_analysis.md) : les premières puissances calculées à la main
5. [Démonstration](proof.md) : $A^k$ tend vers la matrice nulle
6. [Résultat](#8-résultat)

Autres langues : [English](../docs_english/) · [Español](../docs_spanish/)

## 1. Définitions

Une **matrice** est un tableau rectangulaire de nombres disposés en lignes et en colonnes. Une matrice à $m$ lignes et $n$ colonnes est une matrice $m \times n$. Elle est **carrée** lorsque $m = n$.

La **matrice identité** $I_n$ est la matrice $n \times n$ qui a des $1$ sur la diagonale principale et des $0$ partout ailleurs :

```math
I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}
```

Pour toute matrice $A$ de taille $n \times n$, on a $A I_n = I_n A = A$.

**Puissances d'une matrice carrée.** Soit $A$ une matrice $n \times n$.

```math
A^0 = I_n, \qquad A^k = \underbrace{A \cdot A \cdots A}_{k \text{ fois}} = A \cdot A^{k-1} \quad \text{pour } k \geq 1
```

Les puissances négatives $A^{-k} = (A^{-1})^k$ n'existent que si $A$ est inversible.

Les définitions complètes (en anglais) se trouvent dans [definitions/matrices.md](../definitions/matrices.md).

## 2. Le problème

Soit $A$ la matrice $3 \times 3$ suivante :

```math
A = \begin{pmatrix}
0 & \frac{1}{2} & \frac{1}{3} \\
\frac{1}{4} & 0 & \frac{1}{5} \\
\frac{1}{6} & \frac{1}{7} & 0
\end{pmatrix}
```

**Objectif :** décrire le comportement de $A^k$ lorsque $k \to +\infty$.

## 3. Première étape de l'analyse : $A^k$ est bien défini

$A$ est carrée et $k$ est un entier positif, donc $A^k$ est simplement le produit de $k$ copies de $A$. L'inversibilité n'est pas nécessaire : c'est vrai pour toute matrice carrée et tout entier positif $k$.

## 4. Un script pour calculer $A^n$

Le script [scripts/matrix_power.py](../scripts/matrix_power.py) calcule $A^n$ pour tout entier $n \geq 0$ :

```
python scripts/matrix_power.py
```

- Il demande $n$ une fois lancé. Si la réponse n'est pas un entier positif ou nul, il la redemande.
- Il enregistre chaque résultat dans `results/A_power_<n>.txt`, dans le dossier [results/](../results/) du projet.
- Il suit la définition : il part de $I_3$ et multiplie par $A$ au total $n$ fois.
- Il stocke $A$ sous forme de fractions exactes, donc aucune erreur d'arrondi ne s'accumule. Les résultats sont affichés en décimal.
- $n = 0$ renvoie la matrice identité. Un $n$ négatif est refusé.

Vérification : le coefficient en haut à gauche de $A^2$ vaut $\frac{1}{2} \cdot \frac{1}{4} + \frac{1}{3} \cdot \frac{1}{6} = \frac{1}{8} + \frac{1}{18} \approx 0{,}1806$, ce qui correspond à la sortie du script.

Une explication détaillée de chaque script, fonction par fonction, se trouve dans [scripts.md](scripts.md).

## 5. Observations numériques

Sortie de `scripts/matrix_power.py` pour quelques valeurs de $n$. Les mêmes résultats sont enregistrés dans le dossier [results/](../results/).

**$n = 0$ : la matrice identité $I_3$**

```
A^0 =
  1.000000e+00    0.000000e+00    0.000000e+00
  0.000000e+00    1.000000e+00    0.000000e+00
  0.000000e+00    0.000000e+00    1.000000e+00
```

**$n = 1$ : la matrice $A$ elle-même**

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

## 6. Analyse numérique

L'[analyse numérique](numerical_analysis.md) calcule à la main les premières puissances de $A$, avec des fractions exactes :

- $A^2$ et $A^3$ coefficient par coefficient, chacune comparée à la puissance précédente ;
- $A^4$ obtenu avec un calculateur en ligne, comparé à $A^3$ ;
- le plus grand coefficient de chaque puissance calculée.

Elle se termine en expliquant pourquoi les nombres sont des indices mais pas une démonstration, et renvoie à la démonstration.

## 7. Démonstration

La [démonstration](proof.md) montre que le plus grand coefficient $m_k$ de $A^k$ vérifie

```math
m_k \leq \frac{9}{14} \, m_{k-1}
```

à chaque étape, en utilisant seulement le fait que les coefficients de $A^{k-1}$ sont positifs ou nuls et que son plus grand coefficient est $m_{k-1}$. Le facteur $\tfrac{9}{14}$ est la plus grande somme d'une colonne de $A$.

## 8. Résultat

```math
0 \leq (A^k)_{ij} \leq \frac12 \left(\frac{9}{14}\right)^{k-1} \xrightarrow[k \to +\infty]{} 0
```

donc $A^k$ tend vers la matrice nulle lorsque $k \to +\infty$.
