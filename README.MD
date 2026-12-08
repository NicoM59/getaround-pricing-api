# GetAround — Delay Analysis & Pricing API

## Contenu du projet
* **Analyse & Dashboard Streamlit :** étude des retards au checkout (`get_around_delay_analysis.xlsx`) et simulation du délai minimum entre deux locations (`all` vs `connect`).
* **Machine Learning & API FastAPI :** prédiction du prix journalier (`get_around_pricing_project.csv`) exposée via `POST /predict` et documentée sur `GET /docs`.

## Installation et lancement en local
```bash

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

# Lancer l'API / application en local
uvicorn app:app --reload

## Modèle et exécution en local
* Le modèle entraîné est archivé dans `src/model/pricing_rf.zip` (afin de respecter la limite de taille d'upload de GitHub).
* Pour faire tourner l'application/API en local, extrais l'archive dans `src/model/` afin d'obtenir `src/model/pricing_rf.joblib`, puis installe les dépendances :


## Lancer le dashboard
streamlit run src/dashboard/app.py

## Liens de production
Dépôt GitHub : https://github.com/NicoM59/getaround-pricing-api

Application en ligne (Hugging Face Space) : https://nico59m-getaround-pricing-api.hf.space

Dashboard en ligne : https://getaround-pricing-api-ngy5sfvlq283kpvrq2vnv3.streamlit.app