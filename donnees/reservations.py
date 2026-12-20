"""Jeux de données des tests, séparés du code des tests."""

import uuid

IDENTIFIANTS_ADMIN = {"utilisateur": "admin", "mot_de_passe": "password123"}


def nouvelle_reservation(**modifications) -> dict:
    """Réservation valide, avec un nom unique pour retrouver la sienne."""
    reservation = {
        "firstname": "Nouha",
        "lastname": f"Test-{uuid.uuid4().hex[:8]}",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-03-10", "checkout": "2027-03-14"},
        "additionalneeds": "Petit-déjeuner",
    }
    reservation.update(modifications)
    return reservation


# Partitions d'équivalence et valeurs limites sur le prix total.
PRIX_VALIDES = [
    (0, "prix nul, valeur limite basse"),
    (1, "plus petit prix positif"),
    (150, "prix courant"),
    (99999, "prix très élevé"),
]

# Combinaisons d'options : acompte versé ou non, besoin particulier ou non.
OPTIONS_VALIDES = [
    ({"depositpaid": True, "additionalneeds": "Petit-déjeuner"}, "acompte et petit-déjeuner"),
    ({"depositpaid": False, "additionalneeds": "Lit bébé"}, "sans acompte, lit bébé"),
    ({"depositpaid": True, "additionalneeds": ""}, "sans besoin particulier"),
]

# Séjours : une nuit, une semaine, à cheval sur deux années.
SEJOURS_VALIDES = [
    ({"checkin": "2027-05-01", "checkout": "2027-05-02"}, "une nuit"),
    ({"checkin": "2027-06-01", "checkout": "2027-06-08"}, "une semaine"),
    ({"checkin": "2027-12-30", "checkout": "2028-01-02"}, "changement d'année"),
]
