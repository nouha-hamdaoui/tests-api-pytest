"""Création de réservations : tests pilotés par les données."""

import pytest
from jsonschema import validate

from donnees.reservations import (
    OPTIONS_VALIDES,
    PRIX_VALIDES,
    SEJOURS_VALIDES,
    nouvelle_reservation,
)
from schemas.reservation import RESERVATION_CREEE


@pytest.fixture
def creer_et_nettoyer(client, jeton):
    """Crée une réservation et la supprime à la fin du test."""
    creees = []

    def _creer(donnees):
        reponse = client.creer(donnees)
        if reponse.status_code == 200:
            creees.append(reponse.json()["bookingid"])
        return reponse

    yield _creer
    for identifiant in creees:
        client.supprimer(identifiant, jeton)


@pytest.mark.smoke
def test_creer_une_reservation(creer_et_nettoyer):
    """API-10 : une réservation valide est créée et renvoyée à l'identique."""
    donnees = nouvelle_reservation()
    reponse = creer_et_nettoyer(donnees)
    assert reponse.status_code == 200
    validate(reponse.json(), RESERVATION_CREEE)
    assert reponse.json()["booking"] == donnees


@pytest.mark.parametrize("prix, _", PRIX_VALIDES, ids=[p[1] for p in PRIX_VALIDES])
def test_creer_selon_le_prix(creer_et_nettoyer, prix, _):
    """API-11 : partitions d'équivalence et valeurs limites sur le prix."""
    reponse = creer_et_nettoyer(nouvelle_reservation(totalprice=prix))
    assert reponse.status_code == 200
    assert reponse.json()["booking"]["totalprice"] == prix


@pytest.mark.parametrize("options, _", OPTIONS_VALIDES, ids=[o[1] for o in OPTIONS_VALIDES])
def test_creer_selon_les_options(creer_et_nettoyer, options, _):
    """API-12 : acompte et besoins particuliers sont enregistrés tels que saisis."""
    reponse = creer_et_nettoyer(nouvelle_reservation(**options))
    assert reponse.status_code == 200
    reservation = reponse.json()["booking"]
    for champ, valeur in options.items():
        assert reservation[champ] == valeur


@pytest.mark.parametrize("sejour, _", SEJOURS_VALIDES, ids=[s[1] for s in SEJOURS_VALIDES])
def test_creer_selon_le_sejour(creer_et_nettoyer, sejour, _):
    """API-13 : les dates d'arrivée et de départ sont conservées."""
    reponse = creer_et_nettoyer(nouvelle_reservation(bookingdates=sejour))
    assert reponse.status_code == 200
    assert reponse.json()["booking"]["bookingdates"] == sejour
