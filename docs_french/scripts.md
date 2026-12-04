# Scripts

Cette page explique chaque script du dossier [scripts/](../scripts/), fonction par fonction.

## `matrix_power.py`

Calcule $A^n$ pour la matrice $A$ du problème et un entier $n \geq 0$ choisi par l'utilisateur.

```
python scripts/matrix_power.py <n>
```

Il n'utilise que la bibliothèque standard de Python. En plus de `sys` (qui sert à lire l'argument de la ligne de commande), il importe seulement `Fraction` depuis le module `fractions`.

### La matrice `A`

```python
A = [
    [Fraction(0), Fraction(1, 2), Fraction(1, 3)],
    [Fraction(1, 4), Fraction(0), Fraction(1, 5)],
    [Fraction(1, 6), Fraction(1, 7), Fraction(0)],
]
```

La matrice est stockée comme une liste de lignes, chaque ligne étant une liste de nombres : `A[i][j]` est donc le coefficient de la ligne `i` et de la colonne `j` (en comptant à partir de 0).

Chaque coefficient est une `Fraction`, c'est-à-dire un nombre rationnel exact. Avec des nombres décimaux ordinaires (`float`), $\frac{1}{3}$ serait stocké comme $0{,}333\ldots$ arrondi à environ 16 chiffres, et ces petites erreurs s'accumuleraient au fil des multiplications. Avec `Fraction`, chaque coefficient calculé de $A^n$ est exact.

### `identity(size)`

```python
def identity(size):
    return [[Fraction(1 if i == j else 0) for j in range(size)] for i in range(size)]
```

Renvoie la matrice identité $I_{\text{size}}$. Pour chaque position `(i, j)`, elle met `1` si `i == j` (la diagonale principale) et `0` sinon. `identity(3)` donne $I_3$.

### `multiply(X, Y)`

```python
def multiply(X, Y):
    rows, inner, cols = len(X), len(Y), len(Y[0])
    return [
        [sum(X[i][t] * Y[t][j] for t in range(inner)) for j in range(cols)]
        for i in range(rows)
    ]
```

Renvoie le produit matriciel $XY$. Elle applique directement la définition du produit de matrices :

```math
(XY)_{ij} = \sum_{t} X_{it} \, Y_{tj}
```

- `rows` est le nombre de lignes de `X`, `cols` le nombre de colonnes de `Y`, et `inner` la dimension commune (colonnes de `X` = lignes de `Y`).
- Pour chaque coefficient `(i, j)` du résultat, elle multiplie terme à terme la ligne `i` de `X` par la colonne `j` de `Y` et additionne les produits.

Pour deux matrices $3 \times 3$, chacun des 9 coefficients est une somme de 3 produits.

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

Renvoie $M^n$ en suivant la définition récursive $M^0 = I$ et $M^k = M \cdot M^{k-1}$ :

1. Si `n` est négatif, elle s'arrête avec une erreur, car les puissances négatives ne sont pas traitées.
2. Elle part de `result` $= I = M^0$.
3. Elle répète `n` fois : `result = M * result`. Après la première étape, `result` vaut $M^1$, après la deuxième $M^2$, et ainsi de suite jusqu'à $M^n$.

Si `n = 0`, la boucle ne s'exécute pas et la matrice identité est renvoyée, comme l'exige la définition.

### `print_matrix(M)`

```python
def print_matrix(M):
    for row in M:
        print("  ".join(f"{float(x):>14.6e}" for x in row))
```

Affiche la matrice, une ligne par ligne de texte. Chaque `Fraction` exacte est convertie en décimal (`float`) uniquement pour l'affichage, en notation scientifique avec 6 chiffres après la virgule (par exemple `1.805556e-01` signifie $0{,}1805556$). Le format `>14` aligne chaque nombre à droite dans une colonne de 14 caractères pour que les colonnes soient alignées.

La notation scientifique est utilisée parce que les coefficients peuvent devenir très petits ou très grands, et des décimaux ordinaires les afficheraient mal.

Remarque : Python affiche les décimaux avec un point, pas une virgule.

### `main()`

```python
def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    try:
        n = int(sys.argv[1])
        if n < 0:
            raise ValueError
    except ValueError:
        print("n must be a non-negative integer, for example: python matrix_power.py 5")
        sys.exit(1)

    print(f"A^{n} =")
    print_matrix(power(A, n))
```

Le point d'entrée lorsque le script est lancé depuis la ligne de commande :

1. Elle vérifie qu'un seul argument a été donné. Sinon, elle affiche le mode d'emploi (la docstring en haut du fichier) et s'arrête.
2. Elle convertit l'argument en entier `n`. Si l'argument n'est pas un entier ou s'il est négatif, elle affiche un message d'erreur et s'arrête.
3. Elle calcule `power(A, n)` et affiche le résultat avec `print_matrix`.

Les dernières lignes `if __name__ == "__main__": main()` font que `main()` ne s'exécute que lorsque le fichier est lancé directement, et pas lorsqu'un autre script importe ses fonctions.

### Exemple

```
$ python scripts/matrix_power.py 2
A^2 =
  1.805556e-01    4.761905e-02    1.000000e-01
  3.333333e-02    1.535714e-01    8.333333e-02
  3.571429e-02    8.333333e-02    8.412698e-02
```
