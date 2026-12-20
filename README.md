![CI](https://github.com/IskanderMejbri178/supply-copilot/actions/workflows/ci.yml/badge.svg)

# Supply Copilot

Copilote supply chain qui répond en langage naturel en combinant :
- un outil **SQL** sur PostgreSQL (dataset Olist, 100 000 commandes e-commerce),
- un **RAG** sur des procédures supply chain,
- un **agent LangGraph** qui orchestre ces outils.

> Projet en cours : phase 1 (socle prod) terminée, phase 2 (RAG v0) en cours.

## Stack
Python 3.12 (uv) · FastAPI · PostgreSQL + pgvector · Docker · pytest · ruff · GitHub Actions

## Lancer le projet en local
```bash
cp .env.example .env              # puis renseigner les identifiants
docker compose up -d              # base PostgreSQL + pgvector
uv sync                           # dépendances
uv run python scripts/load_olist.py   # charge les données (CSV Kaggle dans data/raw/)
uv run uvicorn supply_copilot.api:app --reload
```
API : http://localhost:8000/docs

## Tests
```bash
uv run pytest -v
```

## Évaluation
Le golden set (`eval/golden_set.yaml`) contient 27 questions de référence (SQL, RAG et mixtes) qui servent à mesurer chaque version du copilote.
