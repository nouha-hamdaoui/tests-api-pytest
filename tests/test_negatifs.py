"""Cas négatifs sur la création : données manquantes."""

import pytest

from donnees.reservations import nouvelle_reservation

CHAMPS_OBLIGATOIRES = ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"]


def sans(champ: str) -> dict:
    donnees = nouvelle_reservation()
    del donnees[champ]
    return donnees


@pytest.mark.negatif
@pytest.mark.parametrize("champ", CHAMPS_OBLIGATOIRES)
def test_creation_refusee_si_champ_manquant(client, champ):
    """API-18 : une réservation incomplète n'est pas créée."""
    reponse = client.creer(sans(champ))
    assert reponse.status_code != 200


@pytest.mark.anomalie
@pytest.mark.xfail(strict=True, reason="BUG-API-001 : réservation incomplète renvoyée en 500 au lieu de 400")
def test_creation_incomplete_code_400(client):
    """API-19 : une réservation incomplète devrait répondre 400 (anomalie connue)."""
    assert client.creer(sans("firstname")).status_code == 400
