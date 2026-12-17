"""Gestion de la liste de favoris d'un client."""

from __future__ import annotations

from soukconnect.produit import Produit

TAILLE_MAXIMALE = 50


class ListeFavorisPleine(Exception):
    """Levée lorsqu'on tente d'ajouter un produit au-delà de la capacité maximale."""


class ListeFavoris:
    """Collection ordonnée sans doublons de produits favoris (50 maximum)."""

    def __init__(self, taille_maximale: int = TAILLE_MAXIMALE) -> None:
        self._taille_maximale = taille_maximale
        self._favoris: dict[Produit, None] = {}

    def ajouter(self, produit: Produit) -> bool:
        """Ajoute le produit s'il n'est pas déjà présent ; renvoie False sinon."""
        if produit in self._favoris:
            return False
        if len(self._favoris) >= self._taille_maximale:
            raise ListeFavorisPleine(
                f"La liste de favoris est pleine ({self._taille_maximale} produits maximum)."
            )
        self._favoris[produit] = None
        return True

    def retirer(self, produit: Produit) -> bool:
        """Retire le produit s'il est présent ; renvoie True si retiré, False sinon."""
        if produit not in self._favoris:
            return False
        del self._favoris[produit]
        return True

    def produits(self) -> list[Produit]:
        """Renvoie les produits favoris dans leur ordre d'ajout."""
        return list(self._favoris.keys())

    def __contains__(self, produit: object) -> bool:
        return produit in self._favoris

    def __len__(self) -> int:
        return len(self._favoris)
