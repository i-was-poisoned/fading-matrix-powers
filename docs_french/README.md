# Puissances évanescentes d'une matrice : ce que nous avons fait jusqu'ici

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
- Il suit la définition : il part de $I_3$ et multiplie par $A$ au total $n$ fois.
- Il stocke $A$ sous forme de fractions exactes, donc aucune erreur d'arrondi ne s'accumule. Les résultats sont affichés en décimal.
- $n = 0$ renvoie la matrice identité. Un $n$ négatif est refusé.

Vérification : le coefficient en haut à gauche de $A^2$ vaut $\frac{1}{2} \cdot \frac{1}{4} + \frac{1}{3} \cdot \frac{1}{6} = \frac{1}{8} + \frac{1}{18} \approx 0{,}1806$, ce qui correspond à la sortie du script.

Une explication détaillée de chaque script, fonction par fonction, se trouve dans [scripts.md](scripts.md).
