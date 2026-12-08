# GetAround — Delay Analysis & Pricing API

## Contenu du projet
* **Analyse & Dashboard Streamlit :** étude des retards au checkout (`get_around_delay_analysis.xlsx`) et simulation du délai minimum entre deux locations (`all` vs `connect`).
* **Machine Learning & API FastAPI :** prédiction du prix journalier (`get_around_pricing_project.csv`) exposée via `POST /predict` et documentée sur `GET /docs`.

## Installation et lancement en local
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Lancer l'API
uvicorn src.api.app:app --reload

# Lancer le dashboard
streamlit run src/dashboard/app.py

Liens de production
Dépôt GitHub : <URL_GITHUB>

API en ligne (/docs et /predict) : <URL_API>

Dashboard en ligne : <URL_DASHBOARD>