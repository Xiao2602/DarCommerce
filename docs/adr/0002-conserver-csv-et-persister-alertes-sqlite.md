# 0002 - Conserver le CSV et persister les alertes dans SQLite

- Statut : proposé
- Date : 2026-12-16
- Décideurs : équipe Data DarCommerce

## Contexte et problème

Le CSV nettoyé contient 14 455 commandes, pèse 1,1 Mo et est exporté chaque
nuit. Son chargement actuel prend environ 0,3 seconde et utilise environ 6 Mo
de RAM. La future alerte doit mémoriser les alertes déjà émises afin de ne pas
les renvoyer. Aucun serveur de base de données n'existe et l'équipe n'a pas
d'expérience d'administration PostgreSQL. L'export pourrait devenir horaire en
2027.

## Facteurs de décision

- Conserver un temps de chargement proche des 0,3 seconde et une empreinte
  mémoire proche des 6 Mo tant que le volume reste de cet ordre.
- Persister les identifiants et dates d'émission des alertes pour dédupliquer
  les envois après un redémarrage.
- Éviter d'introduire un serveur et des coûts récurrents sans besoin démontré.
- Pouvoir évoluer si la fréquence d'export augmente ou si plusieurs instances
  doivent partager les alertes.

## Options envisagées

1. **CSV chargé en mémoire seul** : conserver le fonctionnement actuel et
   mémoriser les alertes uniquement en mémoire.
2. **CSV chargé en mémoire avec SQLite** : garder le CSV comme source des
   commandes et ajouter une base SQLite pour l'historique des alertes.
3. **Remplacer le CSV par PostgreSQL** : charger les commandes et les alertes
   dans un serveur PostgreSQL géré.

## Décision

Option retenue : **CSV chargé en mémoire avec SQLite pour les alertes**.
Le jeu de commandes actuel est petit (1,1 Mo, 14 455 lignes et 6 Mo en mémoire)
et se charge en 0,3 seconde ; les faits disponibles ne justifient pas de
remplacer cette source ni de payer un serveur. En revanche, la déduplication
des alertes exige une écriture durable, que le CSV des commandes et la mémoire
seule ne garantissent pas. SQLite apporte cette persistance sans serveur
dédié. Cette décision suppose que l'application conserve un fichier SQLite
durable et qu'une seule instance écrive les alertes.

Chaque alerte émise est enregistrée dans SQLite avec au minimum son
identifiant métier stable, sa date d'émission et les dimensions nécessaires à
la retrouver (région, période et, si applicable, transporteur). Une contrainte
d'unicité sur l'identifiant métier empêche l'émission d'un doublon. Le CSV
reste la source de lecture des commandes ; aucune alerte ne doit être écrite
dans ce fichier.

## Volume et coûts estimés

- **Données actuelles** : 14 455 commandes dans 1,1 Mo de CSV ; le chargement
  occupe environ 6 Mo de RAM.
- **Évolution horaire, scénario conditionnel** : si chaque export horaire est
  une copie complète de même taille, cela représente 24 × 1,1 Mo = 26,4 Mo
  lus ou transférés par jour et 24 × 14 455 = 346 920 lignes traitées par
  jour. Conserver les 24 copies quotidiennes pendant un an représenterait
  environ 9,64 Go. Ce stockage n'est pas nécessaire si chaque export remplace
  le précédent ; la taille et le mode d'export 2027 restent à confirmer.
- **Alertes** : le nombre exact ne peut pas être déduit des faits disponibles.
  Il dépend du nombre de groupes surveillés, du seuil et de la fréquence de
  calcul. À raison d'une alerte au plus par groupe et par période, le volume
  maximal est `nombre de groupes × nombre de périodes`; il faut mesurer ces
  deux valeurs avant de dimensionner l'historique.
- **PostgreSQL géré** : environ 400 MAD par mois, soit 4 800 MAD par an et
  14 400 MAD sur 3 ans, hors coûts de mise en place et de formation qui ne
  sont pas connus.
- **CSV seul** : aucun nouveau coût serveur, mais ne répond pas au besoin de
  persister les alertes.
- **SQLite** : aucun serveur géré supplémentaire prévu dans cette option ;
  les éventuels coûts d'exploitation et de sauvegarde sont à confirmer selon
  l'environnement de déploiement.

## Conséquences

- Positives : le chargement des commandes reste simple et rapide ; l'historique
  des alertes survit aux redémarrages et permet d'éviter les doublons ; aucun
  serveur PostgreSQL n'est à administrer au démarrage.
- Négatives : il faut gérer les écritures, les transactions, les sauvegardes
  et la conservation du fichier SQLite ; SQLite nécessite une formation de
  base aux tables, clés uniques et transactions. Le fichier doit être sur un
  stockage durable, faute de quoi les alertes mémorisées seraient perdues.
- Compétences : l'équipe utilise déjà Python et pandas. SQLite demande des
  notions de SQL, de transactions et de sauvegarde, mais pas l'administration
  d'un serveur. Personne dans l'équipe n'a administré PostgreSQL ; cette option
  nécessiterait donc une montée en compétence ou un appui externe, en plus du
  coût récurrent connu de 400 MAD par mois.
- Suivi : mesurer le temps de calcul, le volume d'alertes enregistrées et les
  doublons évités pendant les 3 premiers mois. Réexaminer la décision avant le
  passage à des exports horaires en 2027, ou dès que le fichier SQLite ne peut
  plus être conservé sur un stockage durable partagé par l'application.

## Options en détail

### CSV chargé en mémoire seul

- Pour : conserve le fonctionnement actuel, avec un chargement en environ
  0,3 seconde et environ 6 Mo de RAM ; aucun serveur à administrer.
- Contre : une alerte connue seulement en mémoire est oubliée au redémarrage et
  peut être renvoyée ; le CSV actuel est une source de commandes, pas un
  registre d'événements.

### CSV chargé en mémoire avec SQLite

- Pour : conserve les performances et le format actuel des commandes tout en
  ajoutant un registre persistant des alertes ; évite un serveur dédié.
- Contre : ajoute un fichier d'état à sauvegarder et à protéger contre la
  perte ; convient à une seule instance d'écriture dans la décision présente.

### PostgreSQL géré

- Pour : fournit un stockage serveur partagé, adapté si plusieurs instances
  doivent lire et écrire le même historique.
- Contre : coûte environ 400 MAD par mois (4 800 MAD par an) et personne dans
  l'équipe ne l'a administré ; les données actuelles n'établissent pas encore
  la nécessité de remplacer le CSV.
