# Sprint TP7 — SoukConnect

- **Mode** : Travail en solo (Ali Aitoufkir)
- **Objectif du sprint** : Livrer les fonctionnalités Favoris et Frais de livraison par ville via pull requests, CI verte et Quality Gate SonarQube.

## Backlog du sprint

| Story | Titre | Points | Branche | Développeur | Relecteur |
|---|---|---|---|---|---|
| US-34 | Liste de favoris | 1 | `feature/us-34-favoris` | @CancerKid06 | Auto-revue + IA (3e relecteur) |
| US-36 | Frais de livraison par ville | 3 | `feature/us-36-livraison` | @CancerKid06 | Auto-revue + IA (3e relecteur) |

## Daily / Blocages
- Travail effectué en solo : revue humaine croisée remplacée par une auto-revue structurée et une revue IA sur les diffs.

## Rétrospective

| Commencer | Arrêter | Continuer |
|---|---|---|
| Écrire systématiquement les tests d'acceptation avant l'implémentation | Pousser des fichiers non formatés | Utiliser Ruff, pytest et SonarQube avant chaque merge |

## Indicateur DORA
- **Fréquence de fusion sur `main` pendant la séance** : 3 PRs (`chore/sprint`, `feature/us-34-favoris`, `feature/us-36-livraison`)