# PROC-01 — Gestion d'un retard de livraison

> Procédure interne fictive, rédigée pour le projet Supply Copilot (marketplace type Olist).

## Objet
Définir les actions à mener lorsqu'une commande n'est pas livrée à la date de livraison estimée communiquée au client.

## Définition
Une commande est **en retard** lorsque la date de livraison effective (`order_delivered_customer_date`) est postérieure à la date de livraison estimée (`order_estimated_delivery_date`), ou lorsque cette date estimée est dépassée sans livraison.

Le **nombre de jours de retard** se compte en jours calendaires à partir de la date estimée.

## Niveaux de retard et actions

| Niveau | Retard | Responsable | Actions |
|---|---|---|---|
| N1 | 1 à 3 jours | Service client | Message proactif au client dès J+1 avec le lien de suivi. Surveillance quotidienne du suivi colis. |
| N2 | 4 à 7 jours | Service client | Contact du transporteur sous 24 h pour obtenir une preuve de prise en charge et une nouvelle date. Geste commercial : remboursement des frais de port. |
| N3 | Plus de 7 jours | Responsable logistique | Escalade au responsable logistique. Ouverture d'une enquête transporteur selon PROC-06. Client informé sous 24 h. |

## Remboursement et colis perdu
- À partir de **15 jours de retard**, le client peut demander le **remboursement intégral** de la commande, même si le colis est toujours en transit.
- Un colis est **présumé perdu** lorsqu'il n'est pas livré **30 jours après la date estimée**, ou lorsque l'enquête transporteur (PROC-06) conclut à une perte.
- En cas de colis perdu, le client choisit entre le **remboursement intégral** et la **réexpédition** à nos frais. Le client n'attend jamais la fin de la réclamation transporteur pour être remboursé.

## Suivi
- Le taux de retard est suivi chaque mois, globalement et par État du client.
- Objectif : moins de **8 %** de commandes livrées en retard.
- Les retards imputables au vendeur (remise tardive au transporteur) sont traités selon PROC-04.

## Procédures liées
PROC-03 (avis négatif), PROC-04 (performance vendeur), PROC-06 (escalade transporteur).
