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

Dashboard Analyse des retards & simulation du délai minimum en ligne : https://getaround-pricing-api-ngy5sfvlq283kpvrq2vnv3.streamlit.app

# GetAround — Delay Analysis & Pricing API

## Contenu du projet
- **Analyse & Dashboard Streamlit :** étude des retards au checkout (`get_around_delay_analysis.xlsx`), simulation du délai minimum entre deux locations (`all` vs `connect`) et aperçu analytique du dataset pricing (**4 843** véhicules, prix moyen **121,21 € / jour**, médian **119,00 € / jour**). Les éléments de pricing affichés sur Streamlit sont présentés de manière statique/analytique.

- **Machine Learning & API FastAPI :** prédiction dynamique du prix journalier (`get_around_pricing_project.csv`) via un modèle *Random Forest Regressor* sur **55 features**, exposée via `POST /predict` et documentée sur `GET /docs` (le SDK Docker étant payant sur Hugging Face Spaces, l'API REST est hébergée sur Render).

## Installation et lancement en local
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
# Lancer l'API / application en local
uvicorn app:app --reload

# Lancer le dashboard Streamlit en local
streamlit run src/dashboard/app.py

## Modèle et exécution en local
* Le modèle entraîné est archivé dans ``src/model/pricing_rf.zip`` (afin de respecter la limite de taille d'upload de GitHub).

* Sur Render : l'archive est extraite automatiquement au démarrage de api.py pour charger le modèle (``pricing_rf.joblib``) et exposer ``POST /predict`` (3 profils types : Low Cost 51,35 €, Milieu de gamme 118,39 €, Premium 233,20 €), à l'aide du json présent dans ``presentation/demo.json``

* En local : extrais l'archive dans ``src/model/ ``afin d'obtenir ``src/model/pricing_rf.joblib`` avant de lancer ``uvicorn api:app --reload`` ou ``streamlit run src/dashboard/app.py``.

## Liens en ligne
Dépôt GitHub : https://github.com/NicoM59/getaround-pricing-api

API Pricing (FastAPI / Swagger sur Render) : https://getaround-pricing-api-pcux.onrender.com/docs

Application en ligne (Hugging Face Space) : https://nico59m-getaround-pricing-api.hf.space

Dashboard Analyse des retards & simulation du délai minimum (Streamlit) : https://getaround-pricing-api-ngy5sfvlq283kpvrq2vnv3.streamlit.app