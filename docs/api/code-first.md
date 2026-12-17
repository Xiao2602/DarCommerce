# API DarCommerce — documentation code-first

Cette documentation décrit les cinq routes réellement exposées par
`app/main.py` (version API `0.3.0`). Les tags affichés par FastAPI sont déduits
du premier segment du chemin : `sante`, `commandes` et `stats`. Les exemples
ci-dessous proviennent des données du projet.

## `GET /sante`

- **Sommaire :** Vérifier l’état de l’API
- **Description :** Retourne l’état de santé de l’API et le nombre de commandes
  chargées.
- **Tag :** `sante`
- **Réponses :**
  - `200` — objet contenant `statut` (chaîne) et `nb_commandes` (entier).
- **Exemple `200` :**

  ```json
  {
    "statut": "ok",
    "nb_commandes": 14455
  }
  ```

- **Contraintes :** Aucun paramètre. Le nombre varie selon le jeu de données
  chargé.

## `GET /commandes/{id_commande}`

- **Sommaire :** Lire une commande
- **Description :** Recherche une commande par son identifiant.
- **Tag :** `commandes`
- **Paramètre de chemin :** `id_commande` — chaîne obligatoire.
- **Réponses :**
  - `200` — une commande.
  - `404` — commande absente, avec `{"detail":"Commande introuvable"}`.
- **Exemple `200` :**

  ```json
  {
    "id_commande": "DC100011",
    "date_commande": "2025-01-01",
    "region": "Casablanca-Settat",
    "canal": "web",
    "categorie": "Maison",
    "montant_mad": 412.54,
    "delai_livraison_j": 2,
    "transporteur": "TransExpress",
    "retour": false,
    "note_client": 3
  }
  ```

- **Contraintes :** Le code ne valide pas de format particulier pour
  `id_commande`. Une commande inconnue produit `404`.

## `GET /commandes`

- **Sommaire :** Lister les commandes
- **Description :** Retourne une page de commandes, avec filtres facultatifs.
- **Tag :** `commandes`
- **Paramètres de requête :**
  - `region` — chaîne facultative ; filtre exact sur la région.
  - `mois` — chaîne facultative ; filtre exact sur le mois (`YYYY-MM` dans les
    données).
  - `page` — entier, défaut `1`.
  - `taille_page` — entier, défaut `50`.
- **Réponses :**
  - `200` — objet `PageCommandes` : `total`, `page`, `taille_page` et
    `commandes` (tableau de commandes).
  - `422` — types invalides ou limites de pagination dépassées.
- **Exemple `200`** (`taille_page=1`) :

  ```json
  {
    "total": 14455,
    "page": 1,
    "taille_page": 1,
    "commandes": [
      {
        "id_commande": "DC100011",
        "date_commande": "2025-01-01",
        "region": "Casablanca-Settat",
        "canal": "web",
        "categorie": "Maison",
        "montant_mad": 412.54,
        "delai_livraison_j": 2,
        "transporteur": "TransExpress",
        "retour": false,
        "note_client": 3
      }
    ]
  }
  ```

- **Contraintes :** `page >= 1` et `1 <= taille_page <= 500`. Une région ou un
  mois sans correspondance ne produit pas d’erreur : `total` vaut `0` et
  `commandes` est vide.

## `GET /stats/delais`

- **Sommaire :** Consulter les délais moyens
- **Description :** Retourne, pour chaque mois et région (ou pour la région
  filtrée), le délai de livraison moyen en jours et le nombre de commandes.
- **Tag :** `stats`
- **Paramètre de requête :** `region` — chaîne facultative ; filtre exact sur
  la région.
- **Réponses :**
  - `200` — tableau de statistiques : `region`, `mois`, `delai_moyen_j` et
    `nb_commandes`.
  - `404` — région inconnue lorsque le filtre `region` est fourni.
