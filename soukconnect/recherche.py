"""Index inversé simple pour la recherche textuelle dans le catalogue."""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterable

from soukconnect.produit import Produit

try:
    from soukconnect.outils import mots_normalises, sans_accents
except ImportError:
    import unicodedata

    def sans_accents(texte: str) -> str:
        normalise = unicodedata.normalize("NFKD", texte)
        return "".join(ch for ch in normalise if not unicodedata.combining(ch))

    def mots_normalises(texte: str) -> list[str]:
        propre = sans_accents(texte).lower()
        return [mot for mot in re.findall(r"[a-z0-9]+", propre) if len(mot) > 1]


class IndexTexte:
    """Indexe les produits par mots normalisés pour une recherche rapide."""

    def __init__(self) -> None:
        self._index: dict[str, list[Produit]] = defaultdict(list)
        self._skus_par_mot: dict[str, set[str]] = defaultdict(set)

    def _tokens_produit(self, produit: Produit) -> set[str]:
        champs: list[str] = []
        for attribut in ("sku", "nom", "titre", "description", "categorie", "origine"):
            valeur = getattr(produit, attribut, None)
            if isinstance(valeur, str) and valeur:
                champs.append(valeur)
        return set(mots_normalises(" ".join(champs)))

    def indexer(self, produit: Produit) -> None:
        """Ajoute un produit à l'index inversé."""
        for token in self._tokens_produit(produit):
            if produit.sku not in self._skus_par_mot[token]:
                self._skus_par_mot[token].add(produit.sku)
                self._index[token].append(produit)

    def rechercher(self, texte: str | None) -> Iterable[Produit]:
        """Retourne les produits correspondant à tous les mots de la requête."""
        if not texte or not texte.strip():
            return []

        tokens = mots_normalises(texte)
        if not tokens:
            return []

        resultats: list[Produit] = list(self._index.get(tokens[0], []))
        for token in tokens[1:]:
            autorises = self._skus_par_mot.get(token, set())
            resultats = [p for p in resultats if p.sku in autorises]

        return resultats
