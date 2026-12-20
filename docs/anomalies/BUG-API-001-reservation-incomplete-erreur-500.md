# BUG-API-001 : une réservation incomplète provoque une erreur 500

| Champ | Valeur |
|---|---|
| Environnement | API Restful Booker publique (restful-booker.herokuapp.com) |
| Composant | `POST /booking` |
| Sévérité | Mineure (le serveur refuse bien la donnée, mais avec un code trompeur) |
| Priorité | Moyenne |
| Test lié | `tests/test_negatifs.py::test_creation_incomplete_code_400` (API-19) |

## Étapes pour reproduire

1. Envoyer `POST /booking` avec `Content-Type: application/json`.
2. Corps : une réservation valide sans le champ `firstname`.

## Résultat attendu

Code `400 Bad Request` avec un message indiquant le champ manquant.

## Résultat obtenu

Code `500 Internal Server Error`, sans indication sur la cause.

## Impact

Le client de l'API ne peut pas distinguer une erreur de saisie d'une panne du serveur. Les erreurs de saisie risquent d'être remontées comme des incidents.
