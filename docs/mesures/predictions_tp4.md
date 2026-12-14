# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | | | O(…) |
| Préparer les commandes dans l'ordre d'arrivée | | | O(…) |
| Retrouver un produit par sa référence (SKU) | | | O(…) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | | O(…) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra … unités pour 100 000.

            n | linéaire (ms) |    index (ms) |   pop(0) (ms) |  popleft (ms)
         1000 |       0.11993 |       0.00030 |       0.20560 |       0.08390
        10000 |       1.04860 |       0.00019 |      11.04150 |       0.70120
       100000 |      11.33215 |       0.00018 |    1450.64530 |       9.00340