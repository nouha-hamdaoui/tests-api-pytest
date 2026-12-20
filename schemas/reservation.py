"""Schémas JSON attendus : on vérifie la forme des réponses, pas seulement le code HTTP."""

DATES = {
    "type": "object",
    "required": ["checkin", "checkout"],
    "properties": {
        "checkin": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"},
        "checkout": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"},
    },
}

RESERVATION = {
    "type": "object",
    "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
    "properties": {
        "firstname": {"type": "string"},
        "lastname": {"type": "string"},
        "totalprice": {"type": "integer"},
        "depositpaid": {"type": "boolean"},
        "bookingdates": DATES,
        "additionalneeds": {"type": "string"},
    },
}

RESERVATION_CREEE = {
    "type": "object",
    "required": ["bookingid", "booking"],
    "properties": {
        "bookingid": {"type": "integer"},
        "booking": RESERVATION,
    },
}

LISTE_IDENTIFIANTS = {
    "type": "array",
    "items": {
        "type": "object",
        "required": ["bookingid"],
        "properties": {"bookingid": {"type": "integer"}},
    },
}

JETON = {
    "type": "object",
    "required": ["token"],
    "properties": {"token": {"type": "string", "minLength": 1}},
}
