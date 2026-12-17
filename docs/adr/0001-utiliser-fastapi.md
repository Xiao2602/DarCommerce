# 0001 - Utiliser FastAPI pour exposer les données de commandes

- Statut : accepté
- Date : 2026-11-03
- Décideurs : équipe Data DarCommerce (3 personnes)

## Contexte et problème

Les équipes Opérations et Service client demandent des chiffres de livraison
plusieurs fois par semaine. Aujourd'hui, un data analyst lance un notebook et
envoie un fichier Excel à la main. Nous voulons exposer ces données via une API
HTTP en lecture seule, que d'autres outils (tableau de bord, scripts) pourront
appeler. L'équipe connaît Python et pandas ; personne ne connaît Java ni Go.

## Facteurs de décision

- Réutiliser le code pandas existant sans réécriture.
- Obtenir une documentation d'API à jour sans effort supplémentaire.
- Être en production en moins de trois semaines.

## Options envisagées

1. FastAPI
2. Flask
3. Django REST Framework

## Décision

Option retenue : « FastAPI », parce que c'est la seule des trois qui génère une
description OpenAPI et une page Swagger UI directement à partir du code, et
qu'elle s'appuie sur les annotations de type Python que l'équipe utilise déjà.

## Conséquences

- Positives : documentation interactive disponible sur /docs dès le premier jour ;
  validation automatique des paramètres.
- Négatives : équipe à former à Pydantic ; Django REST aurait offert une interface
  d'administration que nous n'aurons pas.
- Suivi : revoir cette décision si l'API doit un jour gérer des écritures et des
  comptes utilisateurs.
