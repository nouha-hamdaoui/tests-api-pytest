"""Disponibilité de l'API et authentification."""

import pytest
from jsonschema import validate

from donnees.reservations import IDENTIFIANTS_ADMIN
from schemas.reservation import JETON


@pytest.mark.smoke
def test_api_disponible(client):
    """API-01 : le service répond (ping)."""
    assert client.ping().status_code == 201


@pytest.mark.smoke
def test_authentification_identifiants_valides(client):
    """API-02 : des identifiants valides donnent un jeton."""
    reponse = client.authentifier(
        IDENTIFIANTS_ADMIN["utilisateur"], IDENTIFIANTS_ADMIN["mot_de_passe"]
    )
    assert reponse.status_code == 200
    validate(reponse.json(), JETON)


@pytest.mark.securite
@pytest.mark.parametrize(
    "utilisateur, mot_de_passe",
    [
        ("admin", "mauvais-mot-de-passe"),
        ("inconnu", "password123"),
        ("", ""),
    ],
    ids=["mot de passe faux", "utilisateur inconnu", "champs vides"],
)
def test_authentification_refusee(client, utilisateur, mot_de_passe):
    """API-03 : des identifiants invalides ne donnent aucun jeton."""
    corps = client.authentifier(utilisateur, mot_de_passe).json()
    assert "token" not in corps
    assert corps.get("reason") == "Bad credentials"


@pytest.mark.anomalie
@pytest.mark.xfail(strict=True, reason="BUG-API-002 : échec d'authentification renvoyé en 200 au lieu de 401")
def test_authentification_refusee_code_401(client):
    """API-04 : un échec d'authentification devrait répondre 401 (anomalie connue)."""
    assert client.authentifier("admin", "mauvais-mot-de-passe").status_code == 401
