# ✈️ Safran Data Pipeline Simulator

> **Contexte :** Ce projet est un "Laboratoire d'entraînement" (Shadow Architecture). Il simule un flux de données industriel réel (type Aéronautique) sans accès aux outils propriétaires.

L'objectif est de reproduire la chaîne de valeur de la donnée : **Extraction (SAP) -> Transformation -> Visualisation (Jumeau Numérique/ScaleTwin)**, le tout orchestré par **Dagster**.

---

## 🏗️ Architecture du Projet

Nous remplaçons les outils d'entreprise par des équivalents Open Source légers :

| Étape | Outil Réel (Simulé) | Outil Utilisé | Rôle |
| --- | --- | --- | --- |
| **Source** | SAP S/4HANA | **SQLite + Faker** | Génération de fausses données de production (pièces, cycles). |
| **ETL** | PyRFC / Spark | **Pandas** | Extraction et nettoyage de la donnée. |
| **Orchestrator** | **Dagster** | **Dagster** | Pilotage et surveillance du pipeline. |
| **Cible** | ScaleTwin | **Streamlit** | Visualisation de l'état de santé des pièces. |

---

## 🛠️ Prérequis & Installation

Tu as besoin de **Python** (3.8+) installé sur ta machine.

### 1. Cloner ou créer le dossier

Assure-toi d'être dans ton dossier de travail :

```bash
cd C:\Users\faceb\OneDrive - DVHE\Bureau\database

```

### 2. Installer les dépendances

Installe les librairies nécessaires via `pip` :

```bash
pip install dagster dagster-webserver pandas sqlalchemy streamlit faker

```

---

## 🚀 Utilisation (Pas à pas)

Suis ces étapes dans l'ordre pour faire tourner le pipeline complet.

### Étape 1 : Générer le "Faux SAP"

Cette commande crée une base de données locale (`sap_mock.db`) remplie de données aléatoires réalistes (ID pièces, dates, cycles).

```bash
python mock_sap.py

```

> ✅ *Succès si : Le fichier `sap_mock.db` apparaît dans le dossier.*

### Étape 2 : Lancer l'Orchestrateur (Dagster)

Lance l'interface de Dagster pour exécuter le pipeline ETL (Extract - Transform - Load).

```bash
dagster dev -f repo.py

```

* Ouvre ton navigateur sur `http://localhost:3000`.
* Clique sur **Materialize All** (en haut à droite).
* Observe les étapes : `raw_sap_data` → `transformed_parts_data` → `push_to_scaletwin`.

> ✅ *Succès si : Les ronds deviennent verts et le fichier `scaletwin_input.json` est créé.*

### Étape 3 : Visualiser dans le "Jumeau Numérique"

Lance le tableau de bord pour voir les données transformées (les pièces critiques en rouge).

```bash
streamlit run dashboard.py

```

* Une page web va s'ouvrir automatiquement.

---

## 📂 Structure des Fichiers

```text
📁 safran_training/
│
├── 📜 mock_sap.py        # Générateur de fausse BDD (Simulateur SAP)
├── 📜 repo.py            # Le code Dagster (Pipeline ETL)
├── 📜 dashboard.py       # L'interface de visualisation (Simulateur ScaleTwin)
│
├── 🗄️ sap_mock.db        # (Généré) La base de données SQLite
├── 📄 scaletwin_input.json # (Généré) Le fichier pivot envoyé au visualiseur
└── 📝 README.md          # Ce fichier explicatif

```

---

## 🧠 Compétences Acquises

Ce projet démontre la maîtrise de :

* **Data Engineering :** Création de pipelines de données structurés.
* **Orchestration :** Utilisation de Dagster (Software-Defined Assets).
* **Python :** Manipulation de Pandas, SQLAlchemy et simulation de données.
* **Business Logic :** Traduction de règles métier (Maintenance prédictive) en code.

---

### Prochaine étape possible pour toi ?

Est-ce que tu veux que je t'explique comment mettre ce projet sur **GitHub** ? C'est le meilleur moyen de montrer ce code à un recruteur ou un collègue.