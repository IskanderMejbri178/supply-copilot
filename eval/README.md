# Évaluation

`golden_set.yaml` contient les 27 questions de référence du Supply Copilot :

| Type | Nombre | Ce qu'on évalue |
|---|---|---|
| `sql` | 10 | La requête générée renvoie le même résultat que `reference_sql` |
| `rag` | 12 | La réponse contient les faits de `must_contain` et cite les bonnes `sources` |
| `mixed` | 5 | Les deux à la fois (agent, phase 5) |

Règles :
- On ne modifie jamais une question pour faire passer une version : on ajoute une nouvelle question.
- Toute modification du fichier incrémente `version`.
- `rag-12` vérifie que le copilote refuse de répondre hors périmètre au lieu d'inventer.
