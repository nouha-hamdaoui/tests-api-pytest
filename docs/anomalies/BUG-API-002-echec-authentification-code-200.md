# BUG-API-002 : un échec d'authentification répond 200

| Champ | Valeur |
|---|---|
| Environnement | API Restful Booker publique (restful-booker.herokuapp.com) |
| Composant | `POST /auth` |
| Sévérité | Mineure |
| Priorité | Moyenne |
| Test lié | `tests/test_sante_et_auth.py::test_authentification_refusee_code_401` (API-04) |

## Étapes pour reproduire

1. Envoyer `POST /auth` avec `{"username": "admin", "password": "mauvais-mot-de-passe"}`.

## Résultat attendu

Code `401 Unauthorized`.

## Résultat obtenu

Code `200 OK` avec le corps `{"reason": "Bad credentials"}`.

## Impact

Un client qui ne vérifie que le code HTTP croit l'authentification réussie, puis échoue plus loin sans comprendre pourquoi.
