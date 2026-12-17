# Spécification fonctionnelle : Alerte de dérive des délais de livraison

- Version : 0.1
- Demandeur : DarCommerce
- Rédigé par : Équipe projet
- Statut : brouillon

## 1. Contexte et besoin
DarCommerce ne dispose pas d'une alerte opérationnelle permettant de détecter une dérive des délais de livraison. Les retards peuvent être découverts tardivement par un livreur, comme lors du dernier incident signalé il y a une semaine. La dérive concerne toutes les régions et tous les transporteurs, sans zone prioritaire identifiée.

Les données disponibles montrent une hausse significative à Marrakech-Safi : le délai moyen passe de 2,56 jours en mars 2025 à 5,43 jours en décembre 2025. La solution doit signaler rapidement une dérive réelle pour permettre une intervention avant que l'impact client ne s'aggrave.

## 2. Objectif mesurable
Mettre à disposition une alerte fiable sur l'ensemble des livraisons dans un délai de 3 mois, avec un traitement de l'information en moins de 2 heures et un budget maximal de 100 000 MAD.

## 3. Utilisateurs
| Rôle | Ce qu'il fait du résultat |
|---|---|
| Responsable des opérations | Consulte les alertes, identifie les transporteurs concernés et lance une intervention |
| Analyste de la qualité de livraison | Vérifie les délais moyens et prépare les actions correctives |
| Équipe support client | Utilise l'information pour anticiper les communications aux clients |

## 4. User stories
- **US1** En tant que responsable des opérations, je veux être alerté dès qu'un délai moyen dépasse le seuil de dérive, afin d'intervenir sur le flux de livraison concerné.
- **US2** En tant qu'analyste qualité, je veux consulter la région, le mois et le nombre de commandes associés à une alerte, afin de vérifier son origine et sa gravité.
- **US3** En tant qu'équipe support client, je veux recevoir une alerte unique et visible pour un retard détecté, afin d'anticiper les informations à transmettre aux clients.

## 5. Règles de gestion
- **RG1** Une alerte est levée lorsque le délai moyen mensuel dépasse de 30 % ou plus le délai moyen calculé sur les 3 mois précédents.
- **RG2** Une alerte ne peut être calculée que sur un échantillon d'au moins 100 commandes pour le mois concerné.
- **RG3** Une alerte doit être détectée, créée et rendue visible aux utilisateurs dans un délai maximum de 120 minutes après la mise à disposition des données.
- **RG4** Une même alerte pour une région, un mois et un transporteur donnés ne peut être renvoyée qu'une seule fois pendant 24 heures.

## 6. Critères d'acceptation (Gherkin)
```gherkin
# language: fr
Fonctionnalité: Alerte de dérive des délais de livraison

  Scénario: Détection d'une dérive significative
    Étant donné que Marrakech-Safi comptabilise 204 commandes en décembre 2025
    Et que son délai moyen passe de 2,56 jours en mars à 5,43 jours en décembre
    Quand le système calcule l'alerte
    Alors une alerte importante est créée pour Marrakech-Safi
    Et l'alerte indique un dépassement supérieur à 30 %

  Scénario: Cas limite exactement au seuil de dérive
    Étant donné que le délai moyen de référence sur 3 mois est de 4,00 jours
    Et que le délai moyen du mois courant est exactement de 5,20 jours
    Et que l'échantillon contient 100 commandes
    Quand le système calcule l'alerte
    Alors une alerte importante est créée
    Et l'augmentation est affichée à 30 %

  Scénario: Échantillon insuffisant
    Étant donné que Casablanca-Settat comptabilise 99 commandes sur le mois courant
    Et que son délai moyen dépasse de 35 % le délai moyen de référence
    Quand le système calcule l'alerte
    Alors aucune alerte n'est créée
    Et le mois reste exclu du calcul selon la règle d'échantillon minimal
```

## 7. Priorisation (MoSCoW)
| Élément | Must / Should / Could / Won't |
|---|---|
| Calcul mensuel des délais moyens par région | Must |
| Alerte visible lors d'une dérive supérieure ou égale à 30 % | Must |
| Identification de la région, du mois, du transporteur et du nombre de commandes | Should |
| Regroupement des alertes sur une période de 24 heures | Should |
| Tableau de bord historique des alertes | Could |
| Application mobile native | Won't |

## 8. Exigences non fonctionnelles
La détection doit restituer une alerte dans moins de 120 minutes. Les données doivent être limitées aux informations nécessaires au suivi opérationnel et toute consultation doit être traçable. Le budget de réalisation ne doit pas dépasser 100 000 MAD.

## 9. Hors périmètre
- Modification automatique des tournées ou des engagements contractuels des transporteurs.
- Traitement des réclamations individuelles et gestion des remboursements clients.
- Relance directe des transporteurs depuis l'application d'alerte.
- Application mobile native.
- Prédiction du délai de livraison au niveau d'une commande individuelle.

## 10. Questions ouvertes
- Le seuil de 30 % doit-il être confirmé ou configuré selon les régions ?
- La période de référence doit-elle rester fixe à 3 mois ou être ajustable ?
- Un renouvellement de l'alerte après 24 heures est-il autorisé en cas de persistance de la dérive ?
- Comment confirmer la durée maximale de détection de 120 minutes avec les équipes opérationnelles ?
