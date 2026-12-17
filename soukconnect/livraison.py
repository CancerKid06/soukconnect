"""Politiques de livraison (pattern Strategy)."""

from __future__ import annotations

import unicodedata
from decimal import Decimal
from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from soukconnect.commande import Commande

SEUIL_LIVRAISON_GRATUITE = Decimal("500")
FRAIS_LIVRAISON = Decimal("35")
FRAIS_ENTREPOT_PARTENAIRE = Decimal("25")
VILLES_ENTREPOTS_PARTENAIRES = frozenset({"casablanca", "rabat"})


def _normaliser_ville(ville: str | None) -> str:
    if not ville:
        return ""
    decompose = unicodedata.normalize("NFD", ville)
    sans_accents = "".join(c for c in decompose if unicodedata.category(c) != "Mn")
    return " ".join(sans_accents.strip().lower().split())


class PolitiqueLivraison(Protocol):
    """Contrat commun à toutes les stratégies de calcul des frais de livraison."""

    def frais(self, commande: Commande) -> Decimal:
        """Calcule les frais de livraison pour une commande."""
        ...


class LivraisonStandard:
    """Règle standard : gratuit au-delà du seuil, 0 DH si poids nul, sinon 35 DH."""

    def __init__(
        self,
        seuil_gratuit: Decimal = SEUIL_LIVRAISON_GRATUITE,
        frais_base: Decimal = FRAIS_LIVRAISON,
    ) -> None:
        self._seuil_gratuit = seuil_gratuit
        self._frais_base = frais_base

    def _frais_sans_ville(self, commande: Commande) -> Decimal:
        if commande.poids_kg() == 0:
            return Decimal("0")
        if commande.sous_total() > self._seuil_gratuit:
            return Decimal("0")
        return self._frais_base

    def frais(self, commande: Commande) -> Decimal:
        return self._frais_sans_ville(commande)


class LivraisonParVille(LivraisonStandard):
    """25 DH à Casablanca et Rabat (hors livraison gratuite et produits numériques)."""

    def __init__(
        self,
        villes_partenaires: frozenset[str] = VILLES_ENTREPOTS_PARTENAIRES,
        frais_partenaire: Decimal = FRAIS_ENTREPOT_PARTENAIRE,
        seuil_gratuit: Decimal = SEUIL_LIVRAISON_GRATUITE,
        frais_base: Decimal = FRAIS_LIVRAISON,
    ) -> None:
        super().__init__(seuil_gratuit=seuil_gratuit, frais_base=frais_base)
        self._villes_partenaires = frozenset(_normaliser_ville(v) for v in villes_partenaires)
        self._frais_partenaire = frais_partenaire

    def frais(self, commande: Commande) -> Decimal:
        if commande.poids_kg() == 0:
            return Decimal("0")
        if commande.sous_total() > self._seuil_gratuit:
            return Decimal("0")
        ville_client = _normaliser_ville(getattr(commande.client, "ville", ""))
        if ville_client in self._villes_partenaires:
            return self._frais_partenaire
        return self._frais_base
