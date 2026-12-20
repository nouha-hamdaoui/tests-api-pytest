"""Client minimal pour l'API Restful Booker.

Toutes les requêtes HTTP passent par cette classe : les tests décrivent
le comportement attendu, le client s'occupe des URL et des en-têtes.
"""

import requests

URL_PAR_DEFAUT = "https://restful-booker.herokuapp.com"


class ClientReservation:
    def __init__(self, url_base: str = URL_PAR_DEFAUT, delai: float = 15):
        self.url_base = url_base.rstrip("/")
        self.delai = delai
        self.session = requests.Session()
        self.session.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )

    def _url(self, chemin: str) -> str:
        return f"{self.url_base}{chemin}"

    @staticmethod
    def _cookie(jeton):
        return {"Cookie": f"token={jeton}"} if jeton else {}

    # Santé et authentification
    def ping(self):
        return self.session.get(self._url("/ping"), timeout=self.delai)

    def authentifier(self, utilisateur: str, mot_de_passe: str):
        corps = {"username": utilisateur, "password": mot_de_passe}
        return self.session.post(self._url("/auth"), json=corps, timeout=self.delai)

    # Lecture
    def lister(self, **filtres):
        return self.session.get(self._url("/booking"), params=filtres, timeout=self.delai)

    def lire(self, identifiant: int):
        return self.session.get(self._url(f"/booking/{identifiant}"), timeout=self.delai)

    # Écriture
    def creer(self, reservation: dict):
        return self.session.post(self._url("/booking"), json=reservation, timeout=self.delai)

    def remplacer(self, identifiant: int, reservation: dict, jeton=None):
        return self.session.put(
            self._url(f"/booking/{identifiant}"),
            json=reservation,
            headers=self._cookie(jeton),
            timeout=self.delai,
        )

    def modifier(self, identifiant: int, champs: dict, jeton=None):
        return self.session.patch(
            self._url(f"/booking/{identifiant}"),
            json=champs,
            headers=self._cookie(jeton),
            timeout=self.delai,
        )

    def supprimer(self, identifiant: int, jeton=None):
        return self.session.delete(
            self._url(f"/booking/{identifiant}"),
            headers=self._cookie(jeton),
            timeout=self.delai,
        )
