# Fiche Portfolio — FlyPro Analytics (prête à copier-coller)

## Titre du projet

**FlyPro Analytics — Contrôle d'Accès par Badge, Authentification Faciale & Carte 3D Virtuelle (Royal Air Maroc)**

## Description (LinkedIn / CV / GitHub)

**Contexte & Besoin :** Dans un environnement aéroportuaire critique tel que Royal Air Maroc, la sécurisation des accès par zones, la ponctualité des équipes et la détection rapide des comportements anormaux sont essentielles. L'objectif de ce PFE était de renforcer le système de badgage classique par une couche biométrique et analytique intelligente.

**Ce que j'ai réalisé :**

- **Double authentification Badge + Reconnaissance Faciale** : intégration de la détection faciale avec Haar Cascade (OpenCV) couplée à un modèle de classification entraîné avec Scikit-learn pour valider l'identité lors du pointage.
- **Détection d'anomalies & conformité des zones** : définition des zones autorisées par employé et détection automatique des événements inhabituels (pointage hors zone autorisée, accès non conforme, retard, horaire atypique) avec règles métier et `IsolationForest`.
- **Suivi de la discipline & Reporting journalier** : génération de rapports quotidiens (CSV / Markdown) évaluant la ponctualité, les présences et l'indice de discipline de chaque employé.
- **Visualisation 3D interactive (`MapVirtual`)** : développement d'une carte virtuelle 3D permettant de visualiser en temps réel les zones autorisées par employé et l'état des accès.

**Livrables & Résultats :**

- Application FlyPro Analytics opérationnelle de contrôle des accès et de suivi RH
- Module IA de reconnaissance faciale et détection d'anomalies
- Interface 3D `MapVirtual` pour la supervision spatiale des zones
- Rapports journaliers automatisés de présence et de discipline

## Compétences / Tags

`Python` • `OpenCV` • `Haar Cascade` • `Scikit-learn` • `Détection d'anomalies` • `Computer Vision` • `Visualisation 3D` • `Data Analytics` • `Cybersécurité / Contrôle d'accès` • `Streamlit`

## Noms de dépôt GitHub suggérés

- `flypro-analytics-ram`
- `flypro-facial-access-3d-mapvirtual`