- **Exemple `200`** (`region=Marrakech-Safi`) :

  ```json
  [
    {"region": "Marrakech-Safi", "mois": "2025-01", "delai_moyen_j": 2.45, "nb_commandes": 137},
    {"region": "Marrakech-Safi", "mois": "2025-02", "delai_moyen_j": 2.7, "nb_commandes": 125},
    {"region": "Marrakech-Safi", "mois": "2025-03", "delai_moyen_j": 2.56, "nb_commandes": 149},
    {"region": "Marrakech-Safi", "mois": "2025-04", "delai_moyen_j": 2.67, "nb_commandes": 150},
    {"region": "Marrakech-Safi", "mois": "2025-05", "delai_moyen_j": 2.44, "nb_commandes": 144},
    {"region": "Marrakech-Safi", "mois": "2025-06", "delai_moyen_j": 2.6, "nb_commandes": 181},
    {"region": "Marrakech-Safi", "mois": "2025-07", "delai_moyen_j": 5.25, "nb_commandes": 175},
    {"region": "Marrakech-Safi", "mois": "2025-08", "delai_moyen_j": 5.45, "nb_commandes": 176},
    {"region": "Marrakech-Safi", "mois": "2025-09", "delai_moyen_j": 5.46, "nb_commandes": 185},
    {"region": "Marrakech-Safi", "mois": "2025-10", "delai_moyen_j": 5.53, "nb_commandes": 203},
    {"region": "Marrakech-Safi", "mois": "2025-11", "delai_moyen_j": 5.53, "nb_commandes": 352},
    {"region": "Marrakech-Safi", "mois": "2025-12", "delai_moyen_j": 5.43, "nb_commandes": 204}
  ]
  ```

- **Contraintes :** Aucun format n’est imposé au paramètre `region` par l’API.
  Les résultats sont arrondis à deux décimales. Le filtre fourni sans
  correspondance produit `404`.

## `GET /stats/regions`

- **Sommaire :** Comparer les régions
- **Description :** Agrège les délais, notes, taux de retour et nombres de
  commandes par région, éventuellement sur une plage de mois.
- **Tag :** `stats`
- **Paramètres de requête :**
  - `mois_debut` — chaîne facultative, borne incluse.
  - `mois_fin` — chaîne facultative, borne incluse.
- **Réponses :**
  - `200` — tableau de statistiques : `region`, `delai_moyen_j`,
    `note_moyenne`, `taux_retour` et `nb_commandes`. `note_moyenne` peut être
    `null`.
- **Exemple `200`** (`mois_debut=2025-12&mois_fin=2025-12`) :

  ```json
  [
    {"region": "Casablanca-Settat", "delai_moyen_j": 2.53, "note_moyenne": 4.15, "taux_retour": 0.107, "nb_commandes": 449},
    {"region": "Fès-Meknès", "delai_moyen_j": 2.34, "note_moyenne": 4.19, "taux_retour": 0.069, "nb_commandes": 173},
    {"region": "Marrakech-Safi", "delai_moyen_j": 5.43, "note_moyenne": 3.11, "taux_retour": 0.186, "nb_commandes": 204},
    {"region": "Rabat-Salé-Kénitra", "delai_moyen_j": 2.54, "note_moyenne": 4.12, "taux_retour": 0.139, "nb_commandes": 237},
    {"region": "Souss-Massa", "delai_moyen_j": 2.57, "note_moyenne": 4.09, "taux_retour": 0.165, "nb_commandes": 133},
    {"region": "Tanger-Tétouan-Al Hoceïma", "delai_moyen_j": 2.45, "note_moyenne": 4.25, "taux_retour": 0.085, "nb_commandes": 141}
  ]
  ```

- **Contraintes :** Les deux filtres sont des chaînes comparées lexicalement
  aux mois des données (`YYYY-MM`) ; l’API ne valide pas leur format ni
  l’ordre entre les bornes. Une plage sans résultat retourne `[]`.

## État de la route d’alerte

`GET /alertes/delais` n’est pas encore implémentée dans le code. Son contrat
proposé en design-first est décrit dans
[`alertes-openapi.yaml`](alertes-openapi.yaml) et ne doit pas être confondu
avec une route actuellement disponible.
