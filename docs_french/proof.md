# Démonstration : $A^k$ tend vers la matrice nulle

Cette page démontre que les puissances de

```math
A = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

tendent vers la matrice nulle lorsque $k \to +\infty$. Elle fait suite à l'[analyse numérique](numerical_analysis.md), qui a calculé les premières puissances de $A$ et a montré, comme indice, que leur plus grand coefficient diminue. Vérifier les puissances une par une ne peut pas couvrir tous les $k$, donc le raisonnement ici est théorique.

## 1. L'idée : majorer le plus grand coefficient

Soit $m_k$ le plus grand coefficient de $A^k$. Chaque coefficient de $A^k$ est compris entre $0$ et $m_k$, donc si $m_k$ tend vers $0$, tous les coefficients sont entraînés vers $0$ avec lui : un seul nombre à contrôler au lieu de neuf. Se concentrer sur le plus grand coefficient est donc une stratégie que nous choisissons. Ce n'est pas encore un fait établi, et cela reste à démontrer pour $A$.

Le plan est de trouver un nombre $x$ avec $0 \leq x < 1$ tel que, à chaque multiplication $A^k = A^{k-1} \cdot A$, le nouveau plus grand coefficient soit au plus $x$ fois le précédent :

```math
m_k \leq x \, m_{k-1} \quad \text{pour tout } k \geq 2
```

Si un tel $x$ existe, appliquer cette majoration encore et encore donne

```math
m_k \leq x \, m_{k-1} \leq x^2 \, m_{k-2} \leq \cdots \leq x^{k-1} \, m_1
```

### Pourquoi la puissance de $x$ est $k - 1$

La majoration $m_k \leq x \, m_{k-1}$ est vraie à chaque étape, donc on peut l'appliquer de nouveau à $m_{k-1}$, puis à $m_{k-2}$, et ainsi de suite. Chaque fois qu'on l'applique, un facteur $x$ de plus apparaît.

Par exemple, avec $k = 4$, la majoration donne une inégalité pour chaque étape :

```math
m_4 \leq x \, m_3, \qquad m_3 \leq x \, m_2, \qquad m_2 \leq x \, m_1
```

En substituant chacune dans la précédente :

```math
m_4 \leq x \, m_3 \leq x \, (x \, m_2) = x^2 \, m_2 \leq x^2 \, (x \, m_1) = x^3 \, m_1
```

1. $m_4 \leq x \, m_3$ : un facteur $x$.
2. $m_3$ est remplacé par la valeur plus grande $x \, m_2$ : deux facteurs, $x^2$.
3. $m_2$ est remplacé par la valeur plus grande $x \, m_1$ : trois facteurs, $x^3$.

Pour descendre de $m_k$ à $m_1$, il faut $k - 1$ étapes ($k \to k-1 \to \cdots \to 1$), et chaque étape ajoute un facteur $x$. Cela donne $x^{k-1}$. La chaîne s'arrête à $m_1$ parce que c'est un nombre connu : $m_1 = \tfrac12$, le plus grand coefficient de $A$. Donc $m_k \leq \tfrac12 \, x^{k-1}$.

Remplacer $m_3$ par la valeur plus grande $x \, m_2$ dans $x \, m_3$ ne garde l'inégalité vraie que parce que $x \geq 0$ : multiplier les deux membres d'une inégalité par un nombre négatif l'inverserait. C'est pourquoi on exige $0 \leq x < 1$. La condition $x < 1$ est ce qui fait tendre $x^{k-1}$ vers $0$ quand $k$ grandit : par exemple, $0{,}6^{10} \approx 0{,}006$ et $0{,}6^{50} \approx 8 \times 10^{-12}$.

### Conclusion du plan

Comme $0 \leq x < 1$, $x^{k-1} \to 0$, donc $m_k \to 0$. Chaque coefficient de $A^k$ est compris entre $0$ et $m_k$, donc chaque coefficient tend vers $0$.

Deux points comptent dans la façon de l'énoncer :

- **La majoration porte sur le plus grand coefficient, pas sur chaque coefficient.** Un coefficient peut augmenter d'une puissance à la suivante : $(1, 2)$ a augmenté de $A^2$ à $A^3$, et $(1, 1)$ et $(2, 2)$ ont augmenté de $A^3$ à $A^4$. Ce n'est pas grave : un coefficient qui augmente reste au plus égal au nouveau plus grand coefficient $m_k$, lui-même au plus $x \, m_{k-1}$. Ce qui ne doit pas augmenter, c'est le plus grand coefficient.
- **$x$ doit être le même à chaque étape.** Si le facteur dépendait de $k$ et se rapprochait de plus en plus de $1$, les coefficients pourraient diminuer de moins en moins et s'arrêter avant $0$.

## 2. La méthode : une puissance quelconque

Pour démontrer la majoration pour tout $k$, on prend une puissance quelconque $A^{k-1}$ et on n'utilise que deux faits la concernant :

1. tous ses coefficients sont positifs ou nuls ;
2. son plus grand coefficient est $m_{k-1}$.

À partir de ces deux faits seulement, il faut montrer que le plus grand coefficient de la puissance suivante, $A^k = A^{k-1} \cdot A$, vérifie

```math
m_k \leq x \, m_{k-1}
```

pour un nombre fixe $x$ avec $0 \leq x < 1$, le même pour tout $k$.

Comme $k$ est quelconque, ce seul raisonnement couvre toutes les étapes à la fois. Il transforme « vrai pour les quatre premières puissances » en « vrai pour tout $k$ ».

## 3. Étape 1 : les coefficients de $A^k$ en fonction de $A^{k-1}$

Notons $c_{ij}$ les coefficients de la puissance quelconque $A^{k-1}$, et soit $A$ la matrice de départ :

```math
A^{k-1} = \begin{pmatrix} c_{11} & c_{12} & c_{13} \\ c_{21} & c_{22} & c_{23} \\ c_{31} & c_{32} & c_{33} \end{pmatrix},
\qquad
A = \begin{pmatrix} 0 & \tfrac12 & \tfrac13 \\ \tfrac14 & 0 & \tfrac15 \\ \tfrac16 & \tfrac17 & 0 \end{pmatrix}
```

Les seuls faits utilisés sur $A^{k-1}$ sont les deux de la section 2. Comme $m_{k-1}$ est le plus grand coefficient, chaque coefficient est au plus $m_{k-1}$, où que se trouve le plus grand coefficient :

```math
0 \leq c_{ij} \leq m_{k-1} \quad \text{pour tous } i, j
```

Inutile de savoir quel coefficient est le plus grand : on utilise seulement le fait qu'aucun coefficient ne dépasse $m_{k-1}$.

En multipliant $A^{k-1}$ par $A$ (ligne $i$ de $A^{k-1}$ multipliée par la colonne $j$ de $A$), on obtient la puissance suivante :

```math
A^k = A^{k-1} \cdot A =
\begin{pmatrix}
\dfrac{c_{12}}{4} + \dfrac{c_{13}}{6} & \dfrac{c_{11}}{2} + \dfrac{c_{13}}{7} & \dfrac{c_{11}}{3} + \dfrac{c_{12}}{5} \\[2mm]
\dfrac{c_{22}}{4} + \dfrac{c_{23}}{6} & \dfrac{c_{21}}{2} + \dfrac{c_{23}}{7} & \dfrac{c_{21}}{3} + \dfrac{c_{22}}{5} \\[2mm]
\dfrac{c_{32}}{4} + \dfrac{c_{33}}{6} & \dfrac{c_{31}}{2} + \dfrac{c_{33}}{7} & \dfrac{c_{31}}{3} + \dfrac{c_{32}}{5}
\end{pmatrix}
```

Chaque coefficient a deux termes au lieu de trois, car les coefficients diagonaux de $A$ valent $0$. Par exemple, le coefficient $(1, 1)$ vaut $c_{11} \cdot 0 + c_{12} \cdot \tfrac14 + c_{13} \cdot \tfrac16$.

La même étape, faite à la main :

![Étape 1 faite dans le cahier](../proof/images/proof_step1_notebook.png)

## 4. Étape 2 : majorer chaque coefficient de $A^k$

Chaque $c_{ij}$ est au plus $m_{k-1}$, et chaque $c_{ij}$ est divisé par un nombre positif, donc chaque terme peut être remplacé par le même terme avec $m_{k-1}$ à la place de $c_{ij}$ sans fausser l'inégalité. Dans chaque colonne de $A^k$, les dénominateurs sont les mêmes sur les trois lignes, ce qui donne une majoration par colonne :

```math
\begin{aligned}
\text{colonne 1 :} \quad & \frac{c_{i2}}{4} + \frac{c_{i3}}{6} \leq \frac{m_{k-1}}{4} + \frac{m_{k-1}}{6} = \frac{5}{12} \, m_{k-1} \\[2mm]
\text{colonne 2 :} \quad & \frac{c_{i1}}{2} + \frac{c_{i3}}{7} \leq \frac{m_{k-1}}{2} + \frac{m_{k-1}}{7} = \frac{9}{14} \, m_{k-1} \\[2mm]
\text{colonne 3 :} \quad & \frac{c_{i1}}{3} + \frac{c_{i2}}{5} \leq \frac{m_{k-1}}{3} + \frac{m_{k-1}}{5} = \frac{8}{15} \, m_{k-1}
\end{aligned}
```

pour chaque ligne $i = 1, 2, 3$. Les trois facteurs sont les sommes des colonnes de $A$ :

```math
\frac{5}{12} \approx 0{,}417, \qquad \frac{9}{14} \approx 0{,}643, \qquad \frac{8}{15} \approx 0{,}533
```

Le plus grand des trois est $\tfrac{9}{14}$, donc chaque coefficient de $A^k$, dans n'importe quelle colonne, est au plus $\tfrac{9}{14} \, m_{k-1}$.

La même étape, faite à la main pour la ligne 1 (le même raisonnement s'applique aux deux autres lignes) :

![Étape 2 faite dans le cahier](../proof/images/proof_step2_notebook.png)

## 5. Étape 3 : conclusion de la majoration

$m_k$ est le plus grand coefficient de $A^k$, c'est donc l'un de ces neuf coefficients. D'après l'étape 2, il vérifie la même majoration :

```math
m_k \leq \frac{9}{14} \, m_{k-1}
```

Cela a été montré pour un $k$ quelconque, en utilisant seulement les deux faits sur $A^{k-1}$ (ses coefficients sont positifs ou nuls, et son plus grand coefficient est $m_{k-1}$). La majoration est donc vraie pour tout $k \geq 2$, avec le même facteur $\tfrac{9}{14}$ à chaque étape.

C'est exactement la majoration demandée dans la section 1, avec $x = \tfrac{9}{14}$, qui vérifie $0 \leq x < 1$.

## 6. Étape 4 : $A^k$ tend vers la matrice nulle

En appliquant la majoration de l'étape 3 encore et encore, comme expliqué dans la section 1 (« Pourquoi la puissance de $x$ est $k - 1$ »), et en utilisant $m_1 = \tfrac12$ :

```math
m_k \leq \left(\frac{9}{14}\right)^{k-1} m_1 = \frac12 \left(\frac{9}{14}\right)^{k-1} \quad \text{pour tout } k \geq 1
```

**$\left(\tfrac{9}{14}\right)^{k-1}$ tend vers $0$.** Comme $0 \leq \tfrac{9}{14} < 1$, les puissances de $\tfrac{9}{14}$ tendent vers $0$ lorsque $k \to +\infty$.

**Chaque coefficient tend vers $0$.** Chaque coefficient de $A^k$ est compris entre $0$ et $m_k$, donc

```math
0 \leq (A^k)_{ij} \leq m_k \leq \frac12 \left(\frac{9}{14}\right)^{k-1} \xrightarrow[k \to +\infty]{} 0
```

Le membre de gauche vaut $0$ et celui de droite tend vers $0$, donc chaque coefficient $(A^k)_{ij}$, coincé entre les deux, tend aussi vers $0$.

**Conclusion.** Les neuf coefficients de $A^k$ tendent vers $0$, donc

```math
\lim_{k \to +\infty} A^k = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}
```

$A^k$ tend vers la matrice nulle lorsque $k \to +\infty$. Cela montre aussi à quelle vitesse : le plus grand coefficient de $A^k$ est au plus $\tfrac12 \left(\tfrac{9}{14}\right)^{k-1}$, ce qui est cohérent avec les nombres calculés dans l'[analyse numérique](numerical_analysis.md) (par exemple, $\tfrac12 \left(\tfrac{9}{14}\right)^{49} \approx 2{,}0 \times 10^{-10}$, et le plus grand coefficient réel de $A^{50}$ vaut environ $1{,}9 \times 10^{-15}$).
