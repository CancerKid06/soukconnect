# Rapport de mesures · TP5

Binôme : ……………… · Date : ……………… · Machine : processeur ………, mémoire ……… Go, Python 3.…

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(…) | … unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(…) | … unités |
| Liste triée + bisect | O(…) | … unités |
| Construction de l'arbre avec des prix déjà triés | O(…) | doubler n multiplie le temps par … |

## 2. Mesures

Collez ici le tableau affiché par `python -m mesures.bench_tp5` (médiane de 5 séries).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | | | | |
| 10 000 | | | | |
| 100 000 | | | | |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

1. Prédiction et mesure concordent-elles pour chaque structure ? Citez les rapports de temps mesurés.
2. Quels écarts constatez-vous (constantes, cache, ramasse-miettes, coût des `Decimal`) et comment les expliquez-vous ?
3. Quelle structure recommandez-vous pour l'écran « produits entre 100 et 300 DH » de SoukConnect, et à quelle condition (équilibrage de l'arbre) ?

(.venv) PS C:\dev\soukconnect> python -m mesures.bench_tp5
        n |    h |   linéaire |     arbre |    bisect   (ms/requête)
     1000 |   23 |     0.1893 |    0.0057 |    0.0014
    10000 |   30 |     1.7844 |    0.0071 |    0.0020
   100000 |   39 |    19.3910 |    0.0062 |    0.0027

Arbre dégénéré (prix insérés dans l'ordre croissant) :
  n =  1000 : hauteur  1000, construction en    134.9 ms
  n =  2000 : hauteur  2000, construction en    585.1 ms
  n =  4000 : hauteur  4000, construction en   2313.2 ms
Courbe enregistrée : docs\mesures\courbe_tp5.png