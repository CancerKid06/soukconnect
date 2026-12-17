"""Données et état de démonstration pour l'API et l'interface web SoukConnect."""

from __future__ import annotations

import os
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

from soukconnect.assistant import AssistantClient, GenerateurOllama
from soukconnect.catalogue import Catalogue
from soukconnect.categories import Categorie
from soukconnect.commande import Commande
from soukconnect.cooperative import Cooperative
from soukconnect.depots import DepotCommandes, DepotPaniers
from soukconnect.evenements import Evenements
from soukconnect.fabrique_paiement import MoyenPaiementFactory
from soukconnect.paiement import PasserelleSimulee
from soukconnect.produit import ProduitEnStock, ProduitNumerique
from soukconnect.service_catalogue import ServiceCatalogue
from soukconnect.service_commande import ServiceCommande

RACINE_PROJET = Path(__file__).resolve().parent.parent
DOSSIER_FAQ = RACINE_PROJET / "donnees" / "faq"


@dataclass
class Etat:
    """État applicatif injecté dans les routes via FastAPI."""

    catalogue: ServiceCatalogue
    paniers: DepotPaniers
    commandes: DepotCommandes
    paiements: MoyenPaiementFactory
    service_commande: ServiceCommande
    evenements: Evenements
    assistant: AssistantClient
    alertes: AlertesStock


@dataclass(frozen=True)
class AlerteStock:
    sku: str
    stock_restant: int


class AlertesStock:
    """Conserve les alertes émises lorsqu'une commande laisse un stock bas."""

    def __init__(self, evenements: Evenements, seuil: int = 5) -> None:
        self.alertes: list[AlerteStock] = []
        self._seuil = seuil
        evenements.abonner("commande_payee", self._verifier_stock)

    def _verifier_stock(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            stock = getattr(ligne.produit, "stock", None)
            if stock is not None and stock < self._seuil:
                self.alertes.append(AlerteStock(ligne.produit.sku, stock))


def creer_assistant(dossier_faq: Path = DOSSIER_FAQ) -> AssistantClient:
    """Construit l'assistant RAG (extractif par défaut, ou Ollama si SOUK_IA=ollama)."""
    if os.environ.get("SOUK_IA") == "ollama":
        modele = os.environ.get("SOUK_MODELE", "qwen2.5:1.5b")
        return AssistantClient.depuis_dossier(dossier_faq, GenerateurOllama(modele))
    return AssistantClient.depuis_dossier(dossier_faq)


def creer_catalogue_demo() -> ServiceCatalogue:
    """Crée un catalogue et un arbre de catégories de démonstration."""
    mogador = Cooperative("Coopérative Argan Mogador", "Essaouira")
    terroir_cooperative = Cooperative("Coopérative du Terroir", "Settat")
    artisanat = Cooperative("Artisans du Maroc", "Safi")

    racine = Categorie("Catalogue")
    terroir = racine.ajouter_sous_categorie("Terroir")
    argan = terroir.ajouter_sous_categorie("Argan")
    huiles = argan.ajouter_sous_categorie("Huiles")
    amlou = argan.ajouter_sous_categorie("Amlou")
    miel = terroir.ajouter_sous_categorie("Miel")
    decoration = racine.ajouter_sous_categorie("Décoration")
    poterie = decoration.ajouter_sous_categorie("Poterie")
    cuir = decoration.ajouter_sous_categorie("Cuir")
    tapis = decoration.ajouter_sous_categorie("Tapis")
    ateliers = racine.ajouter_sous_categorie("Ateliers en ligne")

    produits = [
        (
            ProduitEnStock(
                "ARG-260", "Savon naturel à l'argan", Decimal("119.00"), 18, mogador
            ),
            huiles,
        ),
        (
            ProduitEnStock(
                "ARG-250",
                "Huile d'argan cosmétique 250 ml",
                Decimal("149.90"),
                40,
                mogador,
                Decimal("0.30"),
            ),
            huiles,
        ),
        (
            ProduitEnStock(
                "ARG-500",
                "Huile d'argan cosmétique 500 ml",
                Decimal("269.00"),
                6,
                mogador,
                Decimal("0.55"),
            ),
            huiles,
        ),
        (
            ProduitEnStock(
                "ARG-310",
                "Amlou aux amandes 300 g",
                Decimal("89.00"),
                12,
                mogador,
                Decimal("0.40"),
            ),
            amlou,
        ),
        (
            ProduitEnStock(
                "MIE-01", "Miel de fleurs 500 g", Decimal("85.00"), 20, terroir_cooperative
            ),
            miel,
        ),
        (
            ProduitEnStock(
                "MIE-02", "Miel de thym 1 kg", Decimal("340.00"), 8, terroir_cooperative
            ),
            miel,
        ),
        (
            ProduitEnStock(
                "POT-12",
                "Tajine de Safi",
                Decimal("220.00"),
                5,
                artisanat,
                Decimal("2.50"),
            ),
            poterie,
        ),
        (
            ProduitEnStock(
                "CUI-07", "Babouches en cuir", Decimal("180.00"), 10, artisanat
            ),
            cuir,
        ),
        (
            ProduitEnStock(
                "TAP-01",
                "Tapis Azilal 2 × 1 m",
                Decimal("1200.00"),
                3,
                artisanat,
                Decimal("3.50"),
            ),
            tapis,
        ),
        (
            ProduitEnStock(
                "TAP-02",
                "Tapis berbère artisanal",
                Decimal("1650.00"),
                3,
                artisanat,
                Decimal("4.00"),
            ),
            tapis,
        ),
        (
            ProduitNumerique(
                "ATL-02", "Atelier de poterie avancé", Decimal("480.00"), artisanat
            ),
            ateliers,
        ),
    ]

    atelier_tissage = ProduitNumerique(
        "ATL-01", "Atelier en ligne : initiation au tissage", Decimal("150.00"), artisanat
    )

    catalogue = Catalogue()
    for produit, categorie in produits:
        catalogue.ajouter(produit)
        categorie.ajouter_produit(produit)
        if isinstance(produit, ProduitEnStock) and produit.cooperative is not None:
            produit.cooperative.publier(produit)
    catalogue.ajouter(atelier_tissage)
    ateliers.ajouter_produit(atelier_tissage)

    return ServiceCatalogue(catalogue, racine)


def creer_etat_demo() -> Etat:
    """Initialise un état complet et isolé pour l'API ou un test."""
    catalogue = creer_catalogue_demo()
    paniers = DepotPaniers()
    commandes = DepotCommandes()
    evenements = Evenements()
    passerelle = PasserelleSimulee()
    paiements = MoyenPaiementFactory(passerelle)
    service_commande = ServiceCommande(commandes, evenements)
    alertes = AlertesStock(evenements)
    assistant = creer_assistant()
    return Etat(
        catalogue=catalogue,
        paniers=paniers,
        commandes=commandes,
        paiements=paiements,
        service_commande=service_commande,
        evenements=evenements,
        assistant=assistant,
        alertes=alertes,
    )
