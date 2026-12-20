"""Fixtures partagées : client, jeton d'authentification, réservation de test."""

import os

import pytest

from api.client import ClientReservation, URL_PAR_DEFAUT
from donnees.reservations import IDENTIFIANTS_ADMIN, nouvelle_reservation


@pytest.fixture(scope="session")
def client():
    """Un seul client pour toute la campagne. L'URL peut être changée par variable d'environnement."""
    return ClientReservation(os.getenv("API_URL", URL_PAR_DEFAUT))


@pytest.fixture(scope="session")
def jeton(client):
    reponse = client.authentifier(
        IDENTIFIANTS_ADMIN["utilisateur"], IDENTIFIANTS_ADMIN["mot_de_passe"]
    )
    assert reponse.status_code == 200, "Authentification impossible : la campagne ne peut pas continuer"
    return reponse.json()["token"]


@pytest.fixture
def reservation_existante(client, jeton):
    """Crée une réservation pour le test, puis la supprime (le test reste indépendant des autres)."""
    donnees = nouvelle_reservation()
    reponse = client.creer(donnees)
    assert reponse.status_code == 200, "Pré-requis non rempli : création impossible"
    identifiant = reponse.json()["bookingid"]
    yield identifiant, donnees
    client.supprimer(identifiant, jeton)
