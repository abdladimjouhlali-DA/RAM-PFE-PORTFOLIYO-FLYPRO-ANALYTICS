# FlyPro Analytics — Contrôle d'Accès par Badge, Authentification Faciale & Carte 3D Virtuelle

> **Démonstration portfolio PFE** — *Toutes les données présentes dans ce dépôt sont synthétiques et anonymisées. Aucune donnée confidentielle ou interne de Royal Air Maroc n'est exposée.*

FlyPro Analytics est une plateforme de supervision intelligente conçue pour renforcer le système de badgage aéroportuaire par une couche de **Computer Vision**, de **détection d'anomalies (Machine Learning)**, de **visualisation 3D interactive (`MapVirtual`)** et de **reporting journalier de discipline**.

## Fonctionnalités principales

- **Double authentification Badge + Reconnaissance Faciale** (`src/facial_auth.py`) : validation du badge, détection de visage via **Haar Cascade (OpenCV)** et classification d'identité via **Scikit-learn (`StandardScaler` + `SVC RBF`)**. Inclut un mode démonstration automatique si `opencv-python` n'est pas installé.
- **Détection d'anomalies & conformité des zones** (`src/anomaly_detector.py`) : approche hybride combinant des règles métier critiques (accès hors zone autorisée, retard ≥ 15 min, horaire atypique, échec biométrique) et un modèle non supervisé **`IsolationForest`**.
- **Supervision 3D interactive (`MapVirtual`)** (`src/map_virtual_3d.py`) : carte virtuelle 3D réalisée avec **Plotly** affichant les zones aéroportuaires, le périmètre d'habilitation d'un employé sélectionné et les pointages colorés/symbolisés selon leur sévérité.
- **Rapports journaliers automatisés** (`src/reporting.py`) : calcul de l'indice de discipline (0–100), synthèse par département et export **CSV / Markdown**.

## Architecture

```mermaid
flowchart LR
    A["Badges & Logs anonymisés (data/generate_data.py)"] --> B["Double Auth Badge + Haar Cascade + SVM (src/facial_auth.py)"]
    A --> C["Détection d'anomalies Règles + IsolationForest (src/anomaly_detector.py)"]
    B --> D["Supervision Streamlit multipage (streamlit_app.py)"]
    C --> D
    C --> E["Carte 3D MapVirtual (src/map_virtual_3d.py)"]
    C --> F["Rapports journaliers & Discipline (src/reporting.py)"]
    E --> D
    F --> D
```

## Structure du projet

```text
├── .streamlit/
│   └── config.toml              # Thème clair/sombre haute lisibilité (accent bordeaux RAM)
├── app_pages/
│   ├── overview.py              # Tableau de bord exécutif (KPIs + Apache ECharts)
│   ├── map_virtual.py           # Carte 3D interactive MapVirtual (Plotly 3D)
│   ├── facial_auth_demo.py      # Simulation interactive Badge + Reconnaissance Faciale
│   ├── anomalies.py             # Analyse des anomalies et réglages IsolationForest
│   └── reports.py               # Rapports journaliers CSV & Markdown
├── data/
│   └── generate_data.py         # Générateur de données synthétiques anonymisées
├── src/
│   ├── config.py                # Définition des zones 3D et habilitations
│   ├── data_loader.py           # Chargement et mise en cache Streamlit
│   ├── facial_auth.py           # Pipeline Haar Cascade (OpenCV) + Scikit-learn
│   ├── anomaly_detector.py      # Règles métier + IsolationForest
│   ├── map_virtual_3d.py        # Génération de la scène 3D Plotly
│   └── reporting.py             # Score de discipline & export de rapports
├── tests/
│   └── test_pipeline.py         # Tests unitaires du pipeline
├── PORTFOLIO_CARD.md            # Fiche LinkedIn / CV prête à copier-coller
├── requirements.txt
└── streamlit_app.py             # Point d'entrée multipage (st.navigation)
```

## Installation et lancement

```bash
# 1. Installer les dépendances
pip install -r requirements.txt

# 2. (Optionnel) Générer explicitement les données CSV anonymisées
python data/generate_data.py

# 3. Lancer les tests unitaires
python -m unittest discover -s tests -v

# 4. Démarrer l'application interactive
streamlit run streamlit_app.py
```

## Stack technique

`Python` • `Streamlit` • `OpenCV (Haar Cascade)` • `Scikit-learn (SVC, IsolationForest)` • `Plotly 3D` • `Apache ECharts` • `Pandas` • `NumPy`
