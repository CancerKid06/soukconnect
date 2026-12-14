"""L'arbre des catégories du catalogue (pattern Composite)."""

from __future__ import annotations

from collections import deque
from decimal import Decimal

from soukconnect.produit import Produit

SEPARATEUR = " › "


class Categorie:
    """Un nœud de l'arbre : des sous-catégories (enfants) et des produits."""

    def __init__(self, nom: str):
        if not nom.strip():
            raise ValueError("Le nom de la catégorie est obligatoire")
        self.nom = nom.strip()
        self._parent: Categorie | None = None
        self._enfants: list[Categorie] = []
        self._produits: list[Produit] = []

    # --- Construction ------------------------------------------------------------------
    def ajouter_sous_categorie(self, nom: str) -> Categorie:
        if any(enfant.nom == nom for enfant in self._enfants):
            raise ValueError(f"« {nom} » existe déjà sous « {self.nom} »")
        enfant = Categorie(nom)
        enfant._parent = self
        self._enfants.append(enfant)
        return enfant

    def ajouter_produit(self, produit: Produit) -> None:
        self._produits.append(produit)

    @property
    def parent(self) -> Categorie | None:
        return self._parent

    @property
    def enfants(self) -> tuple[Categorie, ...]:
        return tuple(self._enfants)

    @property
    def produits(self) -> tuple[Produit, ...]:
        return tuple(self._produits)

    # --- Remonter vers la racine -------------------------------------------------------
    def profondeur(self) -> int:
        niveau, noeud = 0, self
        while noeud._parent is not None:
            niveau, noeud = niveau + 1, noeud._parent
        return niveau

    def chemin(self) -> str:
        """Fil d'Ariane : « Terroir › Argan › Huiles »."""
        noms, noeud = [], self
        while noeud is not None:
            noms.append(noeud.nom)
            noeud = noeud._parent
        return SEPARATEUR.join(reversed(noms))

    # --- Parcours récursifs : chaque nœud est visité une fois, O(n) -------------------
    def nombre_produits(self) -> int:
        """Produits de la catégorie ET de toutes ses sous-catégories."""
        return len(self._produits) + sum(enfant.nombre_produits() for enfant in self._enfants)

    def valeur_stock(self) -> Decimal:
        """Valeur du stock de la catégorie ET de ses sous-catégories (récursif)."""
        total_local = sum(
            (produit.prix * getattr(produit, "stock", 0) for produit in self._produits),
            Decimal("0"),
        )
        total_enfants = sum(
            (enfant.valeur_stock() for enfant in self._enfants),
            Decimal("0"),
        )
        return total_local + total_enfants

    def tous_les_produits(self) -> list[Produit]:
        """Parcours en profondeur (préfixe) : les produits du nœud, puis ceux des enfants."""
        resultat = list(self._produits)
        for enfant in self._enfants:
            resultat.extend(enfant.tous_les_produits())
        return resultat

    def trouver(self, nom: str) -> Categorie | None:
        """Recherche en profondeur d'une catégorie par son nom ; None si absente."""
        if self.nom == nom:
            return self
        for enfant in self._enfants:
            trouvee = enfant.trouver(nom)
            if trouvee is not None:
                return trouvee
        return None

    def hauteur(self) -> int:
        """Nombre de niveaux sous ce nœud (une feuille a une hauteur de 0)."""
        if not self._enfants:
            return 0
        return 1 + max(enfant.hauteur() for enfant in self._enfants)

    def parcours_largeur(self) -> list[str]:
        """Noms des catégories niveau par niveau, avec une file (collections.deque)."""
        visites: list[str] = []
        file: deque[Categorie] = deque([self])
        while file:
            courant = file.popleft()
            visites.append(courant.nom)
            file.extend(courant._enfants)
        return visites

    def afficher(self, niveau: int = 0) -> str:
        """Arbre indenté de deux espaces par niveau : « Catalogue (6) », puis «  Terroir (4) »…"""
        prefixe = "  " * niveau
        lignes = [f"{prefixe}{self.nom} ({self.nombre_produits()})"]
        for enfant in self._enfants:
            lignes.append(enfant.afficher(niveau + 1))
        return "\n".join(lignes)
