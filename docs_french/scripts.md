# Scripts

Cette page explique chaque script du dossier [scripts/](../scripts/), fonction par fonction.

## `matrix_power.py`

Calcule $A^n$ pour la matrice $A$ du problème et un entier $n \geq 0$ choisi par l'utilisateur.

```
python scripts/matrix_power.py
```

Une fois lancé, le script demande $n$, affiche $A^n$ et l'enregistre dans `results/A_power_<n>.txt`.

Il n'utilise que la bibliothèque standard de Python : `Fraction`, depuis le module `fractions`, et `Path`, depuis le module `pathlib` (pour manipuler les dossiers et les fichiers).

### Les dossiers `PROJECT_DIR` et `RESULTS_DIR`

```python
PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "results"
```

- `Path(__file__)` est le chemin du script lui-même, `scripts/matrix_power.py`. `.resolve()` le transforme en chemin complet.
- Le premier `.parent` est le dossier `scripts/`, et le second `.parent` est le dossier du projet.
- `RESULTS_DIR` est le dossier `results/` à l'intérieur du dossier du projet.

Comme ces chemins sont calculés à partir de l'emplacement du script, les résultats vont toujours dans le même dossier `results/`, quel que soit le dossier depuis lequel on lance le script.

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

### `format_matrix(M)`

```python
def format_matrix(M):
    return "\n".join("  ".join(f"{float(x):>14.6e}" for x in row) for row in M)
```

Renvoie la matrice sous forme de texte, une ligne par ligne de texte : les coefficients d'une ligne sont séparés par des espaces, et les lignes sont séparées par des retours à la ligne (`\n`). Chaque `Fraction` exacte est convertie en décimal (`float`) uniquement pour l'affichage, en notation scientifique avec 6 chiffres après la virgule (par exemple `1.805556e-01` signifie $0{,}1805556$). Le format `>14` aligne chaque nombre à droite dans une colonne de 14 caractères pour que les colonnes soient alignées.

La notation scientifique est utilisée parce que les coefficients peuvent devenir très petits ou très grands, et des décimaux ordinaires les afficheraient mal.

Remarque : Python affiche les décimaux avec un point, pas une virgule.

### `save_result(n, text)`

```python
def save_result(n, text):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / f"A_power_{n}.txt"
    path.write_text(text + "\n", encoding="utf-8")
    return path
```

Enregistre un résultat dans un fichier texte et renvoie le chemin du fichier :

1. `RESULTS_DIR.mkdir(exist_ok=True)` crée le dossier `results/` s'il n'existe pas encore. `exist_ok=True` évite une erreur s'il existe déjà.
2. Le nom du fichier contient $n$, par exemple `A_power_10.txt` pour $n = 10$.
3. `write_text` écrit le texte dans le fichier. Si le fichier existe déjà (le même $n$ a déjà été calculé), il est remplacé par le nouveau résultat, qui est identique.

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

Demande à l'utilisateur de saisir $n$ et le renvoie sous forme d'entier :

1. `input(...)` affiche la question et attend que l'utilisateur tape une réponse et appuie sur Entrée. `.strip()` enlève les espaces superflus autour.
2. `int(answer)` convertit le texte en entier. Si cela échoue (par exemple si l'utilisateur a tapé `abc` ou `2.5`), elle affiche un message et `continue` revient au début de la boucle pour redemander.
3. Si l'entier est négatif, elle affiche un message et redemande, car les puissances négatives ne sont pas traitées.
4. Sinon, elle renvoie `n`.

Grâce à la boucle `while True`, la fonction redemande tant qu'elle n'obtient pas une réponse valide.

### `main()`

```python
def main():
    n = ask_n()
    text = f"A^{n} =\n" + format_matrix(power(A, n))
    print(text)
    path = save_result(n, text)
    print(f"Saved to {path.relative_to(PROJECT_DIR).as_posix()}")
```

Le point d'entrée lorsque le script est lancé :

1. Elle demande $n$ avec `ask_n()`.
2. Elle calcule `power(A, n)`, le transforme en texte avec `format_matrix` et l'affiche.
3. Elle enregistre ce même texte avec `save_result` et affiche l'emplacement du fichier.

Les dernières lignes `if __name__ == "__main__": main()` font que `main()` ne s'exécute que lorsque le fichier est lancé directement, et pas lorsqu'un autre script importe ses fonctions.

### Exemple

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

Les messages du script sont en anglais.
