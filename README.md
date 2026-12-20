# Tests d'API avec pytest

Campagne de tests automatisés de l'API REST [Restful Booker](https://restful-booker.herokuapp.com), une API de réservation d'hôtel d'entraînement, écrite en Python avec pytest et requests.

![Tests API pytest](../../actions/workflows/tests.yml/badge.svg)

Ce projet complète mon projet [Playwright](https://github.com/nouha-hamdaoui/automatisation-test) : ici, uniquement l'API, testée de façon plus complète.

## Ce que montre ce projet

| Pratique | Où la voir |
|---|---|
| Client d'API séparé des tests (les tests décrivent le comportement, pas les requêtes) | [`api/client.py`](api/client.py) |
| Jeux de données séparés, partitions d'équivalence et valeurs limites | [`donnees/reservations.py`](donnees/reservations.py) |
| Tests pilotés par les données (`@pytest.mark.parametrize`) | [`tests/test_creation.py`](tests/test_creation.py) |
| Fixtures : authentification, création et nettoyage des données de test | [`conftest.py`](conftest.py) |
| Validation du format des réponses (schémas JSON) | [`schemas/reservation.py`](schemas/reservation.py) |
| Tests de sécurité : accès refusé sans jeton valide | [`tests/test_modification_suppression.py`](tests/test_modification_suppression.py) |
| Anomalies documentées et suivies par des tests `xfail` | [`docs/anomalies/`](docs/anomalies/) |
| Intégration continue avec rapport HTML | [`.github/workflows/tests.yml`](.github/workflows/tests.yml) |

## Couverture

| Réf. | Cas de test | Type |
|---|---|---|
| API-01 | L'API répond au ping | Smoke |
| API-02 | Identifiants valides : un jeton est renvoyé | Smoke |
| API-03 | Identifiants invalides (3 cas) : aucun jeton | Sécurité |
| API-04 | Échec d'authentification en 401 | Anomalie BUG-API-002 |
| API-05 | Liste des réservations au bon format | Smoke |
| API-06 | Relecture d'une réservation identique à la saisie | Fonctionnel |
| API-07 | Filtre prénom + nom | Fonctionnel |
| API-08 | Filtre sans résultat : liste vide | Fonctionnel |
| API-09 | Réservation inexistante : 404 | Négatif |
| API-10 | Création d'une réservation valide | Smoke |
| API-11 | Prix : 0, 1, courant, très élevé | Valeurs limites |
| API-12 | Acompte et besoins particuliers (3 combinaisons) | Partitions |
| API-13 | Séjours : une nuit, une semaine, changement d'année | Partitions |
| API-14 | Remplacement complet (PUT) avec jeton | Fonctionnel |
| API-15 | Modification d'un seul champ (PATCH), les autres inchangés | Non-régression |
| API-16 | Suppression puis relecture impossible | Fonctionnel |
| API-17 | PUT, PATCH et DELETE refusés sans jeton valide (2 cas) | Sécurité |
| API-18 | Création refusée si un champ obligatoire manque (5 cas) | Négatif |
| API-19 | Création incomplète en 400 | Anomalie BUG-API-001 |

33 tests au total. Les deux anomalies sont marquées `xfail` : la campagne reste verte tant que l'anomalie existe, et signale le jour où elle est corrigée.

## Lancer les tests

```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt

pytest                    # toute la campagne
pytest -m smoke           # tests rapides seulement
pytest -m "securite or negatif"
pytest --html=rapport.html --self-contained-html   # avec rapport HTML
```

L'URL de l'API peut être changée avec la variable d'environnement `API_URL`.

## Organisation

```
api/            client HTTP de l'API
donnees/        jeux de données de test
schemas/        schémas JSON attendus
tests/          cas de test, un fichier par fonctionnalité
docs/anomalies/ fiches d'anomalies
conftest.py     fixtures partagées
pytest.ini      configuration et marqueurs
```

## Auteure

Nouha Hamdaoui, testeuse QA fonctionnelle certifiée ISTQB CTFL v4.0. Portfolio : [hamdaoui-nouha.fr](https://hamdaoui-nouha.fr)
