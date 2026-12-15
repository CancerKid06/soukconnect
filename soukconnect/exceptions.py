"""Exceptions métier de SoukConnect.



Une exception métier porte un nom qui parle au métier (StockInsuffisant)


plutôt qu'une erreur technique générique (ValueError).
"""



class SoukConnectError(Exception):


    """Racine de toutes les erreurs métier du projet."""




class StockInsuffisant(SoukConnectError):


    """La quantité demandée dépasse le stock disponible."""



    def __init__(self, sku: str, demande: int, disponible: int):


        super().__init__(


            f"Stock insuffisant pour {sku} : {demande} demandé(s), {disponible} disponible(s)"
        )


        self.sku = sku


        self.demande = demande


        self.disponible = disponible




class QuantiteInvalide(SoukConnectError):

    """Une quantité doit être un entier strictement positif."""



class PanierVide(SoukConnectError):

    """On ne peut pas commander un panier vide."""



class TransitionInterdite(SoukConnectError):

    """Le statut actuel de la commande n'autorise pas cette action."""




class PaiementRefuse(SoukConnectError):

    """Le paiement a été refusé (plafond dépassé, refus bancaire, etc.)."""



class CodePromoInvalide(SoukConnectError):


    """Raised when a promo code is expired or below the minimum order amount."""


