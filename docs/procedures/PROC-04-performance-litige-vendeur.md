# PROC-04 — Performance vendeur et litiges

> Procédure interne fictive, rédigée pour le projet Supply Copilot (marketplace type Olist).

## Objet
Suivre la qualité de service des vendeurs et traiter les litiges entre un client et un vendeur.

## Indicateurs suivis par vendeur
Calculés chaque mois, sur les 30 derniers jours, pour les vendeurs ayant **au moins 20 commandes** sur la période :

| Indicateur | Définition |
|---|---|
| Taux de retard | Part des commandes livrées après la date estimée |
| Note moyenne | Moyenne des notes d'avis (1 à 5) |
| Taux de remise tardive | Part des articles remis au transporteur après la date limite d'expédition (`shipping_limit_date`) |
| Avis négatifs | Nombre d'avis notés 1 ou 2 |

## Seuils et sanctions

| Situation | Mesure |
|---|---|
| Taux de retard > 15 %, ou taux de remise tardive > 10 % | **Avertissement** écrit au vendeur |
| Taux de retard > 25 %, ou note moyenne < 3,0 | **Plan d'action de 30 jours**, suivi par le responsable comptes vendeurs |
| Plan d'action non respecté à l'issue des 30 jours | **Suspension** du vendeur : plus de nouvelles commandes |
| 3 avis négatifs ou plus sur 30 jours (PROC-03) | Revue du vendeur par le responsable comptes vendeurs |

Un vendeur suspendu peut être réactivé après un entretien et la validation du responsable comptes vendeurs.

## Litige client-vendeur
1. Le client ou le vendeur ouvre un litige depuis son espace.
2. Le vendeur répond sous **2 jours ouvrés**.
3. Sans accord, la plateforme lance une **médiation**, conclue sous **5 jours ouvrés**.
4. La décision de médiation s'impose au vendeur. En faveur du client, le remboursement suit PROC-02.

## Procédures liées
PROC-01 (retard), PROC-02 (retours), PROC-03 (avis négatif).
