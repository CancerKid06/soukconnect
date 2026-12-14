"""Promo codes and discount strategy adapter for SoukConnect."""

import re
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir

_CODE_PATTERN = re.compile(r"^[A-Z0-9]{4,20}$")


@dataclass(frozen=True)
class CodePromo:
    """Immutable promo code applying a percentage discount with optional expiry and minimum."""

    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = field(default_factory=lambda: Decimal("0"))

    def __post_init__(self) -> None:
        normalized_code = self.code.strip().upper()
        object.__setattr__(self, "code", normalized_code)

        if not _CODE_PATTERN.fullmatch(self.code):
            raise ValueError(
                "Le code promo doit contenir entre 4 et 20 caractères alphanumériques majuscules."
            )

        if isinstance(self.pourcentage, bool) or not (1 <= self.pourcentage <= 50):
            raise ValueError("Le pourcentage de remise doit être compris entre 1 et 50.")

        min_amount = Decimal(str(self.montant_minimum))
        object.__setattr__(self, "montant_minimum", min_amount)

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        """Return the rounded discount amount for `sous_total` at `aujourd_hui`."""
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide(f"Code promo {self.code} expiré.")

        subtotal = Decimal(str(sous_total))
        if subtotal < self.montant_minimum:
            raise CodePromoInvalide(
                f"Montant minimum de {self.montant_minimum} DH non atteint pour {self.code}."
            )

        raw_discount = subtotal * Decimal(self.pourcentage) / Decimal("100")
        return arrondir(raw_discount)


class RemiseCodePromo:
    """Adapter exposing a `PolitiqueRemise`-compatible `appliquer(montant)` method."""

    def __init__(self, code_promo: CodePromo, aujourd_hui: date) -> None:
        self.code_promo = code_promo
        self.aujourd_hui = aujourd_hui

    def appliquer(self, montant: Decimal) -> Decimal:
        base = Decimal(str(montant))
        discount = self.code_promo.remise(base, self.aujourd_hui)
        return arrondir(base - discount)
