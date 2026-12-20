# PROC-05 — Commandes bloquées et annulations

> Procédure interne fictive, rédigée pour le projet Supply Copilot (marketplace type Olist).

## Objet
Traiter les commandes qui n'avancent pas dans le circuit, et encadrer les annulations.

## Statuts d'une commande
`created` → `approved` → `invoiced` → `processing` → `shipped` → `delivered`

Deux statuts terminaux hors circuit normal :
- `canceled` : commande annulée.
- `unavailable` : produit indisponible chez le vendeur.

## Commande bloquée
Une commande est **bloquée** lorsqu'elle reste aux statuts `approved`, `invoiced` ou `processing` (paiement validé mais pas d'expédition) :

| Durée depuis l'approbation | Action |
|---|---|
| Plus de 3 jours ouvrés | Relance du vendeur par le service vendeurs |
| Plus de 7 jours ouvrés | Le service client propose l'annulation au client, avec remboursement intégral |

Une commande bloquée par la faute du vendeur compte dans son taux de remise tardive (PROC-04).

## Produit indisponible (statut `unavailable`)
1. Annulation de la commande.
2. **Remboursement intégral sous 48 h**, sur le moyen de paiement d'origine (voir PROC-02).
3. Le client reçoit une proposition de produits équivalents.

## Paiement non finalisé
- Une commande payée par **boleto** non réglé sous **3 jours** est annulée automatiquement.
- Une commande au statut `created` dont le paiement n'est pas approuvé sous **24 h** est annulée automatiquement.

## Annulation à la demande du client
- **Avant expédition** : annulation gratuite et remboursement intégral.
- **Après expédition** : la commande ne peut plus être annulée ; le client passe par un retour (PROC-02).

## Procédures liées
PROC-02 (remboursements), PROC-04 (performance vendeur).
