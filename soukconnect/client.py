from __future__ import annotations

import re

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.IGNORECASE)


class Client:
    def __init__(self, nom: str, email: str, ville: str, est_pro: bool = False) -> None:
        if not isinstance(nom, str) or not nom.strip():
            raise ValueError("Le nom du client est obligatoire.")

        if not isinstance(email, str):
            raise ValueError("Adresse e-mail invalide.")
        email_normalise = email.strip().lower()
        if not _EMAIL_RE.match(email_normalise):
            raise ValueError(f"Adresse e-mail invalide : {email!r}")

        self._nom = nom.strip()
        self._email = email_normalise
        self._ville = ville.strip() if isinstance(ville, str) else ville
        self._est_pro = bool(est_pro)

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def email(self) -> str:
        return self._email

    @property
    def ville(self) -> str:
        return self._ville

    def est_pro(self) -> bool:
        return self._est_pro

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Client):
            return NotImplemented
        return self._email == other._email

    def __hash__(self) -> int:
        return hash(self._email)
