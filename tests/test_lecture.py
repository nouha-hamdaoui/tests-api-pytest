"""Consultation des réservations."""

import pytest
from jsonschema import validate

from schemas.reservation import LISTE_IDENTIFIANTS, RESERVATION


@pytest.mark.smoke
def test_lister_les_reservations(client):
    """API-05 : la liste des réservations est renvoyée au bon format."""
    reponse = client.lister()
    assert reponse.status_code == 200
    validate(reponse.json(), LISTE_IDENTIFIANTS)


def test_lire_une_reservation(client, reservation_existante):
    """API-06 : une réservation se relit avec les données saisies."""
    identifiant, donnees = reservation_existante
    reponse = client.lire(identifiant)
    assert reponse.status_code == 200
    validate(reponse.json(), RESERVATION)
    assert reponse.json() == donnees


def test_filtrer_par_nom(client, reservation_existante):
    """API-07 : le filtre prénom + nom retrouve la réservation créée."""
    identifiant, donnees = reservation_existante
    reponse = client.lister(firstname=donnees["firstname"], lastname=donnees["lastname"])
    assert reponse.status_code == 200
    assert identifiant in [r["bookingid"] for r in reponse.json()]


def test_filtre_sans_resultat(client):
    """API-08 : un filtre qui ne correspond à rien renvoie une liste vide, pas une erreur."""
    reponse = client.lister(firstname="Personne", lastname="Introuvable-0000")
    assert reponse.status_code == 200
    assert reponse.json() == []


@pytest.mark.negatif
def test_lire_reservation_inexistante(client):
    """API-09 : une réservation inexistante répond 404."""
    assert client.lire(999999999).status_code == 404
