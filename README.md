# DarCommerce API

DarCommerce API est une API FastAPI en lecture seule qui permet d'explorer les
14 455 commandes 2025 de l'e-commerçant fictif DarCommerce. Elle couvre les
commandes individuelles, la pagination et les filtres, ainsi que les statistiques
par région et par mois.

## Pour qui ?

Cette API s'adresse aux équipes commerciales et opérations qui souhaitent
consulter les données de livraison, aux développeurs qui préparent des outils
d'analyse, et aux équipes qui veulent tester ou intégrer les données DarCommerce.

## Démarrage rapide

Depuis le dossier `darcommerce-api` :

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
fastapi dev app/main.py
```

Ouvrez ensuite [Swagger UI](http://127.0.0.1:8000/docs) ou
[Redoc](http://127.0.0.1:8000/redoc). Pour vérifier l'installation :

```powershell
pytest
```

Le résultat attendu est `7 passed`.

## Documentation

- Instructions complètes : [INSTALL.md](INSTALL.md)
- Sources OpenAPI produites par FastAPI : `http://127.0.0.1:8000/openapi.json`
- Documentation code-first des cinq routes existantes :
  [docs/api/code-first.md](docs/api/code-first.md)
- Contrat design-first de l'alerte (route non encore implémentée) :
  [docs/api/alertes-openapi.yaml](docs/api/alertes-openapi.yaml)
- Décisions et spécifications : [docs/](docs/)
- Code applicatif : [app/](app/)

## Endpoints principaux

| Endpoint | Description |
|---|---|
| `GET /sante` | Vérifier l'état de l'API et le nombre de commandes |
| `GET /commandes/{id_commande}` | Rechercher une commande par identifiant |
| `GET /commandes` | Lister les commandes avec filtres et pagination |
| `GET /stats/delais` | Lire les délais moyens mensuels, avec filtre régional |
| `GET /stats/regions` | Comparer les régions sur une période |

Exemple :

```text
http://127.0.0.1:8000/stats/delais?region=Marrakech-Safi
```
