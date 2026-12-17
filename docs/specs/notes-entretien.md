# Notes d'entretien - suivi des retards de livraison

## Reformulation du besoin

DarCommerce souhaite être averti dès qu'un problème de livraison survient afin de pouvoir intervenir rapidement sur le flux complet des livraisons. L'alerte doit être suffisamment utile pour signaler un retard réel, tout en évitant les notifications inutiles.

À partir des informations recueillies, le besoin initial est : « Donner aux équipes DarCommerce une visibilité sur l'ensemble des livraisons, avec une alerte opérationnelle lorsqu'un retard est détecté, afin d'identifier le transporteur concerné et de limiter l'impact pour les clients. »

## Faits obtenus

- Le principal problème exprimé est le retard de livraison.
- La dernière livraison problématique a été signalée ou découverte par un livreur.
- Le problème a été découvert il y a environ une semaine.
- Un transporteur précis est associé au problème concerné.
- Un retard doit être considéré comme significatif à partir d'un écart estimé entre 15 et 30 minutes.
- Les livraisons doivent être suivies sur moins de deux heures.
- Le client souhaite être prévenu à chaque problème de livraison détecté.
- Le suivi concerne tout le flux de livraison, et non une région précise.
- La solution opérationnelle doit être disponible dans un délai de trois mois.
- Le budget maximal annoncé est de 100 000 dirhams.
- Une alerte importante ne doit pas passer inaperçue.
- Une alerte inutile est moins acceptable qu'une surveillance plus complète.

## Hypothèses

- « Découvert par un livreur » signifie que le livreur est à l'origine du signalement, ou a constaté le retard, plutôt que la donnée ayant été détectée automatiquement.
- « Il y a une semaine » constitue une indication de l'ancienneté de l'incident et non du délai nécessaire pour produire une alerte.
- « Entre 15 et 30 minutes » est une plage de seuil à confirmer comme seuil unique ou comme seuil modulable.
- « Moins de deux heures » pourrait être une durée maximale de détection ou le délai attendu pour agir après l'alerte; ce point doit être précisé.
- « À chaque problème » pourrait viser un envoi d'alerte par événement, avec regroupement ou déduplication uniquement pour éviter les doublons.
- « Tout le flux » signifie que les données de toutes les régions et de tous les transporteurs doivent être prises en compte.
- La priorité est la détection exhaustive des problèmes, même si cela implique quelques alertes supplémentaires.

## Critères de priorisation proposés

- Le critère principal est la détection d'un retard réel suffisamment en avance pour permettre une action.
- Une alerte avec 15 à 30 minutes de retard est vraisemblablement pertinente si elle dépasse le seuil validé.
- Une alerte ne doit pas être envoyée plusieurs fois pour le même retard sans nouvelle évolution.
- Le système doit privilégier une alerte importante clairement visible plutôt qu'une notification facilement ignorée.
- Le périmètre initial est global : toutes les régions, tous les transporteurs et tout le flux de livraison.
