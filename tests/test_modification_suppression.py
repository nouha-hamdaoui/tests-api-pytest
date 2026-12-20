"""Modification et suppression : avec et sans jeton d'authentification."""

import pytest

from donnees.reservations import nouvelle_reservation


def test_remplacer_une_reservation(client, jeton, reservation_existante):
    """API-14 : PUT avec jeton remplace toute la réservation."""
    identifiant, _ = reservation_existante
    nouvelles_donnees = nouvelle_reservation(firstname="Modifiee", totalprice=320)
    reponse = client.remplacer(identifiant, nouvelles_donnees, jeton)
    assert reponse.status_code == 200
    assert reponse.json() == nouvelles_donnees
    assert client.lire(identifiant).json() == nouvelles_donnees


def test_modifier_un_champ(client, jeton, reservation_existante):
    """API-15 : PATCH ne change que le champ envoyé (non-régression sur les autres)."""
    identifiant, donnees = reservation_existante
    reponse = client.modifier(identifiant, {"additionalneeds": "Parking"}, jeton)
    assert reponse.status_code == 200
    attendu = {**donnees, "additionalneeds": "Parking"}
    assert client.lire(identifiant).json() == attendu


def test_supprimer_une_reservation(client, jeton):
    """API-16 : DELETE avec jeton supprime la réservation, qui n'est plus lisible."""
    identifiant = client.creer(nouvelle_reservation()).json()["bookingid"]
    reponse = client.supprimer(identifiant, jeton)
    assert reponse.status_code == 201  # code renvoyé par cette API pour une suppression réussie
    assert client.lire(identifiant).status_code == 404


@pytest.mark.securite
@pytest.mark.parametrize("jeton_utilise", [None, "jeton-invalide"], ids=["sans jeton", "jeton invalide"])
def test_modification_refusee_sans_jeton_valide(client, reservation_existante, jeton_utilise):
    """API-17 : sans jeton valide, PUT, PATCH et DELETE sont refusés et rien ne change."""
    identifiant, donnees = reservation_existante
    assert client.remplacer(identifiant, nouvelle_reservation(), jeton_utilise).status_code == 403
    assert client.modifier(identifiant, {"firstname": "Pirate"}, jeton_utilise).status_code == 403
    assert client.supprimer(identifiant, jeton_utilise).status_code == 403
    assert client.lire(identifiant).json() == donnees
